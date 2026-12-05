# Instalar Sabor

[English](https://github.com/JlMoreno00/sabor/blob/main/docs/install.md) · **Español**

Lo más rápido es que lo instale tu agente: pega el prompt del
[README](https://github.com/JlMoreno00/sabor/blob/main/README.es.md#instálalo-con-tu-agente). Los agentes siguen
[llms-install.md](https://github.com/JlMoreno00/sabor/blob/main/llms-install.md). Esta página es para quien prefiere hacerlo a mano.
Para los caminos paso a paso (local, Docker + Mealie, Postgres/Supabase) consulta
[docs/install-beta.md](https://github.com/JlMoreno00/sabor/blob/main/docs/install-beta.md); para configuración y diagnósticos,
[docs/operations.md](https://github.com/JlMoreno00/sabor/blob/main/docs/operations.md).

Configura localmente con `sabor-mcp setup` (English/español), o usa
`sabor-mcp setup --non-interactive --json`. Consulta [Configuración](https://github.com/JlMoreno00/sabor/blob/main/docs/operations.md#setup).

## Instalación

### 1. Con tu IA (recomendado)

Pega esto en tu agente de programación (Claude Code, Cursor, Codex, Gemini CLI, Cline, OpenClaw…):

```text
Install and configure Sabor by following
https://github.com/JlMoreno00/sabor/blob/main/llms-install.md
```

En Cursor, [abre este prompt en el chat](https://cursor.com/link/prompt?text=Install%20and%20configure%20Sabor%20by%20following%20https%3A%2F%2Fgithub.com%2FJlMoreno00%2Fsabor%2Fblob%2Fmain%2Fllms-install.md)
(solo rellena el chat; no se ejecuta nada hasta que lo envíes). El agente hace unas pocas
preguntas de una en una, configura Sabor con `sabor-mcp setup` en una terminal y verifica la
configuración y el estado del almacén con `sabor-mcp doctor --json`. Esto no comprueba el
transporte MCP ni las credenciales de los proveedores; completa la verificación con
`sabor_capabilities` y la prueba completa de ida y vuelta de [llms-install.md](https://github.com/JlMoreno00/sabor/blob/main/llms-install.md).
Tú introduces los secretos en una terminal (`sabor-mcp setup secret <name>`), nunca en el chat.
Consulta [llms-install.md](https://github.com/JlMoreno00/sabor/blob/main/llms-install.md).

### 2. Con un clic (SQLite local, sin preguntas)

Estos enlaces registran la instalación desde git con la versión de Python fijada, que sigue `main`.
Desde la terminal, los comandos de abajo instalan la versión publicada en PyPI.

- [Añadir a Cursor](https://cursor.com/en/install-mcp?name=sabor&config=eyJjb21tYW5kIjoidXZ4IiwiYXJncyI6WyItLXB5dGhvbiIsIj49My4xMiIsIi0tZnJvbSIsImdpdCtodHRwczovL2dpdGh1Yi5jb20vSmxNb3Jlbm8wMC9zYWJvciIsInNhYm9yLW1jcCJdfQ==)
- [Instalar en VS Code](https://insiders.vscode.dev/redirect?url=vscode%3Amcp%2Finstall%3F%257B%2522name%2522%253A%2522sabor%2522%252C%2522command%2522%253A%2522uvx%2522%252C%2522args%2522%253A%255B%2522--python%2522%252C%2522%253E%253D3.12%2522%252C%2522--from%2522%252C%2522git%252Bhttps%253A%252F%252Fgithub.com%252FJlMoreno00%252Fsabor%2522%252C%2522sabor-mcp%2522%255D%257D)
  ([Insiders](https://insiders.vscode.dev/redirect?url=vscode-insiders%3Amcp%2Finstall%3F%257B%2522name%2522%253A%2522sabor%2522%252C%2522command%2522%253A%2522uvx%2522%252C%2522args%2522%253A%255B%2522--python%2522%252C%2522%253E%253D3.12%2522%252C%2522--from%2522%252C%2522git%252Bhttps%253A%252F%252Fgithub.com%252FJlMoreno00%252Fsabor%2522%252C%2522sabor-mcp%2522%255D%257D))
- [Añadir a Kiro](https://kiro.dev/launch/mcp/add?name=sabor&config=%7B%22command%22%3A%22uvx%22%2C%22args%22%3A%5B%22--python%22%2C%22%3E%3D3.12%22%2C%22--from%22%2C%22git%2Bhttps%3A%2F%2Fgithub.com%2FJlMoreno00%2Fsabor%22%2C%22sabor-mcp%22%5D%7D)
- [Añadir a LM Studio](https://lmstudio.ai/install-mcp?name=sabor&config=eyJjb21tYW5kIjoidXZ4IiwiYXJncyI6WyItLXB5dGhvbiIsIj49My4xMiIsIi0tZnJvbSIsImdpdCtodHRwczovL2dpdGh1Yi5jb20vSmxNb3Jlbm8wMC9zYWJvciIsInNhYm9yLW1jcCJdfQ==)
- [Instalar en Goose](https://block.github.io/goose/extension?cmd=uvx&arg=--python&arg=%3E%3D3.12&arg=--from&arg=git%2Bhttps%3A%2F%2Fgithub.com%2FJlMoreno00%2Fsabor&arg=sabor-mcp&id=sabor&name=Sabor&description=Recipes%2C%20meal%20plans%20and%20shopping%20lists)

O desde una terminal:

```bash
claude mcp add --scope user sabor -- uvx --python ">=3.12" sabor-mcp
codex mcp add sabor -- uvx --python ">=3.12" sabor-mcp
gemini mcp add --scope user sabor uvx --python ">=3.12" sabor-mcp
code --add-mcp '{"name":"sabor","command":"uvx","args":["--python",">=3.12","sabor-mcp"]}'
```

Sin un `config.toml`, Sabor arranca con SQLite local en el directorio de datos del sistema
operativo. Para usar los comandos `sabor-mcp` de esta guía, instálalo primero de forma persistente:

```sh
uv tool install --python ">=3.12" sabor-mcp
```

Después ejecuta `sabor-mcp setup` para añadir Mealie, precios o Bring!. `uvx` por sí solo no lo añade al PATH.

### 3. Docker o Mealie (avanzado)

Consulta [Inicio rápido: Docker — Sabor + Mealie](#inicio-rápido-docker--sabor--mealie) y
[docs/install-beta.md](https://github.com/JlMoreno00/sabor/blob/main/docs/install-beta.md).

## Inicio rápido: Sabor solo

Con Python 3.12+ y [uv](https://docs.astral.sh/uv/), la instalación stdio es:

```bash
uvx --python ">=3.12" sabor-mcp
```

Para ejecutar `main` sin publicar, usa `uvx --python ">=3.12" --from git+https://github.com/JlMoreno00/sabor sabor-mcp`, o
construye un wheel local con `uv build` y ejecuta
`uvx --from dist/sabor_mcp-0.5.0-py3-none-any.whl sabor-mcp`.
No se necesita configuración de Mealie. El comando de consola usa stdio por defecto;
`sabor-mcp --transport http` sirve Streamable HTTP en loopback (`127.0.0.1:8080/mcp`)
salvo que configures `SABOR_HOST` explícitamente.

Para Docker independiente (HTTP):

```bash
docker run -p 127.0.0.1:9170:8080 -v sabor-data:/data ghcr.io/jlmoreno00/sabor:0.5.0
```

Para ejecutar `main` sin publicar, construye la imagen localmente con `docker build -t sabor:local .` y usa
`sabor:local` en ese comando. No se necesitan variables de Mealie.
Conecta a `http://127.0.0.1:9170/mcp` (el puerto 9170 del host corresponde al puerto 8080
del contenedor). La imagen oficial no incluye el extra `[postgres]`; consulta la receta de la
[variante de imagen Postgres](https://github.com/JlMoreno00/sabor/blob/main/docs/install-beta.md#c-postgres--supabase).

Los datos se guardan en `SABOR_DATA_DIR` si está configurado; si no, en un directorio `/data`
existente (Docker) y, en caso contrario, en el directorio de datos del usuario del sistema operativo:
`$XDG_DATA_HOME/sabor` o `~/.local/share/sabor` en Linux,
`~/Library/Application Support/sabor` en macOS, `%LOCALAPPDATA%\\sabor` en Windows.
Las rutas de SQLite, memoria, nutrición y caché de catálogo se derivan de él; las opciones
explícitas por archivo siguen teniendo prioridad. Persiste el volumen de Docker y haz copias de
seguridad de los datos locales.

Los fotogramas de vídeo en el paquete multimedia del agente necesitan **ffmpeg / ffprobe** del
sistema (incluidos en Docker); instala ffmpeg por separado para uvx. Sin ellos, `import_recipe`
sigue devolviendo los metadatos y subtítulos del vídeo, con la limitación `no_frames`.

## Inicio rápido: Docker — Sabor + Mealie

Necesitas Docker con Compose v2. Nada más: el perfil `mealie` también inicia
una instancia de Mealie para Sabor (fijada a la versión probada 3.22.0).

1. **Configura.** Desde el repositorio ejecuta `cp .env.example .env` y establece
   `MEALIE_BASE_URL=http://mealie:9000` en `.env`.
2. **Inicia y conecta Mealie.** Ejecuta `docker compose --profile mealie up -d`,
   abre Mealie en `http://localhost:9925`, inicia sesión como administrador y
   crea un token de API (perfil > API Tokens > Generate). Pégalo en
   `MEALIE_API_TOKEN` dentro de `.env`.
3. **Aplica los cambios y conecta tu agente.** Ejecuta
   `docker compose --profile mealie up -d --force-recreate sabor` y registra
   `http://127.0.0.1:9170/mcp` en tu cliente MCP
   ([Conecta tu cliente MCP](#conecta-tu-cliente-mcp)).

Añade `COMPOSE_PROFILES=mealie` a `.env` para omitir `--profile mealie` en
comandos posteriores. ¿Ya tienes Mealie en ejecución? Omite el perfil y apunta
`MEALIE_BASE_URL` a esa instancia, por ejemplo `http://host.docker.internal:9925`
para Mealie en el host Docker; entonces `docker compose up -d` inicia solo Sabor.
Los datos persisten en los volúmenes `sabor_data` y `mealie_data`, y ambos
servicios publican solo en loopback (`127.0.0.1:9170` y `127.0.0.1:9925`;
cambia el puerto de Sabor con `SABOR_HOST_PORT` y el de Mealie en
`docker-compose.override.yml`). Sabor se compila localmente hasta que se
publique una imagen de lanzamiento en `ghcr.io/jlmoreno00/sabor`.

Comprueba el transporte sin ejecutar una tool de aplicación:

```bash
curl -fsS -X POST \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"healthcheck","version":"1.0.0"}},"id":1}' \
  http://127.0.0.1:9170/mcp
```

Una respuesta de initialize comprueba el servidor y el transporte, no las credenciales del proveedor.

### Sin Docker

Usa Python 3.12 o superior. El procesamiento local de vídeo también necesita `ffmpeg` (incluido `ffprobe`). Para vídeos
sin subtítulos, el extra opcional `sabor-mcp[transcribe]` transcribe el audio
localmente en la CPU (faster-whisper; sin proveedor de IA, consulta `docs/operations.md`).

```bash
python3 -m venv .venv
. .venv/bin/activate
# Optional extras: pip install -e '.[postgres]' or pip install -e '.[transcribe]'
pip install -e .
export SABOR_HOST=127.0.0.1
export SABOR_PORT=9170
export SABOR_DATA_DIR="$PWD/.local-data"
sabor-mcp --transport http # or: python -m sabor --transport http
```

Mantén `.local-data` fuera del control de versiones. Estas variables de entorno configuran
el mismo endpoint que Docker; sin ellas, la CLI HTTP escucha en `127.0.0.1:8080`.
La nutrición permanece desactivada. No pegues tokens reales en historiales de shell compartidos.

## Conecta tu cliente MCP

Para stdio, deja que el cliente MCP ejecute la versión de PyPI con uvx:

```json
{
  "mcpServers": {
    "sabor": {
      "command": "uvx",
      "args": ["--python", ">=3.12", "sabor-mcp", "--transport", "stdio"]
    }
  }
}
```

Reserva stdout para el protocolo; los logs van a stderr.

Para Docker o un proceso HTTP en ejecución, registra un servidor Streamable HTTP llamado
`sabor`. Una configuración genérica es:

```json
{
  "mcpServers": {
    "sabor": {
      "type": "http",
      "url": "http://127.0.0.1:9170/mcp"
    }
  }
}
```

Los nombres de los campos de configuración dependen de tu cliente. Para Claude Code:

```bash
claude mcp add --transport http sabor http://127.0.0.1:9170/mcp
```

Loopback solo funciona cuando el cliente se ejecuta en el host Docker. Para un cliente
en un contenedor o remoto, configura deliberadamente la conectividad privada; no expongas
este endpoint públicamente sin una capa de acceso autenticado.
