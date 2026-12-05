# Install Sabor

**English** · [Español](https://github.com/JlMoreno00/sabor/blob/main/docs/install.es.md)

The quickest way is to let your agent do it: paste the prompt from the
[README](https://github.com/JlMoreno00/sabor/blob/main/README.md#install-it-with-your-agent). Agents follow
[llms-install.md](https://github.com/JlMoreno00/sabor/blob/main/llms-install.md). This page is for people who prefer to do it by hand.
For step-by-step paths (local, Docker + Mealie, Postgres/Supabase) see
[docs/install-beta.md](https://github.com/JlMoreno00/sabor/blob/main/docs/install-beta.md); for configuration and diagnostics,
[docs/operations.md](https://github.com/JlMoreno00/sabor/blob/main/docs/operations.md).

Configure locally with `sabor-mcp setup` (English/español), or use
`sabor-mcp setup --non-interactive --json`. See [Setup](https://github.com/JlMoreno00/sabor/blob/main/docs/operations.md#setup).

## Install

### 1. With your AI (recommended)

Paste this into your coding agent (Claude Code, Cursor, Codex, Gemini CLI, Cline, OpenClaw…):

```text
Install and configure Sabor by following
https://github.com/JlMoreno00/sabor/blob/main/llms-install.md
```

In Cursor, [open this prompt in the chat](https://cursor.com/link/prompt?text=Install%20and%20configure%20Sabor%20by%20following%20https%3A%2F%2Fgithub.com%2FJlMoreno00%2Fsabor%2Fblob%2Fmain%2Fllms-install.md)
(it only fills the chat; nothing runs until you send it). The agent asks a few
questions one at a time, configures Sabor with `sabor-mcp setup` in a terminal and
verifies configuration and store health with `sabor-mcp doctor --json`. This does
not check MCP transport or provider credentials; complete verification with
`sabor_capabilities` and the real round trip in [llms-install.md](https://github.com/JlMoreno00/sabor/blob/main/llms-install.md). Secrets are typed by you in a terminal
(`sabor-mcp setup secret <name>`), never in the chat. See [llms-install.md](https://github.com/JlMoreno00/sabor/blob/main/llms-install.md).

### 2. One click (local SQLite, no questions)

These links register the Python-pinned git install, which tracks `main`.
From a terminal, the commands below install the released version from PyPI.

- [Add to Cursor](https://cursor.com/en/install-mcp?name=sabor&config=eyJjb21tYW5kIjoidXZ4IiwiYXJncyI6WyItLXB5dGhvbiIsIj49My4xMiIsIi0tZnJvbSIsImdpdCtodHRwczovL2dpdGh1Yi5jb20vSmxNb3Jlbm8wMC9zYWJvciIsInNhYm9yLW1jcCJdfQ==)
- [Install in VS Code](https://insiders.vscode.dev/redirect?url=vscode%3Amcp%2Finstall%3F%257B%2522name%2522%253A%2522sabor%2522%252C%2522command%2522%253A%2522uvx%2522%252C%2522args%2522%253A%255B%2522--python%2522%252C%2522%253E%253D3.12%2522%252C%2522--from%2522%252C%2522git%252Bhttps%253A%252F%252Fgithub.com%252FJlMoreno00%252Fsabor%2522%252C%2522sabor-mcp%2522%255D%257D)
  ([Insiders](https://insiders.vscode.dev/redirect?url=vscode-insiders%3Amcp%2Finstall%3F%257B%2522name%2522%253A%2522sabor%2522%252C%2522command%2522%253A%2522uvx%2522%252C%2522args%2522%253A%255B%2522--python%2522%252C%2522%253E%253D3.12%2522%252C%2522--from%2522%252C%2522git%252Bhttps%253A%252F%252Fgithub.com%252FJlMoreno00%252Fsabor%2522%252C%2522sabor-mcp%2522%255D%257D))
- [Add to Kiro](https://kiro.dev/launch/mcp/add?name=sabor&config=%7B%22command%22%3A%22uvx%22%2C%22args%22%3A%5B%22--python%22%2C%22%3E%3D3.12%22%2C%22--from%22%2C%22git%2Bhttps%3A%2F%2Fgithub.com%2FJlMoreno00%2Fsabor%22%2C%22sabor-mcp%22%5D%7D)
- [Add to LM Studio](https://lmstudio.ai/install-mcp?name=sabor&config=eyJjb21tYW5kIjoidXZ4IiwiYXJncyI6WyItLXB5dGhvbiIsIj49My4xMiIsIi0tZnJvbSIsImdpdCtodHRwczovL2dpdGh1Yi5jb20vSmxNb3Jlbm8wMC9zYWJvciIsInNhYm9yLW1jcCJdfQ==)
- [Install in Goose](https://block.github.io/goose/extension?cmd=uvx&arg=--python&arg=%3E%3D3.12&arg=--from&arg=git%2Bhttps%3A%2F%2Fgithub.com%2FJlMoreno00%2Fsabor&arg=sabor-mcp&id=sabor&name=Sabor&description=Recipes%2C%20meal%20plans%20and%20shopping%20lists)

Or from a terminal:

```bash
claude mcp add --scope user sabor -- uvx --python ">=3.12" sabor-mcp
codex mcp add sabor -- uvx --python ">=3.12" sabor-mcp
gemini mcp add --scope user sabor uvx --python ">=3.12" sabor-mcp
code --add-mcp '{"name":"sabor","command":"uvx","args":["--python",">=3.12","sabor-mcp"]}'
```

Without a `config.toml`, Sabor starts with local SQLite in the OS data directory.
For the bare `sabor-mcp` commands throughout this guide, install it persistently first:

```sh
uv tool install --python ">=3.12" sabor-mcp
```

Then run `sabor-mcp setup` to add Mealie, prices or Bring!. `uvx` alone does not put it on PATH.

### 3. Docker or Mealie (advanced)

See [Quickstart: Docker — Sabor + Mealie](#quickstart-docker--sabor--mealie) and
[docs/install-beta.md](https://github.com/JlMoreno00/sabor/blob/main/docs/install-beta.md).

## Quickstart: Sabor solo

With Python 3.12+ and [uv](https://docs.astral.sh/uv/), the stdio install is:

```bash
uvx --python ">=3.12" sabor-mcp
```

To run unreleased `main`, use `uvx --python ">=3.12" --from git+https://github.com/JlMoreno00/sabor sabor-mcp`, or build a
local wheel with `uv build` and run
`uvx --from dist/sabor_mcp-0.5.0-py3-none-any.whl sabor-mcp`.
No Mealie configuration is needed. The console command defaults to stdio;
`sabor-mcp --transport http` instead serves Streamable HTTP on loopback
(`127.0.0.1:8080/mcp`) unless you set `SABOR_HOST` explicitly.

For standalone Docker (HTTP):

```bash
docker run -p 127.0.0.1:9170:8080 -v sabor-data:/data ghcr.io/jlmoreno00/sabor:0.5.0
```

To run unreleased `main`, build locally with `docker build -t sabor:local .` and use
`sabor:local` in that command. No Mealie variables are needed.
Connect to `http://127.0.0.1:9170/mcp` (host port 9170 maps to container port 8080).
The official image does not include the `[postgres]` extra; see the
[Postgres image variant](https://github.com/JlMoreno00/sabor/blob/main/docs/install-beta.md#c-postgres--supabase) recipe.

Data lives in `SABOR_DATA_DIR` when set, otherwise an existing `/data`
directory (Docker), otherwise the OS user data directory:
`$XDG_DATA_HOME/sabor` or `~/.local/share/sabor` on Linux,
`~/Library/Application Support/sabor` on macOS, `%LOCALAPPDATA%\\sabor` on Windows.
SQLite, memory, nutrition and catalog cache paths derive from it; explicit
per-file overrides still win. Persist the Docker volume and back up local data.

Video frames in the agent media bundle need system **ffmpeg / ffprobe** (included
in Docker); install ffmpeg separately for uvx. Without them `import_recipe` still
returns the video's metadata and subtitles, with a `no_frames` limitation.

## Quickstart: Docker — Sabor + Mealie

You need Docker with Compose v2. Nothing else: the `mealie` profile also starts
a Mealie for Sabor (pinned to the tested Mealie 3.22.0).

1. **Configure.** From the checkout run `cp .env.example .env` and set
   `MEALIE_BASE_URL=http://mealie:9000` in `.env`.
2. **Start and connect Mealie.** Run `docker compose --profile mealie up -d`,
   open Mealie at `http://localhost:9925`, sign in as the administrator and
   create an API token (profile > API Tokens > Generate). Paste it into
   `MEALIE_API_TOKEN` in `.env`.
3. **Apply and connect your agent.** Run
   `docker compose --profile mealie up -d --force-recreate sabor` and register
   `http://127.0.0.1:9170/mcp` in your MCP client
   ([Connect your MCP client](#connect-your-mcp-client)).

Add `COMPOSE_PROFILES=mealie` to `.env` to drop `--profile mealie` from later
commands. Already running Mealie? Leave the profile out and point
`MEALIE_BASE_URL` at it, for example `http://host.docker.internal:9925` for a
Mealie on the Docker host; then `docker compose up -d` starts only Sabor. Data
persists in the `sabor_data` and `mealie_data` volumes, and both services
publish only on loopback (`127.0.0.1:9170` and `127.0.0.1:9925`; change the
Sabor port with `SABOR_HOST_PORT` and Mealie's in
`docker-compose.override.yml`). Sabor is built locally until a release image
is published to `ghcr.io/jlmoreno00/sabor`.

Check the transport without running an application tool:

```bash
curl -fsS -X POST \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"healthcheck","version":"1.0.0"}},"id":1}' \
  http://127.0.0.1:9170/mcp
```

An initialize response checks the server and transport, not provider credentials.

### Without Docker

Use Python 3.12+. Local video processing also needs `ffmpeg` (including `ffprobe`). For videos
without subtitles, the optional `sabor-mcp[transcribe]` extra transcribes the audio
locally on the CPU (faster-whisper; no AI provider, see `docs/operations.md`).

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

Keep `.local-data` outside version control. These environment variables set the
same endpoint as Docker; without them the HTTP CLI binds to `127.0.0.1:8080`.
Nutrition remains disabled. Do not paste real tokens into shared shell history.

## Connect your MCP client

For stdio, let the MCP client launch the PyPI release with uvx:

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

Keep stdout reserved for the protocol; logs go to stderr.

For Docker or a running HTTP process, register a Streamable HTTP server named
`sabor`. A generic configuration is:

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

Configuration field names depend on your client. For Claude Code:

```bash
claude mcp add --transport http sabor http://127.0.0.1:9170/mcp
```

Loopback works only when the client runs on the Docker host. For a containerized
or remote client, configure private connectivity deliberately; do not expose
this endpoint publicly without an authenticated access layer.
