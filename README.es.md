[English](https://github.com/JlMoreno00/sabor/blob/main/README.md) · **Español**

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/JlMoreno00/sabor/main/docs/marca/plantillas/banner-readme-oscuro.png">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/JlMoreno00/sabor/main/docs/marca/plantillas/banner-readme-claro.png">
    <img alt="Sabor logo" src="https://raw.githubusercontent.com/JlMoreno00/sabor/main/docs/marca/plantillas/banner-readme-claro.png" width="100%">
  </picture>
</p>

# Sabor

**Pregunta qué hay de comer. Tu agente ya lo tiene pensado.**

Cada semana me tocaba pensar qué comer y hacer la lista. Así que hice Sabor.

Sabor es un ecosistema open source (servidor MCP y skills) para que tu propio agente (ChatGPT, Claude o el que ya uses) se encargue de la cocina de casa. Gratis.

Web: [sabor.jmoreno-dev.tech](https://sabor.jmoreno-dev.tech)

## Qué hace por ti

- **Busca recetas.** En tu recetario, o las importa de webs y vídeos de cocina.
- **Planifica la semana.** Le pides el menú a tu agente. Tú decides qué se come.
- **Hace la lista de la compra.** Ajustada a las raciones, sin hacer cuentas a mano.
- **Llena la despensa (opcional).** Con el ticket del súper, sin apuntar a mano lo que compras.

> Tú: «Planifica el menú de la semana y hazme la lista de la compra.»\
> Tu agente te propone un menú con tus recetas. Cambias lo que quieras.\
> Te devuelve la lista de la compra, ajustada a las raciones.

## El que piensa es tu agente

Sabor no lleva ningún modelo de IA dentro. Trabaja tu agente. Sabor le pone las manos en la cocina.

## Tus recetas, donde tú quieras

- **SQLite** por defecto. Las recetas se quedan en tu ordenador.
- **Mealie**, si ya lo usas.
- **Supabase o Postgres**, si las quieres en la nube.

## Instálalo con tu agente

Pega esto en tu agente:

```text
Instala y configura Sabor (un servidor MCP para recetas, menús y listas de la
compra) siguiendo https://github.com/JlMoreno00/sabor/blob/main/llms-install.md
Configúralo solo con `uvx --python ">=3.12" sabor-mcp setup` en una terminal.
No me pidas secretos en el chat ni los repitas: los escribo yo con
`uvx --python ">=3.12" sabor-mcp setup secret <nombre>`.
Verifica con `uvx --python ">=3.12" sabor-mcp doctor --json`.
```

Te hace unas pocas preguntas, de una en una, y deja Sabor listo.

¿Prefieres hacerlo tú? Necesitas Python 3.12+ y uv:

```sh
uvx --python ">=3.12" sabor-mcp
```

También en Docker: `ghcr.io/jlmoreno00/sabor`

Versión 0.5.0, en PyPI y en el registro oficial de MCP.

## Por dentro

**Funcionalidades principales**

- Recetas: crear, buscar, editar e importar desde webs y vídeos.
- Menú semanal: añadir, consultar y vaciar comidas, con vista previa antes de vaciar.
- Lista de la compra: sale de un menú o de recetas sueltas, ajusta raciones y descuenta lo que ya hay en la despensa.
- Despensa: productos con cantidad y caducidad, y entrada desde el ticket del súper.
- Extras opcionales: sincronización con Bring!, precios de Mercadona y nutrición con Mealie.

**Stack:** Python 3.12, MCP (FastMCP) por stdio y HTTP, SQLite con FTS5, Postgres/Supabase opcional, Docker, pytest, Ruff y GitHub Actions.

**Ejecutar desde el código.** Hacen falta Git y [uv](https://docs.astral.sh/uv/). La demo usa datos ficticios y una base temporal; no pide cuentas ni claves:

```sh
git clone https://github.com/JlMoreno00/sabor.git
cd sabor
uv run --python 3.12 python examples/demo/demo.py
```

Tests: `uv run --python 3.12 --with pytest python -m pytest -q`

**Estructura**

```text
sabor/          servidor MCP
  core/         configuración, registro de herramientas y errores
  tools/        recetas, menú, lista de la compra y despensa
  importing/    importación desde webs y vídeos
  store/        almacenes: SQLite, Postgres y Mealie
  pantry/       despensa
  pricing/      precios
  sync/         sincronización con Bring!
nutrition/      cálculo nutricional
skills/         instrucciones para el agente
examples/demo/  demo de principio a fin
tests/          tests automáticos
docs/           documentación, marca y entrega del TFM
```

**Despliegue:** [web](https://sabor.jmoreno-dev.tech), [PyPI](https://pypi.org/project/sabor-mcp/) y `ghcr.io/jlmoreno00/sabor`. Sabor se ejecuta en el equipo de cada persona y no tiene inicio de sesión, así que no hay usuario de prueba.

## Trabajo Fin de Máster

Sabor es mi TFM del Máster de Desarrollo con IA de BIG school.

- [Diapositivas (PDF)](https://github.com/JlMoreno00/sabor/blob/main/docs/tfm/presentacion.pdf)
- [Demo en ChatGPT (vídeo de 2:36)](https://github.com/JlMoreno00/sabor/blob/main/docs/tfm/demo-chatgpt.mp4)
- [Criterios, proceso y límites](https://github.com/JlMoreno00/sabor/blob/main/docs/tfm/README.md)
- [Vídeo de presentación (4:40)](https://youtu.be/0JAi6GKPpNg)

## Documentación

- [Instalación](https://github.com/JlMoreno00/sabor/blob/main/docs/install.es.md)
- [Guía de instalación para agentes](https://github.com/JlMoreno00/sabor/blob/main/llms-install.md)
- [Referencia técnica](https://github.com/JlMoreno00/sabor/blob/main/docs/reference.es.md)
- [Configuración y operación](https://github.com/JlMoreno00/sabor/blob/main/docs/operations.md)
- [Arquitectura](https://github.com/JlMoreno00/sabor/blob/main/docs/architecture.md)
- [Usar Supabase](https://github.com/JlMoreno00/sabor/blob/main/docs/supabase-agentes.md)
- [Changelog](https://github.com/JlMoreno00/sabor/blob/main/CHANGELOG.md)
- [Manual de marca](https://github.com/JlMoreno00/sabor/blob/main/docs/marca/manual-de-marca.md)

## Licencia

[AGPL-3.0](https://github.com/JlMoreno00/sabor/blob/main/LICENSE). Gratis y open source.
