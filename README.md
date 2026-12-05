**English** · [Español](https://github.com/JlMoreno00/sabor/blob/main/README.es.md)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/JlMoreno00/sabor/main/docs/marca/plantillas/banner-readme-oscuro.png">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/JlMoreno00/sabor/main/docs/marca/plantillas/banner-readme-claro.png">
    <img alt="Sabor · Lo que se cuece en tu casa." src="https://raw.githubusercontent.com/JlMoreno00/sabor/main/docs/marca/plantillas/banner-readme-claro.png" width="100%">
  </picture>
</p>

# Sabor

<!-- mcp-name: io.github.JlMoreno00/sabor -->

**Ask your agent for this week's menu and get the shopping list back.**

Sabor is for people who cook at home and already use an AI agent: ChatGPT, Claude or
any other MCP client. It is an MCP server with skills for your agent. Your agent does the
thinking; Sabor gives it your recipes, the week's plan and the shopping list to work
with. There is no AI model inside Sabor.

Free and open source (AGPL-3.0). Version 0.5.0 is on PyPI as `sabor-mcp` and in the
official MCP registry.

<p align="center">
  <a href="https://sabor.jmoreno-dev.tech"><img alt="The Sabor landing page" src="https://raw.githubusercontent.com/JlMoreno00/sabor/main/docs/landing-preview/escritorio.jpg" width="100%"></a>
</p>

More at **[sabor.jmoreno-dev.tech](https://sabor.jmoreno-dev.tech)**.

## What it does for you

- **Recipes.** Search your recipe book, or import a recipe from a web page or a video.
- **The week's menu.** Plan what you eat each day.
- **The shopping list.** Built from the menu and scaled to the servings you cook.
- **The cost.** Estimate what a recipe or the whole list will cost.
- **Bring!** Send the list to Bring! once you have checked it.
- **Pantry**, if you turn it on: fill it from a supermarket receipt, and what you
  already have stays off the list.

Recipes live in a local SQLite file by default. If you already use Mealie or
Supabase/Postgres, Sabor can work with them instead.

## Install it with your agent

Paste this into your agent (Claude Code, Cursor, Codex, ChatGPT, Gemini CLI, Cline,
OpenClaw…):

```text
Install and configure Sabor, an MCP server for home cooking (recipes, weekly
menu and shopping list), by following
https://github.com/JlMoreno00/sabor/blob/main/llms-install.md
Configure it with `sabor-mcp setup` in a terminal. Never ask me for secrets in
the chat and never repeat them: I type them myself with `sabor-mcp setup secret <name>`.
When you finish, check it with `sabor-mcp doctor --json`.
```

In Cursor you can [open this prompt in the chat](https://cursor.com/link/prompt?text=Install%20and%20configure%20Sabor%2C%20an%20MCP%20server%20for%20home%20cooking%20%28recipes%2C%20weekly%0Amenu%20and%20shopping%20list%29%2C%20by%20following%0Ahttps%3A%2F%2Fgithub.com%2FJlMoreno00%2Fsabor%2Fblob%2Fmain%2Fllms-install.md%0AConfigure%20it%20with%20%60sabor-mcp%20setup%60%20in%20a%20terminal.%20Never%20ask%20me%20for%20secrets%20in%0Athe%20chat%20and%20never%20repeat%20them%3A%20I%20type%20them%20myself%20with%20%60sabor-mcp%20setup%20secret%20%3Cname%3E%60.%0AWhen%20you%20finish%2C%20check%20it%20with%20%60sabor-mcp%20doctor%20--json%60.)
(it only fills the chat; nothing runs until you send it).

The agent asks a few questions, one at a time, and follows
[llms-install.md](https://github.com/JlMoreno00/sabor/blob/main/llms-install.md), the full guide written for agents. Secrets
stay in your terminal, never in the chat.

## Run it yourself

With Python 3.12+ and [uv](https://docs.astral.sh/uv/):

```sh
uvx --python ">=3.12" sabor-mcp
```

Without a config file it starts with local SQLite. There is also a Docker image,
`ghcr.io/jlmoreno00/sabor`. One-click buttons, Docker, Mealie and how to connect each
MCP client are in [docs/install.md](https://github.com/JlMoreno00/sabor/blob/main/docs/install.md).

## Documentation

- [Install](https://github.com/JlMoreno00/sabor/blob/main/docs/install.md): one click, terminal, Docker, Mealie and MCP clients.
- [llms-install.md](https://github.com/JlMoreno00/sabor/blob/main/llms-install.md): the install guide for agents.
- [Install paths, step by step](https://github.com/JlMoreno00/sabor/blob/main/docs/install-beta.md): local, Docker + Mealie, Postgres/Supabase.
- [Technical reference](https://github.com/JlMoreno00/sabor/blob/main/docs/reference.md): tools, toolsets, stores, pricing, approval and safety.
- [Operations](https://github.com/JlMoreno00/sabor/blob/main/docs/operations.md): configuration, setup, diagnostics and toolsets.
- [Architecture](https://github.com/JlMoreno00/sabor/blob/main/docs/architecture.md) · [Backup and restore](https://github.com/JlMoreno00/sabor/blob/main/docs/backup-restore.md) · [Supabase with an agent](https://github.com/JlMoreno00/sabor/blob/main/docs/supabase-agentes.md) (Spanish)
- Skills: [sabor-onboarding](https://github.com/JlMoreno00/sabor/blob/main/skills/sabor-onboarding/SKILL.md) and [sabor-import](https://github.com/JlMoreno00/sabor/blob/main/skills/sabor-import/SKILL.md).
- [Changelog](https://github.com/JlMoreno00/sabor/blob/main/CHANGELOG.md) · [Release notes](https://github.com/JlMoreno00/sabor/blob/main/docs/release-notes/v0.5.0.md) · [Versioning](https://github.com/JlMoreno00/sabor/blob/main/docs/versioning.md)
- [Contributing](https://github.com/JlMoreno00/sabor/blob/main/CONTRIBUTING.md) · [Security](https://github.com/JlMoreno00/sabor/blob/main/SECURITY.md) · [Brand guide](https://github.com/JlMoreno00/sabor/blob/main/docs/marca/manual-de-marca.md)

## License

[GNU AGPL-3.0-only](https://github.com/JlMoreno00/sabor/blob/main/LICENSE), copyright 2026 JL Moreno.

Releases up to and including 0.2.x were published under the MIT license and
remain available under those terms. From 0.3.0 Sabor is licensed under the
AGPL-3.0: you can self-host, modify and redistribute it freely, and if you offer
a modified Sabor as a network service you must publish your changes.
