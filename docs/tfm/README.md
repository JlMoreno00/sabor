# Sabor · Trabajo Fin de Máster

Máster de Desarrollo con IA, BIG school.

Sabor permite que el agente de IA que ya usas busque recetas, planifique la semana y prepare la lista de la compra. El agente entiende la petición; Sabor guarda los datos, hace las cuentas y pide confirmación antes de los cambios delicados.

- [Diapositivas en PDF](presentacion.pdf) y [en PowerPoint](presentacion.pptx)
- [Demo en ChatGPT](demo-chatgpt.mp4): vídeo de 2:36 con un recetario real. Las esperas están aceleradas y se indica en pantalla.
- [Demo ejecutable](../../examples/demo/demo.py)
- [Web del proyecto](https://sabor.jmoreno-dev.tech)
- [Vídeo de presentación (4:40)](https://youtu.be/0JAi6GKPpNg)

## Dónde ver cada criterio

| Criterio | Dónde está |
|---|---|
| Originalidad | Una cocina doméstica que maneja tu propio agente, en español y sin modelo de IA dentro |
| Arquitectura | [Documento de arquitectura](../architecture.md); almacenes intercambiables en [`sabor/store/`](../../sabor/store/) |
| Buenas prácticas | [Guía de contribución](../../CONTRIBUTING.md), [changelog](../../CHANGELOG.md) y versiones publicadas |
| Seguridad | [Política de seguridad](../../SECURITY.md), importación que rechaza direcciones de red privadas en [`tools.py`](../../sabor/importing/tools.py) y secretos fuera del código en [`secrets_store.py`](../../sabor/secrets_store.py) |
| Testing | [`tests/`](../../tests/) y [GitHub Actions](https://github.com/JlMoreno00/sabor/actions) |
| Uso de IA | Tres tipos de uso, explicados abajo |
| Funcionalidad | Demo ejecutable, paquete en PyPI e imagen de Docker |

## Calidad comprobada

Medido el 30 de diciembre de 2026 sobre el commit `3229a18`, en local y sin base de datos Postgres:

- 1.244 tests superados y 48 omitidos. Los tests de Postgres necesitan una base de datos y en GitHub Actions se ejecutan con una real.
- 87 % de cobertura de líneas en `sabor/` y `nutrition/`.
- Ruff sin avisos.

## El papel de la IA

Desarrollo con el agente Pi y gentle-shell, la herramienta de Alan Buscaglia, profesor del máster. En Sabor, la IA aparece de tres formas:

1. **En el producto.** Sabor es un servidor MCP: cualquier agente compatible puede usar sus herramientas. No incluye ningún modelo ni envía recetas a proveedores de IA.
2. **En las instrucciones.** Las [skills](../../skills/) enseñan al agente a instalar Sabor, importar recetas y usar la despensa.
3. **En la revisión.** CodeRabbit comenta los cambios, pero no puede bloquearlos ni aprobarlos: [así está configurado](../../.coderabbit.yaml). La decisión final es de una persona.

## Decisiones principales

- **El modelo queda fuera.** Cada persona elige su agente y Sabor no necesita claves de IA.
- **SQLite por defecto.** Funciona sin crear cuentas. Mealie y Postgres son opcionales.
- **Vista previa y confirmación.** Los cambios de la despensa llevan una huella de lo que se ha enseñado. Si los datos cambian entre medias, hay que revisarlos otra vez.
- **No adivinar.** Si una cantidad no se entiende, se conserva el texto de la receta.

## Límites conocidos

- Con Mealie y la nutrición activada, una receta con ingredientes mal estructurados no se puede enlazar al menú. En el vídeo se guarda solo el nombre del plato.
- Al ajustar raciones, los ingredientes sin una unidad reconocida mantienen la cantidad original. En la demo ocurre con «2 zanahorias» y «2 cucharadas de aceite de oliva», y aparecen marcados.
- El transporte HTTP no tiene autenticación. Debe quedarse en el propio equipo o detrás de un acceso protegido.
- Sin Mealie no hay interfaz web para explorar las recetas: todo pasa por el agente.
