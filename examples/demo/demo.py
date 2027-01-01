"""Demo de Sabor de principio a fin, sin agente, cuentas ni claves.

Arranca el servidor MCP por stdio con una base de datos temporal, hace las mismas
llamadas que haría un agente y borra todo al terminar.

Uso, desde la raíz del repositorio:

    uv run --python 3.12 python examples/demo/demo.py
    uv run --python 3.12 python examples/demo/demo.py --pausa   # espera Intro en cada paso
"""

import argparse
import asyncio
from datetime import date, timedelta
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

ROOT = Path(__file__).resolve().parents[2]

RECETAS = [
    {
        "name": "Lentejas con verduras",
        "recipe_yield": "4 raciones",
        "ingredients": ["400 g de lentejas", "2 zanahorias", "1 cebolla", "2 cucharadas de aceite de oliva"],
        "instructions": ["Sofríe la verdura.", "Añade las lentejas y cuece 35 minutos."],
    },
    {
        "name": "Tortilla de patatas",
        "recipe_yield": "4 raciones",
        "ingredients": ["6 huevos", "800 g de patatas", "1 cebolla", "100 ml de aceite de oliva"],
        "instructions": ["Confita la patata y la cebolla.", "Cuaja con el huevo batido."],
    },
]
DESPENSA = [
    {"op": "add", "name": "lentejas", "quantity": 1, "unit": "kg"},
    {"op": "add", "name": "patatas", "quantity": 300, "unit": "g"},
]


class Demo:
    def __init__(self, session, pausa):
        self.session, self.pausa, self.paso = session, pausa, 0

    def titulo(self, texto):
        if self.pausa and self.paso:
            input("\n[Intro para seguir] ")
        self.paso += 1
        print(f"\n{self.paso}. {texto}\n" + "-" * 60)

    async def llama(self, tool, **args):
        print(f"→ {tool}({', '.join(args)})")
        result = await self.session.call_tool(tool, args)
        text = "".join(c.text for c in result.content if c.type == "text")
        data = json.loads(text)
        if result.isError or (isinstance(data, dict) and data.get("ok") is False):
            raise RuntimeError(f"{tool} ha fallado: {text[:400]}")
        return data


async def recorrido(demo):
    lunes = date.today() + timedelta(days=7 - date.today().weekday())
    semana = {"start_date": str(lunes), "end_date": str(lunes + timedelta(days=6))}

    demo.titulo("El agente guarda dos recetas")
    slugs = []
    for receta in RECETAS:
        creada = await demo.llama("create_recipe", **receta)
        slugs.append(creada["slug"])
        print(f"  guardada: {creada['name']}")

    demo.titulo("La despensa se actualiza con vista previa")
    previa = await demo.llama("edit_pantry", changes=DESPENSA)
    guardado = (await demo.llama("get_pantry"))["data"]["items"]
    print(f"  tras la vista previa hay {len(guardado)} productos guardados")
    await demo.llama(
        "edit_pantry", changes=DESPENSA, confirm=True,
        preview_digest=previa["data"]["preview_digest"],
    )
    guardado = (await demo.llama("get_pantry"))["data"]["items"]
    print(f"  tras confirmar hay {len(guardado)}: " + ", ".join(i["name"] for i in guardado))

    demo.titulo("Las recetas pasan al menú de la semana que viene")
    for dia, (receta, slug) in enumerate(zip(RECETAS, slugs)):
        await demo.llama(
            "set_mealplan_entry", date_str=str(lunes + timedelta(days=dia)),
            entry_type="lunch", title=receta["name"], recipe_slug=slug,
        )
    menu = await demo.llama("get_mealplan_week", **semana)
    for entrada in menu["entries"]:
        print(f"  {entrada['date']}  comida  {entrada['title']}")

    demo.titulo("La lista de la compra sale del menú, para 2 personas en vez de 4")
    lista = await demo.llama("get_or_create_shopping_list", name="Compra semanal")
    añadido = await demo.llama(
        "add_to_shopping_list", list_id=lista["id"], servings_multiplier=0.5,
        mealplan_start=semana["start_date"], mealplan_end=semana["end_date"],
    )
    productos = await demo.llama("get_shopping_list_items", list_id=lista["id"])
    for item in productos["data"]["items"]:
        nota = "   (ya está en la despensa)" if item["checked"] else ""
        if item["quantity"] is None:
            nota += "   (sin ajustar: Sabor conserva la cantidad de la receta)"
        print(f"  [{'x' if item['checked'] else ' '}] {item['display']}{nota}")

    for item in añadido["data"]["pantry_coverage"]["items"]:
        if item.get("missing"):
            print(f"  De {item['name']} hay una parte en casa. Falta: {item['missing']}")

    demo.titulo("Vaciar el menú no borra nada sin confirmación")
    previa = await demo.llama("clear_mealplan_week", **semana)
    menu = await demo.llama("get_mealplan_week", **semana)
    print(f"  se borrarían {previa['count']} comidas; siguen guardadas {menu['total']}")
    print("\nDemo terminada. La base de datos temporal se ha borrado.")


async def main(pausa):
    with TemporaryDirectory(prefix="sabor-demo-") as carpeta:
        servidor = StdioServerParameters(
            command=sys.executable,
            args=["-m", "sabor"],
            cwd=str(ROOT),
            env={
                "HOME": carpeta,
                "SABOR_DATA_DIR": carpeta,
                "SABOR_STORE_DB": str(Path(carpeta) / "sabor.db"),
                "SABOR_TOOLSETS": "core,import,shopping_sync,pantry",
                "PYTHONDONTWRITEBYTECODE": "1",
            },
        )
        with open(Path(carpeta) / "servidor.log", "w") as log:
            async with stdio_client(servidor, errlog=log) as (lee, escribe):
                async with ClientSession(lee, escribe) as session:
                    await session.initialize()
                    await recorrido(Demo(session, pausa))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Demo de Sabor con datos ficticios")
    parser.add_argument("--pausa", action="store_true", help="espera Intro entre pasos")
    asyncio.run(main(parser.parse_args().pausa))
