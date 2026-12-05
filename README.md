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

<!-- Provisional README: the presentation copy is pending. -->

Sabor is an MCP server for recipes, weekly meal plans and shopping lists. It uses local
SQLite by default; Mealie and Postgres/Supabase are optional. Version 0.5.0 is on PyPI
(`sabor-mcp`) and in the MCP registry.

Website: [sabor.jmoreno-dev.tech](https://sabor.jmoreno-dev.tech)

## Install it with your agent

Paste this into your coding agent (Claude Code, Cursor, Codex, Gemini CLI, Cline, OpenClaw…):

```text
Install and configure Sabor (an MCP server for recipes, meal plans and shopping
lists) by following https://github.com/JlMoreno00/sabor/blob/main/llms-install.md
Configure it only with `uvx --python ">=3.12" sabor-mcp setup` in a terminal.
Never ask me for secrets in the chat and never repeat them: I type them myself with
`uvx --python ">=3.12" sabor-mcp setup secret <name>`.
Verify with `uvx --python ">=3.12" sabor-mcp doctor --json`.
```

In Cursor, [open this prompt in the chat](https://cursor.com/link/prompt?text=Install%20and%20configure%20Sabor%20%28an%20MCP%20server%20for%20recipes%2C%20meal%20plans%20and%20shopping%0Alists%29%20by%20following%20https%3A%2F%2Fgithub.com%2FJlMoreno00%2Fsabor%2Fblob%2Fmain%2Fllms-install.md%0AConfigure%20it%20only%20with%20%60uvx%20--python%20%22%3E%3D3.12%22%20sabor-mcp%20setup%60%20in%20a%20terminal.%0ANever%20ask%20me%20for%20secrets%20in%20the%20chat%20and%20never%20repeat%20them%3A%20I%20type%20them%20myself%20with%0A%60uvx%20--python%20%22%3E%3D3.12%22%20sabor-mcp%20setup%20secret%20%3Cname%3E%60.%0AVerify%20with%20%60uvx%20--python%20%22%3E%3D3.12%22%20sabor-mcp%20doctor%20--json%60.)
(it only fills the chat; nothing runs until you send it).

To run it yourself (Python 3.12+ and uv):

```sh
uvx --python ">=3.12" sabor-mcp
```

Other options (one click, terminal commands, Docker, Mealie, MCP clients): [docs/install.md](https://github.com/JlMoreno00/sabor/blob/main/docs/install.md).

## Documentation

- [Install](https://github.com/JlMoreno00/sabor/blob/main/docs/install.md) · [llms-install.md](https://github.com/JlMoreno00/sabor/blob/main/llms-install.md) (for agents) · [Install paths](https://github.com/JlMoreno00/sabor/blob/main/docs/install-beta.md)
- [Technical reference](https://github.com/JlMoreno00/sabor/blob/main/docs/reference.md): tools, toolsets, stores, pricing, approval and safety
- [Operations](https://github.com/JlMoreno00/sabor/blob/main/docs/operations.md) · [Architecture](https://github.com/JlMoreno00/sabor/blob/main/docs/architecture.md) · [Backup and restore](https://github.com/JlMoreno00/sabor/blob/main/docs/backup-restore.md) · [Supabase with an agent](https://github.com/JlMoreno00/sabor/blob/main/docs/supabase-agentes.md)
- Skills: [sabor-onboarding](https://github.com/JlMoreno00/sabor/blob/main/skills/sabor-onboarding/SKILL.md) · [sabor-import](https://github.com/JlMoreno00/sabor/blob/main/skills/sabor-import/SKILL.md)
- [Changelog](https://github.com/JlMoreno00/sabor/blob/main/CHANGELOG.md) · [Versioning](https://github.com/JlMoreno00/sabor/blob/main/docs/versioning.md) · [Contributing](https://github.com/JlMoreno00/sabor/blob/main/CONTRIBUTING.md) · [Security](https://github.com/JlMoreno00/sabor/blob/main/SECURITY.md)

## License

[GNU AGPL-3.0-only](https://github.com/JlMoreno00/sabor/blob/main/LICENSE), copyright 2026 JL Moreno.

Releases up to and including 0.2.x were published under the MIT license and
remain available under those terms. From 0.3.0 Sabor is licensed under the
AGPL-3.0: you can self-host, modify and redistribute it freely, and if you offer
a modified Sabor as a network service you must publish your changes.
