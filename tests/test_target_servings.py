"""Scale each occurrence through the registered MCP tool and a real, temporary SQLite store."""
import asyncio
from math import isnan
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.exceptions import ToolError

from sabor.server import register_tools
from sabor.store import Recipe
from sabor.store.sqlite import SqliteRecipeStore


class TargetServingsTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        server = FastMCP("servings")
        register_tools(server, {"SABOR_STORE": "sqlite", "SABOR_DATA_DIR": directory.name,
                                "SABOR_TOOLSETS": "core"})
        self.tools = {tool.name: tool for tool in server._tool_manager.list_tools()}
        self.list_id = self.call("create_shopping_list", name="Semana")["id"]
        self.rice = self.recipe("Arroz", ["100 g arroz"], 2)

    def call(self, tool, **args):
        return asyncio.run(self.tools[tool].run(args))

    def recipe(self, name, ingredients, servings=None):
        label = f"{servings or 2} raciones"
        slug = self.call("create_recipe", name=name, ingredients=ingredients, recipe_yield=label)["slug"]
        if servings is not None:
            result = self.call("update_recipe", slug=slug, patch={"recipeServings": servings}, confirm=True)
            self.assertTrue(result["ok"], result)
        return slug

    def add(self, **args):
        return self.call("add_to_shopping_list", list_id=self.list_id, **args)

    def items(self):
        return self.call("get_shopping_list_items", list_id=self.list_id)["data"]["items"]

    def test_scales_each_recipe_before_merging_shared_ingredients(self):
        soup = self.recipe("Sopa", ["200 g arroz", "800 ml caldo"], 4)
        result = self.add(recipe_slugs=[self.rice, soup], target_servings=3)
        self.assertTrue(result["ok"], result)
        data = result["data"]
        self.assertEqual(data["target_servings"], 3)
        self.assertEqual([(r["slug"], r["base_servings"], r["multiplier"]) for r in data["recipes"]],
                         [(self.rice, 2, 1.5), (soup, 4, 0.75)])
        self.assertEqual({i["display"] for i in self.items()}, {"300 g arroz", "600 ml caldo"})

    def test_repeated_meals_count_and_text_entries_are_skipped(self):
        for day, slug in enumerate([self.rice, None, self.rice], 1):
            entry = self.call("set_mealplan_entry", date_str=f"2026-01-0{day}", entry_type="lunch",
                              title="Arroz" if slug else "Fuera", recipe_slug=slug)
            if slug is None:
                skipped = entry["id"]
        result = self.add(mealplan_start="2026-01-01", mealplan_end="2026-01-03", target_servings=4)
        data = result["data"]
        self.assertEqual(data["added"]["recipe_occurrences"], 2)
        self.assertEqual(data["recipes"][0]["occurrences"], 2)
        self.assertEqual(data["recipes"][0]["multiplier"], 2)
        self.assertEqual(data["skipped"], [{"entry": skipped, "reason": "text_only_entry"}])
        self.assertEqual([i["display"] for i in self.items()], ["400 g arroz"])

    def test_stale_plan_does_not_scale_a_replacement_recipe(self):
        self.call("set_mealplan_entry", date_str="2026-01-01", entry_type="lunch",
                  title="Arroz", recipe_slug=self.rice)
        replacement = Recipe(id="other", slug=self.rice, recipeServings=4)
        with patch.object(SqliteRecipeStore, "get_recipe", return_value=replacement):
            result = self.add(mealplan_start="2026-01-01", mealplan_end="2026-01-01", target_servings=3)
        self.assertEqual(result["error"]["code"], "invalid_response")
        self.assertEqual(self.items(), [])

    def test_invalid_base_blocks_entire_batch_even_with_a_textual_yield(self):
        self.add(items=["Pan"])
        before = self.items()
        other = self.recipe("Sopa", ["800 ml caldo"])
        for base in (None, 0, -1, True, "2", "token=do-not-echo", float("inf"), float("nan")):
            with self.subTest(base=base):
                if base is not None:
                    update = self.call("update_recipe", slug=other, patch={"recipeServings": base}, confirm=True)
                    self.assertTrue(update["ok"], update)
                stored = self.call("get_recipe", slug=other)["data"]["recipeServings"]
                self.assertIs(type(stored), type(base))
                if isinstance(base, float) and isnan(base):
                    self.assertTrue(isnan(stored))
                else:
                    self.assertEqual(stored, base)
                result = self.add(recipe_slugs=[self.rice, other], target_servings=3)
                self.assertEqual(result["error"]["code"], "invalid_argument")
                self.assertIn("recipeServings", result["error"]["message"])
                self.assertEqual(result["data"]["recipe_slug"], other)
                self.assertNotIn("do-not-echo", str(result))
                self.assertEqual(self.items(), before)

    def test_rejects_bad_targets_and_conflicting_modes(self):
        for args in ({"items": ["Pan"], "target_servings": 2},
                     {"recipe_slugs": [self.rice], "target_servings": 2, "servings_multiplier": 1.5},
                     {"recipe_slugs": [self.rice], "target_servings": 0},
                     {"recipe_slugs": [self.rice], "target_servings": -1}):
            with self.subTest(args=args):
                self.assertEqual(self.add(**args)["error"]["code"], "invalid_argument")
        self.assertEqual(self.items(), [])

    def test_mcp_does_not_coerce_booleans_strings_or_floats(self):
        for value in (True, False, "3", 3.0, 3.5):
            with self.subTest(value=value), self.assertRaisesRegex(ToolError, "target_servings"):
                self.add(recipe_slugs=[self.rice], target_servings=value)
        self.assertEqual(self.items(), [])

    def test_multiplier_limit_applies_per_recipe(self):
        for count in (41, 10**400):
            with self.subTest(count=count):
                result = self.add(recipe_slugs=[self.rice], target_servings=count)
                self.assertEqual(result["error"]["code"], "invalid_argument")
        self.assertEqual(self.items(), [])
        result = self.add(recipe_slugs=[self.rice], target_servings=40)
        self.assertEqual(result["data"]["recipes"][0]["multiplier"], 20)
        self.assertEqual([i["display"] for i in self.items()], ["2000 g arroz"])

    def test_legacy_multiplier_still_accepts_recipes_without_servings(self):
        soup = self.recipe("Sopa", ["800 ml caldo"])
        result = self.add(recipe_slugs=[soup], servings_multiplier=0.5)
        self.assertTrue(result["ok"], result)
        self.assertNotIn("target_servings", result["data"])
        self.assertEqual(set(result["data"]["recipes"][0]), {"id", "slug", "occurrences"})
        self.assertEqual([i["display"] for i in self.items()], ["400 ml caldo"])
