[English](https://github.com/JlMoreno00/sabor/blob/main/README.md) · **Español**

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/JlMoreno00/sabor/main/docs/marca/plantillas/banner-readme-oscuro.png">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/JlMoreno00/sabor/main/docs/marca/plantillas/banner-readme-claro.png">
    <img alt="Sabor logo" src="https://raw.githubusercontent.com/JlMoreno00/sabor/main/docs/marca/plantillas/banner-readme-claro.png" width="100%">
  </picture>
</p>

# Sabor

<!-- README provisional: el texto de presentación está pendiente. -->

Sabor es un servidor MCP para recetas, menús semanales y listas de la compra. Usa SQLite
local por defecto; Mealie y Postgres/Supabase son opcionales. La versión 0.5.0 está en PyPI
(`sabor-mcp`) y en el registro MCP.

Web: [sabor.jmoreno-dev.tech](https://sabor.jmoreno-dev.tech)

## Instálalo con tu agente

Pega esto en tu agente de programación (Claude Code, Cursor, Codex, Gemini CLI, Cline, OpenClaw…):

```text
Instala y configura Sabor (un servidor MCP para recetas, menús y listas de la
compra) siguiendo https://github.com/JlMoreno00/sabor/blob/main/llms-install.md
Configúralo solo con `uvx --python ">=3.12" sabor-mcp setup` en una terminal.
No me pidas secretos en el chat ni los repitas: los escribo yo con
`uvx --python ">=3.12" sabor-mcp setup secret <nombre>`.
Verifica con `uvx --python ">=3.12" sabor-mcp doctor --json`.
```

En Cursor, [abre este prompt en el chat](https://cursor.com/link/prompt?text=Instala%20y%20configura%20Sabor%20%28un%20servidor%20MCP%20para%20recetas%2C%20men%C3%BAs%20y%20listas%20de%20la%0Acompra%29%20siguiendo%20https%3A%2F%2Fgithub.com%2FJlMoreno00%2Fsabor%2Fblob%2Fmain%2Fllms-install.md%0AConfig%C3%BAralo%20solo%20con%20%60uvx%20--python%20%22%3E%3D3.12%22%20sabor-mcp%20setup%60%20en%20una%20terminal.%0ANo%20me%20pidas%20secretos%20en%20el%20chat%20ni%20los%20repitas%3A%20los%20escribo%20yo%20con%0A%60uvx%20--python%20%22%3E%3D3.12%22%20sabor-mcp%20setup%20secret%20%3Cnombre%3E%60.%0AVerifica%20con%20%60uvx%20--python%20%22%3E%3D3.12%22%20sabor-mcp%20doctor%20--json%60.)
(solo rellena el chat; no se ejecuta nada hasta que lo envías).

Para lanzarlo a mano (Python 3.12+ y uv):

```sh
uvx --python ">=3.12" sabor-mcp
```

Otras opciones (un clic, comandos de terminal, Docker, Mealie, clientes MCP): [docs/install.es.md](https://github.com/JlMoreno00/sabor/blob/main/docs/install.es.md).

## Documentación

- [Instalación](https://github.com/JlMoreno00/sabor/blob/main/docs/install.es.md) · [llms-install.md](https://github.com/JlMoreno00/sabor/blob/main/llms-install.md) (para agentes) · [Caminos de instalación](https://github.com/JlMoreno00/sabor/blob/main/docs/install-beta.md)
- [Referencia técnica](https://github.com/JlMoreno00/sabor/blob/main/docs/reference.es.md): tools, toolsets, almacenes, precios, aprobación y seguridad
- [Operación](https://github.com/JlMoreno00/sabor/blob/main/docs/operations.md) · [Arquitectura](https://github.com/JlMoreno00/sabor/blob/main/docs/architecture.md) · [Copias de seguridad](https://github.com/JlMoreno00/sabor/blob/main/docs/backup-restore.md) · [Supabase con un agente](https://github.com/JlMoreno00/sabor/blob/main/docs/supabase-agentes.md)
- Skills: [sabor-onboarding](https://github.com/JlMoreno00/sabor/blob/main/skills/sabor-onboarding/SKILL.md) · [sabor-import](https://github.com/JlMoreno00/sabor/blob/main/skills/sabor-import/SKILL.md)
- [Changelog](https://github.com/JlMoreno00/sabor/blob/main/CHANGELOG.md) · [Versionado](https://github.com/JlMoreno00/sabor/blob/main/docs/versioning.md) · [Cómo contribuir](https://github.com/JlMoreno00/sabor/blob/main/CONTRIBUTING.md) · [Seguridad](https://github.com/JlMoreno00/sabor/blob/main/SECURITY.md)

## Licencia

[GNU AGPL-3.0-only](https://github.com/JlMoreno00/sabor/blob/main/LICENSE), copyright 2026 JL Moreno.

Las versiones hasta la 0.2.x inclusive se publicaron bajo la licencia MIT y
siguen disponibles bajo esos términos. Desde la 0.3.0 Sabor se distribuye bajo la licencia
AGPL-3.0: puedes alojarlo, modificarlo y redistribuirlo libremente y, si ofreces
una versión modificada de Sabor como servicio de red, debes publicar tus cambios.
