> **Rama del TFM** · [Abrir la demostración, el código y la presentación](README.md). La guía siguiente corresponde al producto publicado en PyPI.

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
