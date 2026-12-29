"""Ejemplo reproducible con un cliente MCP real, datos ficticios y SQLite temporal."""
import argparse
import asyncio
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory, TemporaryFile

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

ROOT = Path(__file__).resolve().parents[1]
PERIODO = {"mealplan_start": "2026-10-19", "mealplan_end": "2026-10-20"}
MENU = (
    ("Pan con tomate", 2, ["120 g de pan", "200 g de tomate", "10 ml de aceite de oliva"],
     "Tostar el pan y repartir el tomate rallado y el aceite.", "breakfast", PERIODO["mealplan_start"]),
    ("Gazpacho", 4, ["800 g de tomate", "120 g de pepino", "40 ml de aceite de oliva"],
     "Triturar los ingredientes y enfriar.", "lunch", PERIODO["mealplan_end"]),
)


async def llamar(cliente, herramienta, *, error_esperado=False, **argumentos):
    respuesta = await cliente.call_tool(herramienta, argumentos)
    if respuesta.isError:
        raise RuntimeError(f"Ha fallado la llamada MCP a {herramienta}.")
    datos = respuesta.structuredContent or json.loads(respuesta.content[0].text)
    if datos.get("ok") is False and not error_esperado:
        raise RuntimeError(f"{herramienta}: {datos['error']['code']}")
    return datos


async def preparar_menu(cliente):
    herramientas = (await cliente.list_tools()).tools
    compra = next((h for h in herramientas if h.name == "add_to_shopping_list"), None)
    if compra is None or "target_servings" not in compra.inputSchema["properties"]:
        raise RuntimeError("Esta versión no admite target_servings. Usa el código de la rama del TFM.")
    recetas = []
    for nombre, base, ingredientes, paso, tipo, fecha in MENU:
        receta = await llamar(cliente, "create_recipe", name=nombre, ingredients=ingredientes,
                              instructions=[paso], recipe_yield=f"{base} raciones")
        slug = receta["slug"]
        await llamar(cliente, "set_mealplan_entry", date_str=fecha, entry_type=tipo,
                     title=nombre, recipe_slug=slug)
        recetas.append((slug, base))
    return recetas


async def fijar_base(cliente, receta):
    slug, base = receta
    await llamar(cliente, "update_recipe", slug=slug, patch={"recipeServings": base}, confirm=True)


async def leer_lista(cliente, lista):
    respuesta = await llamar(cliente, "get_shopping_list_items", list_id=lista)
    return respuesta["data"]["items"]


async def demostracion(cliente, personas):
    recetas = await preparar_menu(cliente)
    pan, gazpacho = recetas
    await fijar_base(cliente, pan)
    lista = (await llamar(cliente, "create_shopping_list", name="Compra de ejemplo"))["id"]
    peticion = dict(list_id=lista, target_servings=personas, **PERIODO)

    # El texto «4 raciones» no sustituye al campo numérico. Comprobar la lista por MCP.
    fallo = await llamar(cliente, "add_to_shopping_list", error_esperado=True, **peticion)
    if (fallo.get("error", {}).get("code") != "invalid_argument"
            or fallo.get("data", {}).get("recipe_slug") != gazpacho[0]
            or await leer_lista(cliente, lista)):
        raise RuntimeError("La prueba de raciones incompletas no ha protegido la lista.")

    await fijar_base(cliente, gazpacho)
    calculo = (await llamar(cliente, "add_to_shopping_list", **peticion))["data"]
    lineas = await leer_lista(cliente, lista)
    # Oráculo independiente por comensal, también comprueba la agrupación de ingredientes.
    por_persona = {("pan", "g"): 60, ("tomate", "g"): 300, ("pepino", "g"): 30,
                   ("aceite de oliva", "ml"): 15}
    cantidades = {(i["food"]["name"], i["unit"]["name"]): i["quantity"] for i in lineas}
    esperado = {clave: cantidad * personas for clave, cantidad in por_persona.items()}
    factores = {r["slug"]: r["multiplier"] for r in calculo["recipes"]}
    if (len(lineas) != len(esperado) or cantidades != esperado
            or factores != {slug: personas / base for slug, base in recetas}):
        raise RuntimeError("Las cantidades o los factores no coinciden con el cálculo manual.")
    # Mantener el orden del menú aunque el servidor devuelva las recetas en otro orden.
    factores_menu = {slug: factores[slug] for slug, _ in recetas}
    return {"personas": personas, "rechazo": fallo["error"]["code"], "lineas_tras_rechazo": 0,
            "factores": factores_menu, "lista": [item["display"] for item in lineas]}


async def ejecutar(personas):
    with TemporaryDirectory(prefix="sabor-demo-") as carpeta, TemporaryFile(mode="w+") as registro:
        config = Path(carpeta, "config.toml")
        config.write_text("", encoding="utf-8")
        servidor = StdioServerParameters(
            command=sys.executable, args=["-m", "sabor", "--transport", "stdio"], cwd=ROOT,
            env={"HOME": carpeta, "SABOR_CONFIG": str(config), "SABOR_STORE": "sqlite",
                 "SABOR_STORE_DB": str(Path(carpeta, "demo.db")), "SABOR_DATA_DIR": carpeta,
                 "SABOR_TOOLSETS": "core", "MEALIE_BASE_URL": "", "PYTHONDONTWRITEBYTECODE": "1"})
        async with stdio_client(servidor, errlog=registro) as (entrada, salida):
            async with ClientSession(entrada, salida) as cliente:
                await cliente.initialize()
                return await demostracion(cliente, personas)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--personas", type=int, default=3, help="De 1 a 40 en este menú")
    parser.add_argument("--json", action="store_true", help="Mostrar el resultado en JSON")
    args = parser.parse_args()
    if not 1 <= args.personas <= 40:
        parser.error("Este menú admite de 1 a 40 personas (factor máximo de 20 para el pan).")
    datos = asyncio.run(asyncio.wait_for(ejecutar(args.personas), timeout=45))
    if args.json:
        print(json.dumps(datos, ensure_ascii=False, indent=2))
        return
    print(f"SABOR   /   Compra para {args.personas} {'persona' if args.personas == 1 else 'personas'}")
    print("MCP por stdio con SQLite temporal\n")
    print("1. Falta la base numérica del gazpacho. Sabor rechaza la petición.")
    print("   Respuesta: invalid_argument. Lista comprobada: 0 artículos.\n")
    print("2. Tras indicar que el gazpacho rinde 4 raciones, se repite la petición.")
    for (nombre, base, *_), valor in zip(MENU, datos["factores"].values(), strict=True):
        factor = f"{valor:g}".replace(".", ",")
        print(f"   {nombre:<18} {args.personas} / {base} = {factor}")
    print("\n3. Lista leída de Sabor")
    for linea in datos["lista"]:
        print(f"   {linea}")
    print("\nLas cuatro cantidades coinciden con el cálculo manual.")


if __name__ == "__main__":
    main()
