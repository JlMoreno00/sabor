[English](https://github.com/JlMoreno00/sabor/blob/main/README.md) · **Español**

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/JlMoreno00/sabor/main/docs/marca/plantillas/banner-readme-oscuro.png">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/JlMoreno00/sabor/main/docs/marca/plantillas/banner-readme-claro.png">
    <img alt="Sabor · Lo que se cuece en tu casa." src="https://raw.githubusercontent.com/JlMoreno00/sabor/main/docs/marca/plantillas/banner-readme-claro.png" width="100%">
  </picture>
</p>

# Sabor

**Pídele el menú de la semana a tu agente y llega al súper con la lista hecha.**

Sabor es para quien cocina en casa y ya usa un agente: ChatGPT, Claude o cualquier
otro cliente MCP. Es un servidor MCP con skills para tu agente. Tu agente piensa; Sabor le
da tus recetas, el menú de la semana y la lista de la compra para trabajar. Sabor no
lleva ningún modelo dentro.

Gratis y de código abierto (AGPL-3.0). La versión 0.5.0 está en PyPI como `sabor-mcp`
y en el registro oficial de MCP.

<p align="center">
  <a href="https://sabor.jmoreno-dev.tech"><img alt="La landing de Sabor" src="https://raw.githubusercontent.com/JlMoreno00/sabor/main/docs/landing-preview/escritorio.jpg" width="100%"></a>
</p>

Más en **[sabor.jmoreno-dev.tech](https://sabor.jmoreno-dev.tech)**.

## Qué hace por ti

- **Recetas.** Busca en tu recetario o importa una receta de una web o de un vídeo.
- **El menú de la semana.** Planifica qué se come cada día.
- **La lista de la compra.** Sale del menú, ajustada a las raciones que cocinas.
- **El coste.** Estima cuánto cuesta una receta o la lista entera.
- **Bring!** Manda la lista a Bring! cuando la has revisado.
- **Despensa**, si la activas: se llena con el ticket del súper, y lo que ya tienes
  no vuelve a la lista.

Las recetas se guardan por defecto en un archivo SQLite local. Si ya usas Mealie o
Supabase/Postgres, Sabor puede trabajar con ellos.

## Instálalo con tu agente

Pega esto en tu agente (Claude Code, Cursor, Codex, ChatGPT, Gemini CLI, Cline,
OpenClaw…):

```text
Instala y configura Sabor, un servidor MCP para la cocina de casa (recetas,
menú de la semana y lista de la compra), siguiendo
https://github.com/JlMoreno00/sabor/blob/main/llms-install.md
Configúralo con `sabor-mcp setup` en una terminal. No me pidas secretos en el chat
ni los repitas: los escribo yo con `sabor-mcp setup secret <nombre>`.
Al terminar, compruébalo con `sabor-mcp doctor --json`.
```

En Cursor puedes [abrir este prompt en el chat](https://cursor.com/link/prompt?text=Instala%20y%20configura%20Sabor%2C%20un%20servidor%20MCP%20para%20la%20cocina%20de%20casa%20%28recetas%2C%0Amen%C3%BA%20de%20la%20semana%20y%20lista%20de%20la%20compra%29%2C%20siguiendo%0Ahttps%3A%2F%2Fgithub.com%2FJlMoreno00%2Fsabor%2Fblob%2Fmain%2Fllms-install.md%0AConfig%C3%BAralo%20con%20%60sabor-mcp%20setup%60%20en%20una%20terminal.%20No%20me%20pidas%20secretos%20en%20el%20chat%0Ani%20los%20repitas%3A%20los%20escribo%20yo%20con%20%60sabor-mcp%20setup%20secret%20%3Cnombre%3E%60.%0AAl%20terminar%2C%20compru%C3%A9balo%20con%20%60sabor-mcp%20doctor%20--json%60.)
(solo rellena el chat; no se ejecuta nada hasta que lo envías).

El agente te hace unas pocas preguntas, de una en una, y sigue
[llms-install.md](https://github.com/JlMoreno00/sabor/blob/main/llms-install.md), la guía completa escrita para agentes. Los
secretos se quedan en tu terminal, nunca en el chat.

## Lánzalo a mano

Con Python 3.12+ y [uv](https://docs.astral.sh/uv/):

```sh
uvx --python ">=3.12" sabor-mcp
```

Sin archivo de configuración arranca con SQLite local. También hay imagen Docker,
`ghcr.io/jlmoreno00/sabor`. Los botones de un clic, Docker, Mealie y cómo conectar cada
cliente MCP están en [docs/install.es.md](https://github.com/JlMoreno00/sabor/blob/main/docs/install.es.md).

## Documentación

- [Instalación](https://github.com/JlMoreno00/sabor/blob/main/docs/install.es.md): un clic, terminal, Docker, Mealie y clientes MCP.
- [llms-install.md](https://github.com/JlMoreno00/sabor/blob/main/llms-install.md): la guía de instalación para agentes.
- [Caminos de instalación, paso a paso](https://github.com/JlMoreno00/sabor/blob/main/docs/install-beta.md) (en inglés): local, Docker + Mealie, Postgres/Supabase.
- [Referencia técnica](https://github.com/JlMoreno00/sabor/blob/main/docs/reference.es.md): tools, toolsets, almacenes, precios, aprobación y seguridad.
- [Operación](https://github.com/JlMoreno00/sabor/blob/main/docs/operations.md) (en inglés): configuración, setup, diagnósticos y toolsets.
- [Arquitectura](https://github.com/JlMoreno00/sabor/blob/main/docs/architecture.md) · [Copias de seguridad](https://github.com/JlMoreno00/sabor/blob/main/docs/backup-restore.md) · [Supabase con un agente](https://github.com/JlMoreno00/sabor/blob/main/docs/supabase-agentes.md)
- Skills: [sabor-onboarding](https://github.com/JlMoreno00/sabor/blob/main/skills/sabor-onboarding/SKILL.md) y [sabor-import](https://github.com/JlMoreno00/sabor/blob/main/skills/sabor-import/SKILL.md).
- [Changelog](https://github.com/JlMoreno00/sabor/blob/main/CHANGELOG.md) · [Notas de la versión](https://github.com/JlMoreno00/sabor/blob/main/docs/release-notes/v0.5.0.md) · [Versionado](https://github.com/JlMoreno00/sabor/blob/main/docs/versioning.md)
- [Cómo contribuir](https://github.com/JlMoreno00/sabor/blob/main/CONTRIBUTING.md) · [Seguridad](https://github.com/JlMoreno00/sabor/blob/main/SECURITY.md) · [Guía de marca](https://github.com/JlMoreno00/sabor/blob/main/docs/marca/manual-de-marca.md)

## Licencia

[GNU AGPL-3.0-only](https://github.com/JlMoreno00/sabor/blob/main/LICENSE), copyright 2026 JL Moreno.

Las versiones hasta la 0.2.x inclusive se publicaron bajo la licencia MIT y
siguen disponibles bajo esos términos. Desde la 0.3.0 Sabor se distribuye bajo la licencia
AGPL-3.0: puedes alojarlo, modificarlo y redistribuirlo libremente y, si ofreces
una versión modificada de Sabor como servicio de red, debes publicar tus cambios.
