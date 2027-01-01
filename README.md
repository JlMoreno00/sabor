**English** · [Español](https://github.com/JlMoreno00/sabor/blob/main/README.es.md)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/JlMoreno00/sabor/main/docs/marca/plantillas/banner-readme-oscuro.png">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/JlMoreno00/sabor/main/docs/marca/plantillas/banner-readme-claro.png">
    <img alt="Sabor logo" src="https://raw.githubusercontent.com/JlMoreno00/sabor/main/docs/marca/plantillas/banner-readme-claro.png" width="100%">
  </picture>
</p>

# Sabor

<!-- mcp-name: io.github.JlMoreno00/sabor -->

**Ask what's for dinner. Your agent already has it planned.**

Every week I had to figure out what to cook and write the shopping list. So I built Sabor.

Sabor is an open-source ecosystem (MCP server and skills) that lets your own agent (ChatGPT, Claude or whichever you already use) take care of the cooking at home. Free.

Website: [sabor.jmoreno-dev.tech](https://sabor.jmoreno-dev.tech)

## What it does for you

- **Finds recipes.** It searches your recipe book or imports recipes from websites and cooking videos.
- **Plans the week.** You ask your agent for the menu. You decide what gets cooked.
- **Makes the shopping list.** Scaled to your servings, no maths by hand.
- **Fills the pantry (optional).** From your supermarket receipt, so you don't have to write down what you bought.

> You: "Plan this week's menu and make the shopping list."\
> Your agent suggests a menu from your recipes. You change what you want.\
> You get the shopping list back, scaled to the servings.

## Your agent does the thinking

Sabor has no AI model inside. Your agent does the work. Sabor gives it hands in the kitchen.

## Your recipes, wherever you want

- **SQLite** by default. Your recipes stay on your computer.
- **Mealie**, if you already use it.
- **Supabase or Postgres**, if you want them in the cloud.

## Install it with your agent

Paste this into your agent:

```text
Install and configure Sabor (an MCP server for recipes, meal plans and shopping
lists) by following https://github.com/JlMoreno00/sabor/blob/main/llms-install.md
Configure it only with `uvx --python ">=3.12" sabor-mcp setup` in a terminal.
Never ask me for secrets in the chat and never repeat them: I type them myself with
`uvx --python ">=3.12" sabor-mcp setup secret <name>`.
Verify with `uvx --python ">=3.12" sabor-mcp doctor --json`.
```

It asks you a few questions, one at a time, and leaves Sabor ready to use.

Rather do it yourself? You need Python 3.12+ and uv:

```sh
uvx --python ">=3.12" sabor-mcp
```

Also on Docker: `ghcr.io/jlmoreno00/sabor`

Version 0.5.0, on PyPI and in the official MCP registry.

## Under the hood

**Main features**

- Recipes: create, search, edit and import from websites and videos.
- Weekly menu: add, read and clear meals, with a preview before clearing.
- Shopping list: built from a menu or single recipes, scaled to servings, minus what the pantry already covers.
- Pantry: items with amount and expiry date, filled from a supermarket receipt.
- Optional extras: Bring! sync, Mercadona prices and nutrition with Mealie.

**Stack:** Python 3.12, MCP (FastMCP) over stdio and HTTP, SQLite with FTS5, optional Postgres/Supabase, Docker, pytest, Ruff and GitHub Actions.

**Run from source.** You need Git and [uv](https://docs.astral.sh/uv/). The demo uses made-up data and a temporary database; no accounts or keys:

```sh
git clone https://github.com/JlMoreno00/sabor.git
cd sabor
uv run --python 3.12 python examples/demo/demo.py
```

Tests: `uv run --python 3.12 --with pytest python -m pytest -q`

**Structure**

```text
sabor/          MCP server
  core/         settings, tool registry and errors
  tools/        recipes, menu, shopping list and pantry
  importing/    import from websites and videos
  store/        storage: SQLite, Postgres and Mealie
  pantry/       pantry
  pricing/      prices
  sync/         Bring! sync
nutrition/      nutrition calculation
skills/         instructions for the agent
examples/demo/  end-to-end demo
tests/          automated tests
docs/           documentation, brand and master's thesis files
```

**Deployment:** [website](https://sabor.jmoreno-dev.tech), [PyPI](https://pypi.org/project/sabor-mcp/) and `ghcr.io/jlmoreno00/sabor`. Sabor runs on each person's own computer and has no login, so there is no test user.

## Master's final project (TFM)

Sabor is my final project for BIG school's Máster de Desarrollo con IA.

- [Slides (PDF, Spanish)](https://github.com/JlMoreno00/sabor/blob/main/docs/tfm/presentacion.pdf)
- [Demo in ChatGPT (2:36 video, Spanish)](https://github.com/JlMoreno00/sabor/blob/main/docs/tfm/demo-chatgpt.mp4)
- [Criteria, process and limits (Spanish)](https://github.com/JlMoreno00/sabor/blob/main/docs/tfm/README.md)
- [Presentation video (4:40, Spanish)](https://youtu.be/0JAi6GKPpNg)

## Documentation

- [Install](https://github.com/JlMoreno00/sabor/blob/main/docs/install.md)
- [Install guide for agents](https://github.com/JlMoreno00/sabor/blob/main/llms-install.md)
- [Technical reference](https://github.com/JlMoreno00/sabor/blob/main/docs/reference.md)
- [Configuration and operations](https://github.com/JlMoreno00/sabor/blob/main/docs/operations.md)
- [Architecture](https://github.com/JlMoreno00/sabor/blob/main/docs/architecture.md)
- [Using Supabase](https://github.com/JlMoreno00/sabor/blob/main/docs/supabase-agentes.md)
- [Changelog](https://github.com/JlMoreno00/sabor/blob/main/CHANGELOG.md)
- [Brand guide](https://github.com/JlMoreno00/sabor/blob/main/docs/marca/manual-de-marca.md)

## License

[AGPL-3.0](https://github.com/JlMoreno00/sabor/blob/main/LICENSE). Free and open source.
