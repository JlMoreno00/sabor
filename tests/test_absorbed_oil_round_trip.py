"""#150: structured frying consumption must survive a Mealie save and reload.

Mealie 3.22 keeps only the fields of its RecipeIngredient model (quantity, unit, food, note,
display, title, originalText, referenceId, referencedRecipe, substitutions); any other key,
such as Sabor's absorbedGrams, is dropped on save. Recipe `extras` are kept, as strings.
"""
import copy
import json
import unittest
from unittest.mock import Mock, patch

from tests.support import install_runtime_dependency_stubs

install_runtime_dependency_stubs()

from nutrition.conversions import convert_ingredient_to_grams
from sabor.tools import nutrition as nutrition_tools

REFERENCE_ID = "44444444-4444-4444-8444-444444444444"
OIL_FOOD_ID = "55555555-5555-4555-8555-555555555555"
UNIT_ID = "22222222-2222-4222-8222-222222222222"
MEALIE_INGREDIENT_FIELDS = {"quantity", "unit", "food", "note", "display", "title", "originalText",
                            "referenceId", "referencedRecipe", "substitutions"}


def response(body, status=200):
    value = Mock(status_code=status, headers={}, text="redacted")
    value.json.return_value = copy.deepcopy(body)
    return value


class MealieLike:
    """GET and PATCH /api/recipes/{slug} with Mealie's own ingredient model."""

    def __init__(self, recipe):
        self.recipe = self.saved(recipe)
        self.updated = 0

    @staticmethod
    def saved(recipe):
        recipe = copy.deepcopy(recipe)
        recipe["recipeIngredient"] = [{k: v for k, v in item.items() if k in MEALIE_INGREDIENT_FIELDS}
                                      for item in recipe.get("recipeIngredient") or []]
        recipe["extras"] = {str(k): str(v) for k, v in (recipe.get("extras") or {}).items()}
        return recipe

    def get(self, url, **kwargs):
        return response(self.recipe)

    def patch(self, url, json=None, **kwargs):
        self.updated += 1
        self.recipe = self.saved({**self.recipe, **(json or {}),
                                  "updatedAt": f"2026-11-30T10:00:0{self.updated}Z"})
        return response(self.recipe)


def fried_recipe(text):
    return {
        "id": "recipe-id", "slug": "patatas", "updatedAt": "2026-11-30T10:00:00Z",
        "recipeServings": 4, "nutrition": {}, "settings": {}, "extras": {},
        "recipeIngredient": [{
            "referenceId": REFERENCE_ID, "quantity": 200,
            "food": {"id": OIL_FOOD_ID, "name": "sunflower oil"},
            "unit": {"id": UNIT_ID, "name": "gram", "abbreviation": "g"},
            "originalText": text, "display": text, "note": "",
        }],
        "recipeInstructions": [{"id": "step-id", "text": "Fry"}],
    }


class AbsorbedOilRoundTripTests(unittest.TestCase):
    def mealie(self, recipe):
        api = MealieLike(recipe)
        for name in ("get", "patch"):
            patcher = patch.object(nutrition_tools.requests, name, side_effect=getattr(api, name))
            patcher.start()
            self.addCleanup(patcher.stop)
        return api

    def test_explicit_absorbed_grams_survive_save_and_reload_and_count_once(self):
        text = "200 g sunflower oil for frying (40 g absorbed)"
        self.mealie(fried_recipe(text))
        current = nutrition_tools._nutrition_fetch_recipe("patatas")
        revision = nutrition_tools._nutrition_recipe_revision(current)
        result = nutrition_tools.nutrition_correct_recipe("patatas", revision, [{
            "operation": "set_ingredient_retention", "ingredient_index": 0, "original_text": text,
            "mode": "absorbed_grams", "value": 40}], apply=True)
        self.assertTrue(result.get("ok"), result)

        reloaded = nutrition_tools._nutrition_fetch_recipe("patatas")
        [oil] = reloaded["recipeIngredient"]
        self.assertEqual(oil["absorbedGrams"], 40)
        conversion = convert_ingredient_to_grams(oil)
        self.assertEqual((conversion.status, conversion.grams, conversion.assumptions),
                         ("estimated", 40, ["absorbed_grams:40"]))
        self.assertEqual(conversion.grams / reloaded["recipeServings"], 10)
        readiness = nutrition_tools._nutrition_readiness_assessment(reloaded, include_suggestions=False)
        self.assertNotIn("frying_consumption_missing", json.dumps(readiness))

    def test_unknown_absorption_still_blocks_publication(self):
        text = "200 g sunflower oil for frying"
        self.mealie(fried_recipe(text))
        reloaded = nutrition_tools._nutrition_fetch_recipe("patatas")
        [oil] = reloaded["recipeIngredient"]
        self.assertNotIn("absorbedGrams", oil)
        self.assertEqual(convert_ingredient_to_grams(oil).reason, "frying_oil_requires_absorption")
        readiness = nutrition_tools._nutrition_readiness_assessment(reloaded, include_suggestions=False)
        self.assertFalse(readiness["ready"])
        self.assertIn("frying_consumption_missing", json.dumps(readiness))


if __name__ == "__main__":
    unittest.main()
