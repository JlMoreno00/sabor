# Sabor · La compra para tres

<!-- mcp-name: io.github.JlMoreno00/sabor -->

**José Luis Moreno Gamero** · Trabajo de Fin de Máster en Desarrollo con IA · BIG School

[Presentación en PDF](docs/tfm/presentacion.pdf) · [Código del TFM](https://github.com/JlMoreno00/sabor/tree/tfm/sabor) · [Referencia técnica](docs/reference.es.md#compra-para-un-número-fijo-de-comensales)

<!-- video-tfm -->
**Vídeo de la demostración** · Pendiente de grabación por el autor.

¿Qué cantidad de tomate hay que comprar para tres personas si el pan con tomate está pensado para dos y el gazpacho para cuatro? Con las recetas del ejemplo hacen falta **900 g**. Esta rama de Sabor permite pedir la compra completa para un número de personas y revisar cómo se ha hecho la cuenta.

![Prueba local para tres comensales. La lista agrupa el tomate de las dos recetas en una línea de 900 g.](docs/tfm/compra.png)

## Cómo probarlo

Abre una terminal en una carpeta nueva. Necesitas [Git](https://git-scm.com/downloads), [uv](https://docs.astral.sh/uv/getting-started/installation/) y conexión a internet para descargar el proyecto y sus dependencias. El comando usa Python 3.12. Si hace falta, uv descarga el intérprete y prepara un entorno aislado.

```sh
git clone --branch tfm/sabor --single-branch https://github.com/JlMoreno00/sabor.git
cd sabor
uv run --no-project --python 3.12 --with-requirements requirements.txt python scripts/demo_visual.py --abrir
```

Si el navegador no se abre, copia la dirección `http://127.0.0.1:…` que imprime la terminal. **No se necesitan cuenta, contraseña, clave de IA ni Docker**. Mantén la terminal abierta durante la prueba y pulsa `Ctrl+C` al terminar.

1. Pulsa **Probar el menú para 3**. El ejemplo ejecuta dos peticiones al servidor local y permite ver el resultado de cada una.
2. En la primera, el gazpacho solo indica «4 raciones» como texto. Falta su valor numérico. Sabor identifica la receta, devuelve `invalid_argument` y la lista queda vacía.
3. Pulsa **Ver la compra corregida**. En la segunda petición ya se han confirmado las cuatro raciones. Comprueba los 180 g de pan, 900 g de tomate, 45 ml de aceite de oliva y 90 g de pepino.
4. Cambia a **4** y vuelve a probar. El tomate pasa a 1.200 g. Abre **Ver resultado en JSON** para inspeccionar los factores devueltos.

Cada ejecución crea dos recetas ficticias, un menú de dos días y una lista en SQLite temporal. El cliente lee la lista tras ambas peticiones y comprueba el resultado. Los datos se eliminan al cerrar la sesión de prueba. La página solo escucha en el propio equipo.

### Prueba desde la terminal

Desde el directorio `sabor`, este comando ejecuta el mismo caso sin navegador. Admite de 1 a 40 comensales para este menú. Añade `--json` si quieres procesar la respuesta.

```sh
uv run --no-project --python 3.12 --with-requirements requirements.txt python scripts/demo_raciones.py --personas 3
```

## De dónde parte el trabajo

Sabor es un proyecto personal de código abierto. Un asistente utiliza sus herramientas mediante el protocolo MCP para consultar recetas, organizar el menú y generar la lista de la compra. Puede trabajar con SQLite, PostgreSQL o Mealie. La demostración se concentra en la compra con SQLite.

- **Proyecto previo.** [Versión 0.5.0 publicada en PyPI](https://pypi.org/project/sabor-mcp/0.5.0/) · [Web del proyecto](https://sabor.jmoreno-dev.tech/) · [Código del que parte esta rama](https://github.com/JlMoreno00/sabor/tree/3229a1894c13f4382be209961582fb76cba00e32). La herramienta ya admitía un factor común por petición. Para aplicar factores distintos había que separar las operaciones.
- **Aportación del TFM.** El parámetro opcional `target_servings` de `add_to_shopping_list` ajusta cada receta antes de agrupar ingredientes. Se añaden validaciones, pruebas de regresión, un cliente MCP reproducible y una vista local para observar el proceso. [Cambio inicial del servidor y sus pruebas](https://github.com/JlMoreno00/sabor/commit/1fb9bd19888069c4e21463f113a6f0914bc1063f).
- **Dónde se ejecuta.** La mejora está publicada como código en la rama `tfm/sabor` y se ejecuta en local. El paquete 0.5.0 de PyPI corresponde al proyecto anterior. Para evaluar esta ampliación, usa los comandos de esta página.

## Cómo se calcula la compra

Para cada aparición de una receta, Sabor divide los comensales solicitados entre las raciones originales y multiplica por ese factor cada ingrediente medible. Después agrupa los ingredientes compatibles.

| Receta | Raciones originales | Tomate original | Factor para tres | Tomate ajustado |
| --- | ---: | ---: | ---: | ---: |
| Pan con tomate | 2 | 200 g | 3 ÷ 2 = 1,5 | 300 g |
| Gazpacho | 4 | 800 g | 3 ÷ 4 = 0,75 | 600 g |
| **Compra total** | | **1.000 g** | | **900 g** |

La receta del pan aumenta y la del gazpacho disminuye. Un solo factor no puede hacer ambas cosas a la vez.

### Decisiones y límites

- El cliente debe contar con la aprobación del usuario antes de modificar una lista real. Este ejemplo escribe exclusivamente en datos temporales.
- El nuevo modo admite una selección de recetas o un intervalo de fechas. Cuenta las repeticiones e informa de las entradas de calendario que solo contienen texto.
- El objetivo es un entero positivo. Las raciones originales proceden de `recipeServings`. Inferirlas de texto libre podría confundir raciones con unidades, bandejas o piezas.
- Todos los factores deben ser mayores que cero y como máximo 20. Si una receta incumple estas condiciones, se rechaza el conjunto antes de enviarlo al almacén. Para 41 personas el pan necesitaría un factor de 20,5. El máximo de 40 de la demo depende de estas dos recetas.
- Si usas `target_servings`, omite `items` y deja `servings_multiplier` en 1. Sabor rechaza toda la petición si incluyes `items` o indicas un multiplicador distinto de 1. Sin el parámetro nuevo se mantiene el funcionamiento anterior. El ejemplo comprueba el esquema MCP antes de escribir para detectar servidores antiguos.
- Las cantidades son proporcionales. La prueba no redondea a envases comerciales ni comprueba transacciones ante fallos de servicios externos.

## Arquitectura

El navegador envía el número de comensales al servidor local de demostración. Un cliente Python inicia Sabor como proceso independiente y usa MCP por entrada y salida estándar. Sabor calcula los factores, aplica las reglas de compra y devuelve la lista que ha guardado en SQLite. El cálculo se puede repetir sin ejecutar un modelo de lenguaje.

| Ruta | Responsabilidad |
| --- | --- |
| [`sabor/server.py`](sabor/server.py) | Servidor MCP y registro de herramientas. |
| [`sabor/tools/shopping_items.py`](sabor/tools/shopping_items.py) | Validación de la petición, cálculo por receta y preparación del lote. |
| [`sabor/store/`](sabor/store/) | Adaptadores de datos. El ejemplo utiliza [SQLite](sabor/store/sqlite.py). |
| [`scripts/demo_raciones.py`](scripts/demo_raciones.py) | Cliente MCP, recetas de prueba y comprobación independiente de las cantidades. |
| [`scripts/demo_visual.py`](scripts/demo_visual.py) y [`docs/tfm/demo.html`](docs/tfm/demo.html) | Servidor local de Python y vista en HTML, CSS y JavaScript. |
| [`tests/`](tests/) | Contratos y pruebas automatizadas. |

## Uso de IA y comprobaciones

Codex generó propuestas de código, pruebas, documentación y material de presentación para esta ampliación. Las comprobaciones separan lo que propone la IA de lo que hace el programa. Por ejemplo, el cliente contrasta la lista guardada con cantidades por persona calculadas por separado. También verifica que, si falta el dato de la segunda receta, la primera no llega a añadirse.

```sh
uv run --no-project --python 3.12 --with-requirements requirements.txt --with pytest python -m pytest -q tests/test_target_servings.py tests/test_demo_raciones.py tests/test_demo_visual.py
```

- [Pruebas del servidor](tests/test_target_servings.py) cubren raciones inválidas, recetas repetidas, cambios de identidad, límites y compatibilidad.
- [Pruebas del cliente](tests/test_demo_raciones.py) comprueban el servidor antiguo y el aislamiento de la configuración local.
- [Pruebas HTTP](tests/test_demo_visual.py) verifican las rutas, el origen de las peticiones y el tratamiento de errores. La secuencia de cuatro pasos del inicio permite comprobar la interfaz en el navegador.

En la validación local se comparó la salida HTTP con la de la terminal para cada grupo de 1 a 40 personas. En los 40 casos el primer intento dejó cero artículos y la lista corregida coincidió con las cantidades previstas. Para ejecutar la batería completa consulta [CONTRIBUTING.md](CONTRIBUTING.md).

## Proyecto original y licencia

[Guía del producto en español](README.es.md) · [Original English README](https://github.com/JlMoreno00/sabor/blob/3229a1894c13f4382be209961582fb76cba00e32/README.md) · [Instalación general](docs/install.es.md) · [Arquitectura de Sabor](docs/architecture.md)

El código se distribuye bajo [AGPL-3.0](LICENSE). Identidad visual de Sabor, JL Moreno, 2026, bajo [CC BY-SA 4.0](docs/marca/LICENSE.md).

### Install it with your agent

For the published version of Sabor, follow the [agent installation guide](llms-install.md). The serving adjustments and the browser demo in this branch run directly from the checkout. See the [local demo instructions](#cómo-probarlo) above.
