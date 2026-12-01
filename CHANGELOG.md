# Changelog

## [Unreleased]

## [0.5.0] - 2026-11-30

### Added
- **`sync_pantry_on_hand`** (#144 point 9, José's decision; `pantry` toolset, Mealie store
  only): marks the structured pantry's foods "on hand" for the Mealie household
  (`householdsWithIngredientFood`), with the usual preview and `preview_digest` confirmation.
  Items match a Mealie food by `food_id` or one exact name, plural or alias; the rest are
  reported as `unmatched`. Only foods Sabor marked (`extras.sabor_on_hand`) are unmarked when
  they leave the pantry. Each write sends the food's own fields back, since Mealie's PUT
  replaces the food. With SQLite or Postgres the tool is not registered and nothing changes.
- **`sabor-mcp pantry import-memory`** (#144 point 7): moves the «Despensa Conversacional»
  bullets of `MEMORY.md` into the structured pantry. Preview by default, `--apply` to write.
  Bullets with an amount are added with `source: migration`; bullets without one are listed
  as `uncertain`, never guessed; already migrated foods are skipped. `MEMORY.md` is kept.
- **Structured pantry on Postgres/Supabase** (#144 phase 3, point 8): migration 4 adds
  `pantry_items` and `pantry_consumed_entries` to the store's schema, with row level
  security on and no access for Supabase's `anon`/`authenticated` roles, like every table.
  The `pantry` toolset (`get_pantry`, `edit_pantry`, `add_pantry_from_receipt`,
  `consume_from_pantry`) is now ready with the Postgres store too, and `sabor_capabilities`
  lists it as enabled there instead of `missing_configuration`. Each operation runs in one
  transaction on the store's connection; writes take a transaction advisory lock and check
  the preview digest inside it, as on SQLite. Upserts use the standard
  `INSERT … ON CONFLICT (id) DO UPDATE` on both backends.
- **Shopping lists check what the pantry covers** (#144, José's decision): `add_to_shopping_list`
  gains `subtract_pantry: bool = True`. After writing, the unchecked lines this call added
  or increased are compared with the structured pantry: an item covered in full is marked
  as bought (it stays on the list, crossed out); one covered in part stays unchecked and
  `pantry_coverage` reports the amount still `missing`. Nothing is guessed (statuses
  `not_in_pantry`, `not_measured`, `pantry_amount_unknown`, `incompatible_unit`), the pantry
  is not changed, items already on the list are left alone, and without a pantry file
  nothing is read or created. It uses only the store's item calls, so SQLite and Mealie
  behave the same; `subtract_pantry=False` keeps the previous behaviour.
- **`consume_from_pantry`** (#144 phase 2, `pantry` toolset): subtracts what cooked recipes
  used, for `recipe_slugs` or a meal plan range (`mealplan_start`/`mealplan_end`, up to 32
  days), scaled by `servings_multiplier`. Each ingredient is matched to the pantry item of
  the same food (singular or plural) and base unit; the preview reports per ingredient
  whether it is subtracted or why not (`not_in_pantry`, `not_measured`, `incompatible_unit`,
  `pantry_amount_unknown`), and nothing goes below zero. Confirming needs the preview's
  `preview_digest`. Meal plan entries are recorded in the same transaction, so a week is
  never subtracted twice: entries already used are listed as `already_consumed`. With every
  toolset there are now 57 tools.
- **Structured pantry storage, first step** (#144): a `pantry_items` table (name, food key,
  optional Mealie food ID, quantity and base unit, optional expiry date, source, note,
  `updated_at`). With the SQLite store it lives in the same database, added by schema
  migration 5; with Mealie, whose API keeps no pantry quantities, in `<data dir>/pantry.db`;
  with Postgres, in the store's schema (see the Postgres entry above). Changes (`add`, `set`, `subtract`, `remove`) are validated as a
  whole, can be previewed without writing and apply in one transaction. Items of the same
  food merge only when their units share a dimension (`1 l` + `500 ml`); «1 paquete» is never
  turned into grams by guesswork, and subtracting never goes below zero (the shortfall is
  reported).
- **Receipt-line normalizer for the pantry** (#144): a supermarket receipt line drops its
  prices, keeps pack sizes, multipacks («6X125G»), weights («0,756 kg x 2,49 €/kg») and counts,
  expands common Spanish receipt abbreviations («ACEIT OLIV» → «aceite oliva») and ignores
  non-food lines (totals, VAT, discounts, bags, payment). Unknown abbreviations are kept as
  written, and a line without a size keeps its quantity unknown. The client agent reads the
  receipt (photo or text); Sabor calls no AI provider.
- **`pantry` toolset** (#144, opt-in; a new `sabor-mcp setup` enables it):
  `get_pantry(food=None, expiring_within_days=None)`, `edit_pantry(changes, confirm=False,
  preview_digest=None)` and `add_pantry_from_receipt(lines, confirm=False,
  preview_digest=None)`. Writes preview first and return a `preview_digest`; the confirmed
  call must pass it, and a pantry that changed in between is rejected as `conflict`. The
  receipt preview lists normalized items, uncertain quantities and ignored non-food lines.
  Registered with the SQLite, Mealie and Postgres stores. The default tool surface is
  unchanged (24 tools); with every toolset there are 57 (`sync_pantry_on_hand` needs Mealie).
- **`sabor-pantry` skill** (#144): a portable Agent Skill that tells the agent to offer the
  pantry flows proactively (fill it from a receipt it reads, record what was bought or used,
  answer what is at home, mention items expiring soon when planning), always previewing
  before confirming with the `preview_digest`. Linked from `llms-install.md`.

### Changed
- **`estimate_cost(exclude_pantry=True)` reads the Postgres pantry too** (#144 point 5): with
  the Postgres store, estimates now count the structured pantry as on SQLite and Mealie. That
  read is read-only: it never creates the schema nor runs migrations, a schema without pantry
  tables is an empty pantry, and a lost connection is reopened once. The profile pantry, read
  first, still goes through the store (the first operation on a new schema initializes it,
  pantry tables included), so an unreachable database usually fails the estimate with
  `invalid_response` from that read; if it stops answering just after, the structured read
  fails with `upstream_error`.
- **`estimate_cost(exclude_pantry=True)` reads the structured pantry** (#144, prices only):
  besides the profile pantry names, structured items count. When every matching item is in
  the line's base unit, the line is excluded only if their stock covers the required amount;
  too little stock keeps it priced, so the cost is never understated. If any matching item
  has no amount or another unit, it matches by name as before. Estimates only read the
  pantry (read-only connection): no file, table or row is created. `add_to_shopping_list`
  hints are unchanged.

### Fixed
- **Absorbed frying oil survives a Mealie save** (#150): Mealie keeps only the fields of its
  ingredient model, so the `absorbedGrams`, `retainedFraction` and `retainedGrams` set by
  `nutrition_correct_recipe` were dropped on save. The correction then failed its verification
  and `nutrition_recipe_readiness` kept reporting `frying_consumption_missing`. They are now
  also kept in the recipe's `extras` (`sabor_ingredient_evidence`, by ingredient
  `referenceId`) and merged back when the recipe is read. An explicit 40 g for a four-serving
  recipe counts once (10 g per serving); oil with unknown absorption still blocks publication.
  `retainedGrams` is now part of the nutrition cache identity, so changing it recalculates.

## [0.4.0] - 2026-11-14

**Breaking release: Sabor no longer contains any AI provider** (#102). The client
agent reads text, images and video and writes the recipe itself; Sabor fetches recipe
pages, prepares video media and stores recipes. Upgrading from 0.3:

- `import_recipe` imports recipe web pages (`kind='url'`) as before. For text and
  images it returns `unsupported_operation` with guidance to save the recipe with
  `create_recipe`; for a video URL or local video file it returns a media bundle
  (metadata, transcript, frames) instead of recipe candidates. It writes no recipe;
  on stdio it leaves the audio and frame files in `.sabor-media/`, removed after 24 h.
- The AI settings (`SABOR_LLM_*`, `GEMINI_API_KEY`, `VIDEO_RECIPE_GEMINI_MODEL`,
  `SABOR_VIDEO_PROVIDER`, the `[llm]` section and the AI secrets) are ignored. An old
  configuration keeps starting; `sabor-mcp doctor` names them so they can be removed.
- Mealie's image import is gone. With the Mealie store, a saved recipe still runs
  Mealie's own ingredient parser (`SABOR_INGREDIENT_PARSER`, default `nlp`); only
  `openai` uses the AI provider configured in Mealie.
- New optional pieces: local video files on stdio (`SABOR_MEDIA_ROOTS`), on-device
  transcription (`sabor-mcp[transcribe]`) and the `sabor-import` Agent Skill.

### Removed
- **Breaking (0.4.0, #102):** Sabor no longer contains any AI provider client. The
  client agent does the extraction. Removed: the OpenAI-compatible LLM import
  (text and image), Gemini and OpenAI-compatible video extraction
  (`sabor/importing/gemini_client.py`), and Mealie's image import, which needed
  Mealie's own OpenAI configuration. `import_recipe` now imports recipe web pages
  only (`kind='url'`, unchanged). For `text`, `image` and a `video` that is not a URL
  it returns `unsupported_operation`: the agent reads the source itself and saves the
  recipe with `create_recipe`. A video URL returns a media bundle (below). LLM or Gemini settings no longer enable the `import` toolset,
  which needs a recipe store, and `sabor_capabilities` no longer lists AI import
  adapters.
- **Breaking (0.4.0, #102):** a video URL in `import_recipe` returns a media bundle
  for the agent instead of candidates: `metadata` (title, uploader, duration, upload
  date, source URL, platform, description), `transcript` from the platform subtitles
  (original language first), 8 frames of 640 px at most as MCP `ImageContent`,
  `limitations` and `next_step`. It writes no recipe, so `dry_run` has no effect.
  Without ffmpeg and ffprobe, metadata and subtitles still come, with a `no_frames`
  limitation.
- **Breaking (0.4.0, #102):** the AI settings are removed: `SABOR_LLM_BASE_URL`,
  `SABOR_LLM_MODEL`, `SABOR_LLM_API_KEY`, `GEMINI_API_KEY`, `VIDEO_RECIPE_GEMINI_MODEL`,
  `SABOR_VIDEO_PROVIDER`, the `[llm]` section, `[import] video_provider` and
  `gemini_model`, the `llm_api_key` / `gemini_api_key` secrets, the `sabor-mcp setup`
  options `--llm`, `--llm-base-url`, `--llm-model` and `--gemini-model` (and the
  interactive «LLM» step), and their entries in `server.json` and
  `mcp-manifest.json`. **Migration:** nothing to do. A configuration that still sets
  them keeps starting (they are no longer validated, so a malformed old URL no longer
  stops startup); they are ignored, and `sabor-mcp doctor` gives one warning:
  «removed in 0.4.0, the agent does extraction» with their names. Remove them when
  convenient; `sabor-mcp setup secret` no longer accepts the two AI secret names.

### Added
- **`sabor-mcp --version`** prints `sabor-mcp 0.4.0`.
- **`sabor-mcp --help` lists `preferences`** next to `doctor`, `config`, `setup` and
  `catalog`; `sabor-mcp preferences import-file [--apply]` works as before.

### Fixed
- **Install commands pin Python 3.12+**: `uvx sabor-mcp` and `uvx --from 'sabor-mcp[…]'`
  failed when uv's default interpreter was older than 3.12 (a uv-managed 3.10 or the macOS
  system 3.9): uv resolves a named tool with that interpreter and does not pick one that
  satisfies `requires-python` (checked with uv 0.9.26 and 0.13.7). The README, the one-click
  install links, `llms-install.md`, the docs and the MCP registry entry (`runtimeArguments`)
  now use `uvx --python ">=3.12" sabor-mcp`.
- With Mealie, `get_mealplan_week` on a week without entries, `get_shopping_lists` with no
  lists and `get_or_create_shopping_list` on a new Mealie returned `invalid_response`:
  Mealie 3.22 reports `total_pages: 0` for an empty result. That is now an empty result.
  Found by the 0.4.0 pre-release pass against a real Mealie.
- Recipe page times read by recipe-scrapers (whole minutes) are kept as ISO 8601
  durations (`PT35M`), so Mealie shows `35 min` instead of a bare `35`.
- Vertical videos (TikTok's 576x1024 or 720x1280) found no downloadable format: the
  720p limit applied to the height. It now applies to the short side, height for
  landscape and square video and width for vertical video, so a vertical video gets
  its 720-wide version. Formats without both sizes keep the height limit.
- Documentation and the `sabor-import` skill no longer present Instagram links as a
  working source: Sabor sends no login cookies, and Instagram without a session usually
  gives no duration, so the import is refused. The way for Instagram is to save the
  video and pass its absolute path (stdio).
- A test now checks that no tool description mentions an LLM, an AI provider or AI
  costs (0.3.0's `import_recipe` said "may ... incur LLM costs"; 0.4.0 already removed it).

## [0.4.0] - 2026-11-03
- **Docs:** install guides pin Python for git installs and cover Postgres; added `README.es.md`, `SECURITY.md`, and bug and feature issue templates.
- Optional local transcription (#102): the `sabor-mcp[transcribe]` extra
  (`faster-whisper==1.2.1`, MIT) transcribes a video's audio on the CPU when it has
  no platform subtitles (`transcript.source: 'local_asr'`). No AI provider is called;
  the Whisper weights are downloaded once from Hugging Face. `SABOR_TRANSCRIBE_MODEL`
  (`tiny`, `base` default, `small`; `[import] transcribe_model`). Docker images get it
  only with `--build-arg SABOR_TRANSCRIBE=1`.
- Portable Agent Skill `skills/sabor-import` (#102): the agent's workflow for each
  source (web page, text, photo, video URL or local file), how to read the video
  bundle (metadata, transcript, frames) and what to do with each limitation. The agent
  writes the recipe itself and saves it with `create_recipe`; with the Mealie store it
  tells the user, before approval, that Mealie's ingredient parser may send the
  ingredient lines to the AI provider configured in Mealie.
- TikTok in `import_recipe` (#102): TikTok video URLs are tried with yt-dlp's TikTok
  extractor instead of being rejected up front (full video URLs only; `vm.` and
  `vt.tiktok.com` short links ask for the full URL). When a platform blocks the download,
  the `upstream_error` keeps the real reason and suggests the local-file route or
  `create_recipe`. `sabor_capabilities` now announces the built-in importer: `sabor`
  with `url` (when the store has no native import) and `video` (`bundle`).
- Local video files in `import_recipe` (#102): an absolute path to a `.mp4`, `.mov`,
  `.webm`, `.mkv` or `.m4v` file (≤100 MB, ≤10 min) returns the same media bundle,
  for TikTok, Instagram or any video saved on the computer. Only with the stdio
  command, and only under `SABOR_MEDIA_ROOTS` (new; comma-separated absolute
  directories, `[import] media_roots`; default the user's home). No `..`, no symlink
  leaving the roots; Sabor reads a private copy. Explicit `text` or `image` with a
  local path now gets the `create_recipe` guidance instead of `invalid_argument`.
- On stdio, video bundles also give their files (#102): `audio_path` (the soundtrack
  as `audio.m4a`) and a `path` for each frame, in a 0700 folder
  `.sabor-media/<id>/` inside the first `SABOR_MEDIA_ROOTS` directory. Sabor removes
  only the folders it created there (marked with `.sabor-bundle`) after 24 hours,
  never following links. Over HTTP nothing is
  written and `audio_path` is `null`.
- URL imports into SQLite or Postgres download the recipe image and keep it with
  its original URL (new `recipe_images` table; SQLite migration 4, Postgres
  migration 3). Public addresses only at every redirect, 5 MB, real JPEG/PNG/WebP/GIF
  by file signature, 30 s total deadline (DNS lookups and trickled response headers
  included). A failed download still imports the recipe,
  keeps the URL and adds an `image_warning`; `import_recipe` reports `images`. Mealie recipes are created through its CRUD API, with images uploaded via
  `PUT /api/recipes/{slug}/image`; Sabor uses neither Mealie's scrapers nor its image import (#49).
- Setup CLI: terminal onboarding, JSON automation, language configuration and secret
  references; system keyring preferred with an owner-only local fallback; no MCP
  configuration tools (#64).
- Structured preferences use Postgres when selected (private migration v2), with
  shared file/Postgres behavior and `preferences import-file [--apply]` for an
  optional, non-destructive local JSON merge; SQLite/Mealie stay unchanged (#70).
- `sabor-mcp setup supabase [--create-role]`: the Postgres/Supabase connection string
  is typed only in a terminal (hidden input). With `--create-role` the `postgres`
  string is used once, in memory, to create or rotate the `sabor_app` role that
  owns only the `sabor` schema; only that role's string is stored (keychain or
  0600 file). Supabase transaction pooler strings are rejected and `sslmode=require`
  is added. `doctor` warns about Free-plan pauses, missing backups and IPv6-only
  direct hosts. New agent guide `docs/supabase-agentes.md` (#69).
- Optional generic Postgres recipe store (`sabor-mcp[postgres]`) with secret
  `SABOR_DATABASE_URL`, private schema migrations, RLS on every table and
  extension-free phrase search. Setup, doctor and discovery support `postgres`;
  the shared capability contract runs against Postgres 16 in CI (#68).
- `sabor-mcp setup` enables the `preferences` toolset when config.toml does not
  choose toolsets yet, so onboarding can save the cooking profile; existing
  toolsets and the runtime default without config.toml are unchanged (#67).
- Portable Agent Skill `skills/sabor-onboarding/SKILL.md`: the cooking-profile
  interview for any client that supports Agent Skills. It separates the profile
  (preference tools, when the opt-in `preferences` toolset is registered) from
  configuration (`sabor-mcp setup` in a terminal only). A test checks the skill
  frontmatter and that skills and `llms-install.md` name only real tools (#67).
- `llms-install.md` (English and Spanish): agent-driven install that asks one
  question at a time, configures only through `sabor-mcp setup`, keeps secrets out
  of the chat (`setup secret` in a terminal), merges the client entry and verifies
  with `doctor --json` and `sabor_capabilities`. README gains an *Install* section:
  with your AI, one-click links (Cursor, VS Code, Kiro, LM Studio, Goose) and the
  `claude`/`codex`/`gemini`/`code` commands; Docker becomes the advanced path (#66).
- Terminal `doctor [--json]` health checks and `config show [--json]` with
  per-key origins, masked secrets and actionable exit codes; no MCP tools (#65).
- Optional non-secret `config.toml` with OS paths, `SABOR_CONFIG` override,
  environment > file > defaults precedence and `data.config_source` discovery.
  Invalid files fail startup with redacted errors; secrets remain env-only (#63).
- Opt-in Open Prices pricing provider (`SABOR_OPEN_PRICES_ENABLED=true` plus
  `pricing` toolset): barcode search and country-scoped crowd observations,
  observation/store provenance, stale/discount/single-observation uncertainty,
  canonical package units and instance-owned ten-minute cache. Spanish coverage
  is sparse/old. Attribution: Open Prices (Open Food Facts), ODbL (#2).
- The shared store contract runs against the real Mealie adapter using a stateful
  offline Mealie contract double, alongside Fake and SQLite (#5).
- Pantry-aware `estimate_cost` sources accept `exclude_pantry: true`, excluding
  matched lines with `in_pantry` reasons and additive pantry counts. List building
  reports advisory `pantry_matches` from source lines without skipping additions;
  both read instance preferences independently of the preferences toolset (#13).
- Spanish catalog CLI: `sabor-mcp catalog status|apply` and
  `python -m sabor catalog status|apply`, with instance-bound Mealie settings,
  read-only status, create-only apply and JSON output. Existing catalog MCP
  tools remain unchanged, deprecated in documentation pending a future major (#14).
- Opt-in `preferences`: `get_preferences` and preview/confirmed `update_preferences`,
  validated household JSON storage and `sabor-mcp preferences import-memory`
  dry-run/apply migration. Legacy memory behavior is unchanged.
  MINOR contract baseline extension: 50 → 52 application tools (#13).
- Recipe search supports created/updated dates, rating, last made and daily
  seeded random ordering; SQLite persists search timestamps with migration v3
  and reports rating ordering as unsupported (#16).
- `sabor_capabilities` adds `data.mealie_only`: Mealie-only toolsets unavailable
  in this instance with a `reason` (`requires_mealie_store` for
  `legacy_nutrition`, `requires_mealie` for `legacy_catalog`) and `detail`.
  Additive; `disabled_toolsets` is unchanged. Beta installation guide
  (`docs/install-beta.md`) and draft release/migration notes
  (`docs/release-notes-beta.md`); README lists cookbooks and the Mealie web UI
  as Mealie-only (#40).
- Standalone uvx/stdio and Docker/HTTP installation without Mealie, user data
  directory and ffmpeg guidance, dual registry packages, gated PyPI publishing,
  and installed-wheel/container MCP smoke tests in CI (#39).
- SQLite URL import via offline recipe-scrapers and JSON-LD fallback, with shared
  SSRF-safe bounded HTML/image fetching; native Mealie import behavior is
  unchanged (#38).
- Built-in SQLite recipe store, selected by default without a Mealie URL, with
  configurable `SABOR_STORE` / `SABOR_STORE_DB`, FTS search, meal plans and
  shopping lists usable through Bring! previews without Mealie (#37).
- CI `Lint (ruff)` job with a repository `ruff.toml` (pyflakes `F` and syntax
  errors `E9`, ruff pinned to 0.17.1); existing findings fixed without behavior
  changes (#32).
- One-command install: `docker compose --profile mealie up -d` also starts a
  pinned Mealie 3.22.0; without the profile `docker compose up -d` keeps the
  Sabor-only behavior. Three-step README quickstart, `scripts/check-compose.py`
  in CI, and a GHCR publish workflow that runs only manually or on `v*` tags (#33).
- `server.json` for the official MCP registry (`io.github.JlMoreno00/sabor`,
  OCI package `ghcr.io/jlmoreno00/sabor`), validated offline against the
  registry schema and kept in sync with `mcp-manifest.json`; the image carries
  the registry ownership label. Not submitted to the registry yet (#35).

### Changed
- **Mealie's ingredient parser defaults to `nlp`** (José's decision): when neither
  `SABOR_INGREDIENT_PARSER` nor `[import] ingredient_parser` in `config.toml` chooses a
  parser, Sabor now asks Mealie for its local `nlp` parser instead of `openai`, so
  normalizing a saved recipe sends no ingredient text to an AI provider.
  **Migration:** with the Mealie store, set `SABOR_INGREDIENT_PARSER=openai` (or
  `[import] ingredient_parser`) to keep the previous behaviour; `brute` is also available.
  The manifest, `.env.example`, the docs and the `sabor-import` skill follow.
- **With Mealie, Sabor no longer uses Mealie's scrapers** (José's decision): Mealie's URL
  and HTML/JSON imports fall back to the AI provider configured in Mealie when their
  scraper fails. `import_recipe` with a recipe page now uses Sabor's own extractor for every
  store, and Mealie recipes, from `import_recipe` or `create_recipe`, are created through
  Mealie's CRUD API (`POST /api/recipes`, then `PATCH`). The page's image is downloaded by
  Sabor's SSRF-safe fetch (public addresses only, redirects included) and uploaded with
  `PUT /api/recipes/{slug}/image`: Mealie never fetches a URL from the page, since its own
  download admits addresses such as `100.64.0.0/10`. If a step after the creation fails,
  the half-created recipe is deleted. With Mealie, `sabor_capabilities`
  now lists the `sabor` URL importer instead of `mealie`, ISO durations such as `PT1H30M`
  are saved as `1 h 30 min`, and a recipe page whose name already exists is reported in
  `skips` (as with the other stores) instead of failing with `conflict`. Mealie no longer
  adds its own tags and categories to an imported page.


- Dependencies: `urllib3>=2.2` is now declared directly. Recipe image downloads read
  one socket read at a time (`HTTPResponse.read1`, added in urllib3 2.2.0) to keep their
  30 s limit, and `requests` alone still allowed urllib3 1.26, where every image
  download would have been skipped (#49).
- Free-text ingredient names also drop English unit words (`300 grams of rice` gives
  `rice` instead of `grams of rice`: gram(s), kilogram(s), liter(s)/litre(s),
  milliliter(s)/millilitre(s), unit(s), piece(s), dozen(s)). This changes the names
  used for pricing searches, pantry matching and shopping hints with every store,
  **Mealie included**, for lines written with those English words; Spanish lines keep
  their previous names (#49).
- SQLite/Postgres import normalization splits Spanish ingredient enumerations into
  one row per food (`2 g de harina y azúcar` becomes `harina` and `azúcar`). A
  shared amount is assigned to each food and flagged with the note `cantidad dudosa:
  línea con varios ingredientes`; compound names, preparations and lines without an
  amount are not split, and Mealie is unchanged (#49).
- SQLite and Postgres: new recipes without an explicit slug get one derived from
  their name (`tortilla-de-patatas`), with `-2`, `-3`... on collision, instead of a
  numeric identifier. Existing recipes keep their numeric slug and links (no data
  migration); nameless recipes keep numeric slugs; explicit slugs are unchanged.
  Postgres retries a slug taken concurrently by another process (#49).
- `server.json`: the OCI package advertises only the essential environment
  variables (language, store, Mealie, Bring, Mercadona, Open Prices, toolsets) and the `pypi`
  package (`uvx sabor-mcp`, stdio) none; `mcp-manifest.json` still lists all.
  The README carries the hidden `mcp-name` marker for registry ownership, and a
  manual *Publish PyPI* run targets TestPyPI unless PyPI is chosen; version tags
  still target PyPI. Nothing is published (#62).
- Store contract tests declare capability groups and backend-specific rating-sort
  and occurrence-ID behavior, with well-formed missing IDs supplied by fixtures (#5).
- Mercadona ranking prefers staples over equally close derivative products,
  without penalizing explicitly requested modifiers (#9).
- Cheapest pricing evaluates repeated ingredient quantities together, choosing a
  common product only for a strict procurement saving; mixed selections survive
  ties, overrides and strict policy are unchanged. Changed lines expose grouped
  selection reasons and combined-quantity alternatives; missing prices stay unknown.
  Each estimate reads the source once and uses a single per-call provider snapshot,
  so trial selections never mix catalog refreshes or repeat provider calls (#9).
- `mcp-manifest.json` and both `server.json` packages mark `MEALIE_BASE_URL` and
  `MEALIE_API_TOKEN` as optional (`required`/`isRequired: false`): they are only
  needed for the optional Mealie adapter, since SQLite is the default store.
  Runtime behavior with Mealie configured is unchanged (#36).
- Core readiness and tools now use the instance RecipeStore rather than requiring
  Mealie. Tags/comments/history and scheduling HTTP live in the Mealie adapter;
  list preview/clear and ID validation belong to stores. An injected Fake store
  exercises all 22 core tools without Mealie; Mealie remains the only production
  backend, with unchanged tool signatures and Mealie behavior (#36).
- Context-aware tools receive their `AppContext` explicitly per call through
  `bind_context`/`use_context` and `current_context()`, instead of returning a
  deferred `lambda ctx` that the binder executed. Public signatures, docstrings
  and MCP schemas are unchanged; direct Python calls still build a fresh
  compatibility context (#4).

### Fixed
- **The server announces Sabor's version**: `serverInfo.version` in `initialize` is now
  `0.4.0` instead of the `mcp` library version (`1.26.0`).
- **`sabor-mcp --help` works before `config.toml` exists**: with `SABOR_CONFIG` pointing at
  a file that `setup` has not created yet, `--help`, `--version` and
  `preferences --help` no longer stop with a traceback. Starting the server with that
  missing file now exits with code 2 and a one-line `sabor-mcp: error: …` message instead
  of a traceback (exit 1). `doctor` keeps its JSON error and exit code 2.
- **No `IncompleteFieldDefinitionWarning` on every command**: the harmless
  `pydantic_settings` warning about `Field 'lifespan'` from `mcp[cli]==1.26.0` is filtered,
  so the first `--help`, `setup` or `doctor` no longer looks like a failed install.
- **Install commands pin Python 3.12+**: `uvx sabor-mcp` and `uvx --from 'sabor-mcp[…]'`
  failed when uv's default interpreter was older than 3.12 (a uv-managed 3.10 or the macOS
  system 3.9): uv resolves a named tool with that interpreter and does not pick one that
  satisfies `requires-python` (checked with uv 0.9.26 and 0.13.7). The README, the one-click
  install links, `llms-install.md`, the docs and the MCP registry entry (`runtimeArguments`)
  now use `uvx --python ">=3.12" sabor-mcp`.
- With Mealie, `get_mealplan_week` on a week without entries, `get_shopping_lists` with no
  lists and `get_or_create_shopping_list` on a new Mealie returned `invalid_response`:
  Mealie 3.22 reports `total_pages: 0` for an empty result. That is now an empty result.
  Found by the 0.4.0 pre-release pass against a real Mealie.
- Recipe page times read by recipe-scrapers (whole minutes) are kept as ISO 8601
  durations (`PT35M`), so Mealie shows `35 min` instead of a bare `35`.
- Vertical videos (TikTok's 576x1024 or 720x1280) found no downloadable format: the
  720p limit applied to the height. It now applies to the short side, height for
  landscape and square video and width for vertical video, so a vertical video gets
  its 720-wide version. Formats without both sizes keep the height limit.
- Documentation and the `sabor-import` skill no longer present Instagram links as a
  working source: Sabor sends no login cookies, and Instagram without a session usually
  gives no duration, so the import is refused. The way for Instagram is to save the
  video and pass its absolute path (stdio).
- A test now checks that no tool description mentions an LLM, an AI provider or AI
  costs (0.3.0's `import_recipe` said "may ... incur LLM costs"; 0.4.0 already removed it).

- Video import from YouTube: videos served only as separate DASH video and audio
  streams failed with `Requested format is not available`, because Sabor asked yt-dlp
  for a single muxed mp4. It now downloads the best video and audio streams up to
  720p (mp4 + m4a preferred, each with its own fallback) as separate downloads and
  merges them with its own ffmpeg call; a selection that still lacks video or audio is
  retried as one muxed file, and rejected if there is none. The merge is bounded by
  the same 180 s budget (a hung merge returns `timeout`); the
  100 MB limit covers the streams together. A yt-dlp download error (`DownloadError`)
  reports `upstream_error` from `yt_dlp` with the redacted reason in `data.reason`
  (URLs replaced by `[url]`), instead of a generic error attributed to the video
  provider; other unexpected failures stay generic (#102).
- Mercadona search (`search_pricing_products`): after a leading amount, the cost
  query strips the same unit and connector words as `ingredient_name`, in Spanish and
  English (#95). `2 kilos de arroz` searched `kilos arroz` and `300 grams of rice`
  searched `grams of rice`, finding nothing; both now search the food. The article
  `one` is stripped like `un`/`una`/`uno`. Unit words without a preceding amount are
  kept (`pieza de pollo`, `grams of rice`), and so are connectors inside the name
  (`cream of mushroom`).
- `estimate_cost` passes its leading-number decision to the provider: `ProductQuery`
  gains an optional `lead_is_amount` (default `None`, the provider decides as before).
  The engine, which strips amounts itself, sends `False`, so Mercadona no longer
  re-reads `4 tomates` (kept as a name for 300 g) as four tomatoes and ranks
  `Pack 4 tomates` first. `search_pricing_products` and Open Prices are unchanged.
- `estimate_cost`: the preference for products carrying a text line's number
  (`4 quesos`) gives way when none of them can be valued and an unprocessed candidate
  can. An unpriced `Pizza 4 quesos` no longer leaves the line uncosted when
  `Quesos variados` has a price, and a substring provider (Open Prices) still
  searches `quesos` when its only carriers cannot be valued. A processed candidate
  (`Pizza de quesos`) never replaces an unpriced `4 quesos Hacendado`.
- `estimate_cost` on free-text shopping items (built-in stores): the stored name has
  its amount stripped (`quesos`), so `4 quesos` could never prefer `Pizza 4 quesos`.
  Rows now carry an explicit origin and free-text rows are matched on their original
  text; the line keeps its stripped name. Items from Mealie keep their previous
  selection (Beta A, #41).
- Name numbers must modify the food: `estimate_cost` and Mercadona search prefer a
  product for `4 quesos` only when its 4 is followed by quesos (`Pizza 4 quesos`),
  never the 4 of `Pizza 3 quesos pack 4 unidades` or the 2 of `Arroz 2 kg` for
  `2 arroz`. A number with no word after it (`chocolate 85%`) still only needs to
  appear.
- Written leading numerals in ingredient names: `estimate_cost` and Mercadona search
  read `cuatro quesos` like `4 quesos` (the same amount or name-number rule as
  digits). Mercadona search for `cuatro quesos` returned nothing because its cost
  query kept `cuatro`. Articles are never name numbers (`un queso` is not
  `1 queso`), the line keeps its written name, and `cuatro quesos` and `4 quesos`
  group together for the combined purchase.
- Leading fractions in ingredient names: `estimate_cost` and Mercadona search read
  the whole leading amount with the `parse_text` grammar (`1/2 kg`, `1 1/2 kg`,
  `½ kg`). `2 1/2 kg de harina` for 2.5 kg now matches `Harina` instead of keeping
  the name, and the `2` of `1/2 kg de arroz` no longer ranks `Arroz 2 kg` first. A
  fraction is always an amount, never a name number, unless its unit is a weight or
  volume of another dimension (`2 1/2 l de harina` for 0.5 kg keeps the name, like
  `300 ml` for 0.3 kg), with or without a space (`1/2l`, `300ml`). Search excludes the amount by
  position, so the `4` of `1/4 kg de 4 quesos` still ranks `Pizza 4 quesos` first.
- `search_pricing_products`: a product without a quote in the requested country
  (Open Prices has no local observation) is left out of the results instead of
  turning the whole search into `not_found`. `get_product_price` on that product
  still returns `not_found`.
- Open Prices search: when a one-word plural query (`guisantes`) returns fewer than
  the limit, its singular (`guisante`) is searched too and fills the remaining room,
  so singular product names (`Guisante fino`) are found. The original results are
  kept first and never displaced; multi-word queries are sent unchanged. If that
  extra singular request fails (timeout, HTTP or network error), the original
  results are still returned; with none, the error is kept.
- `estimate_cost`: when a line has no structured quantity and its amount comes from
  the text itself, a leading number without a unit (`4 quesos`) may be the amount or
  part of the name; products carrying the number are preferred (`Pizza 4 quesos`),
  falling back to the name without it. Countable foods the parser reads as pieces
  (`2 huevos`) and amounts with a unit (`300 g`) are unchanged.
- `estimate_cost`: a leading number in an item name counts as the line's own amount
  when it equals the resolved quantity in base units (`300 g de arroz` with `0.3 kg`,
  or a zero placeholder whose text gives `2 huevos`), so the product no longer has
  to carry it. Other leading numbers stay part of the name (`4 quesos` for 300 g).
- Mercadona search ranks products carrying a number that is part of the query's
  name first (`4 quesos` keeps `Pizza 4 quesos` inside the 50-result window, even
  though the cost query drops the leading `4`); amounts such as `500 g` or `2 huevos`
  do not change the order. `estimate_cost` now queries the provider with the name it
  matches on, so a leading amount never narrows the search.
- Bring! sync: free-text Mealie items no longer get a leading `1 ` (`1 600 g
  calabaza` is now `600 g calabaza`). Mealie stores them with quantity 1 and displays
  `1 <note>`; Sabor now sends the note. Free-text items with a real quantity keep
  Mealie's display (`3 limones`). This changes the Bring! preview and sync with
  **Mealie included**, an approved exception to Beta A (#41) decided in #101.
- Pricing matching for basic ingredients: `estimate_cost` no longer picks a cheaper
  processed or compound product when an unprocessed one matches (`merluza` gave
  `Croquetas`/`Palitos de merluza`, `jengibre` gave `Chicles de jengibre`, `atún` a
  sandwich), and whole-word matching tolerates one trailing `s`/`es` (`zanahoria`,
  `puerro` and `cebolla` now find `Zanahorias`, `Puerros`, `Cebollas`). Processed
  products are still used when nothing else matches or when the query asks for them.
  Mercadona search ranks unprocessed products first. Applies to every pricing
  provider; recipe stores are unaffected.
- With the built-in stores (SQLite, Postgres, Fake), cost estimates name a structured
  ingredient that has no food, display or note from its text (`300 g de arroz` becomes
  `arroz`), as free-text rows already do, so `exclude_pantry` matches it. Rows with a
  food name, and every Mealie row, are unchanged (#49).
- Legacy Mealie values (`MEALIE_BASE_URL`, `MEALIE_API_TOKEN`) are stripped like
  the startup settings, so the Spanish catalog reconciler and legacy Mealie calls
  never send a padded URL or `Authorization` header; clean values are unchanged (#49).
- Direct Mealie store searches with random ordering now supply the same daily UTC
  `paginationSeed` as the search tool when no seed is provided. Explicit seeds
  and non-random ordering are unchanged (#49).
- URL recipe extraction skips booleans in yield lists (`[true, "4"]` becomes
  `"4"`) and removes blank steps inside nested instruction sections while keeping
  section metadata. The default macOS configuration path is normalized too (#49).
- Polish from #49: SQLite `sort=last_made` breaks equal timestamps by the latest
  cooking event; preferences reject text UTF-8 cannot encode; a partial
  `add_to_shopping_list` failure keeps the operation data; `SABOR_CONFIG`,
  `XDG_CONFIG_HOME` and `APPDATA` expand `~` and are normalized, and without any home
  directory the default path fails with a clear error instead of a literal `~` path; `doctor` with the Mealie store and no base URL
  exits 2; `catalog` ignores unrelated invalid settings; URL import drops blank
  ingredient/step lines and keeps `recipeYield` as text; Mercadona ranking also
  penalizes plural/punctuated derivatives; the Postgres `doctor` probe reconnects
  once after a lost connection, without migrating.
- Mealie port operations translate legacy HTTP 404 failures to `not_found`
  rather than `upstream_error`; legacy tool response dictionaries are unchanged (#5).
- `mcp-manifest.json` no longer advertises Spoonacular and now lists every
  environment variable Sabor reads (adds `SABOR_TOOLSETS` and
  `SABOR_MERCADONA_ENABLED`) with real descriptions and
  code defaults; `MEALIE_BASE_URL` no longer claims a default. A contract test
  keeps the manifest in sync with the configuration parsers and `.env.example` (#34).
- Registered tools now isolate compatibility configuration,
  nutrition services and keyed/provider locks, correction stages, Bring catalog
  overrides and memory paths per AppContext (#3). Every registered tool binds
  context; workers copy it explicitly. Direct calls retain patchable defaults
  and share provider assembly with registration. Legacy Mercadona catalog and
  promotion state remains process-wide; this is not a security boundary.
- `estimate_cost` `source_digest` now hashes only the resolved source (line key,
  name, required quantity and base unit), so catalog refreshes no longer change
  it. The new `quote_digest` covers quote observations (#8).
- `import_recipe(dry_run=False)` now applies the same ingredient normalization
  and nutrition-after-import gate as `create_recipe` for URL
  imports, reported per slug in `normalization`, `nutrition` and
  `warnings` (#7).
- `import_recipe` `partial_failure` now runs the same normalization and
  nutrition hooks on the recipes it already created and reports them in
  `data.normalization`, `data.nutrition` and `data.warnings`; a hook crash adds
  a `post_commit_hooks_failed` warning instead of hiding the partial result. On
  a complete import a hook crash no longer re-runs the hooks or reports
  `partial_failure`/`upstream_error`: the import stays `ok` with that warning (#25).

### Security
- The import download guard (URL/image import and the new recipe images) now also
  refuses multicast addresses and IPv4 embedded in IPv6 (mapped, NAT64, 6to4, Teredo)
  that point to private or loopback space; Python reports several of these as global (#49).

## [0.3.0] - 2026-10-20

### Added
- RecipeStore abstraction and per-application AppContext; Mealie remains the
  first production store. Core tools use the injected store with existing MCP
  signatures and structured data preserved.
- Opt-in `pricing`: `search_pricing_products`, `get_product_price`, `estimate_cost`.
  Mercadona quotes include package/unit bases, provenance and uncertainty;
  Decimal-string consumption and procurement subtotals distinguish quantities
  consumed from whole packages purchased. Missing prices are never zero.
- Sync `preview_digest` binds approval to source/target/actions and instance
  scope; stale previews return a fresh preview and perform zero writes.
- Discovery lists recipe-store/pricing operations and native URL preview/commit
  and image commit-only import kinds. Documented plan → list → cost → sync flow.

### Changed
- `estimate_cost` on shopping lists reads amount and name from free-text
  (note-only) items such as `1 l leche`, whose Mealie quantity is a placeholder.
- Pricing defaults to `match_policy="cheapest"` (lowest checkout cost for the
  needed quantity, then unit price) with estimated selections and
  alternatives; Mercadona dozen (dc/dz), 100 ml and 100 g reference prices are
  normalized, and unknown denominators are derived from the package
  (`derived_unit_price`); `strict` preserves ambiguous exclusions, overrides take priority.
  Search/cost exclude non-food and rank closest token names. Unitless quantities
  assume count; egg dozen quotes normalize to per-piece.
- Mercadona catalog warm-up runs in one background worker with paced requests,
  bounded backoff and optional atomic `/data` cache; pricing calls never crawl
  synchronously. Stale snapshots remain usable with `stale_catalog`.
- License changed from MIT to GNU AGPL-3.0-only starting with 0.3.0. Releases
  up to 0.2.x remain MIT; contributions use inbound = outbound licensing.
- Bring transport/authentication/cache and Mercadona catalog cache are
  instance-owned. Sync reads the injected recipe store.
- Registered recipe creation again runs conservative normalization with instance
  settings/session; nutrition-after-import hook parity is retained. Unified
  imports use store creation/native import services; they still do not run the
  normalization/nutrition hooks.
- Discovery's `data.mealie.configured` remains for compatibility but is deprecated
  in favor of `data.capabilities.recipe_store`.

### Removed
- Four retailer-specific pricing tools, without aliases (migration below).
  There are now 50 application tools plus always-on discovery.

### Security
- Any sync conflicts block confirmed apply with zero writes. Append conflicts
  never silently authorize replace; replace requires its own approved preview.
- Digest confirmation rejects changed plans and cross-instance previews; remote
  changes during apply still cannot be made atomic across systems.

### Known limitations
- Cold Mercadona pricing returns `rate_limited` with a 120-second retry hint
  while warming. Datacenter anti-bot blocks may delay availability; partial
  catalogs tolerate at most 10% failed subcategories (`catalog_partial`).
- Single-tenant self-hosting only: legacy services, nutrition-after-import,
  video tagging and Gemini helpers retain global reads. AppContext and isolated
  Bring state do not establish shared-process multi-tenant safety.
- Mercadona is the only shipped pricing provider (unofficial API); Open Prices
  is deferred. Todoist is planned for 0.3.1. Other recipe stores are not shipped.
- No pantry subtraction, density/piece-weight guessing, purchases or distributed
  rollback. Unknown quantities/prices remain excluded or uncertain. Cost
  `source_digest` includes quote observations, not only source identity.
- Sync without `preview_digest` retains current-snapshot compatibility behavior,
  not binding to a prior approval. Image import has no read-only preview.

### Migration from 0.2.x

Breaking 0.x change: update callers and refresh MCP discovery after restarting.
Pin 0.2.x if callers cannot migrate; do not interpret old package totals as
quantity-consumption costs. Back up Sabor data and Mealie independently.

| Removed tool | Replacement |
|---|---|
| `mercadona_search_products` | `search_pricing_products(query=..., store={"provider":"mercadona"})` |
| `mercadona_get_product_price` | `get_product_price(product_id=..., store={"provider":"mercadona"})` |
| `mercadona_estimate_recipe_cost` | `estimate_cost(source={"kind":"recipe","slug":slug}, store={"provider":"mercadona"})`, or inline structured items preserving ingredient text |
| `mercadona_estimate_shopping_list_cost` | `estimate_cost(source={"kind":"shopping_list","list_id":id}, store={"provider":"mercadona"})`, or inline structured items |

To keep pricing, set `SABOR_MERCADONA_ENABLED=true` and **add `pricing`** to
`SABOR_TOOLSETS`. Defaults remain `core,import,shopping_sync`; credentials alone
never select the new tools. `legacy_pricing` retains only
`mercadona_get_price_drops` and `mercadona_get_new_arrivals` with their existing
arguments. Keep it explicitly selected if those promotion tools are needed.
Use decimal strings for numeric pricing operands, inspect coverage/uncertainty,
and replace preview → confirm sync calls with preview → show → approval →
`confirm=True, preview_digest=<approved digest>`. A `conflict` requires a newly
reviewed preview, not a blind retry. Existing core and import signatures remain.

## [0.2.0] - 2026-10-20

### Added
- Capability registry, configurable toolsets and always-on discovery.
- Filtered/paginated recipe search, food/tool suggestions, structured recipe
  reads and confirmed partial recipe updates.
- Shopping item read/check/remove and list composition from recipes or inclusive
  meal-plan dates with explicit servings scaling.
- Unified URL/text/image/video import with Gemini-native and OpenAI-compatible
  video adapters; provider-neutral shopping sync backed by Bring!.

### Changed
- Sabor is a kitchen-intelligence layer on top of Mealie, not a tool-count race.
- Results use `{ok:true,data:{...}}` or sanitized
  `{ok:false,error:{code,message,provider}}`; unwrap `data`, including legacy calls.
- Tool descriptions are English. Ingredients and instructions retain structure.
- Sync reads a Mealie source list; both append and replace preview by default.
- Legacy domains require explicit opt-in. Refresh MCP discovery after restart.

### Removed
- Ten duplicate/legacy tool names, with no compatibility aliases (table below).
- Independent wild-mode URL scraping and arbitrary caller-supplied Bring item
  strings. Populate a Mealie list first.
- Local-file video inputs are not supported by the unified importer.

### Security
- Sanitized error classification and discovery redaction; no upstream response
  bodies, exception text or credentials in public errors.
- Image downloads validate public addresses and redirects with pinned-IP TLS.
- Explicit preview/confirmation boundaries for destructive operations and sync;
  unknown targets never fall back. External processing still needs user consent.

### Migration from 0.1.x

This is a breaking 0.x release. Back up local memory/sidecar and Mealie separately.
Pin 0.1.1 if a client cannot migrate; there are no deprecated aliases.

| Removed name | Replacement call |
|---|---|
| `scrape_recipe` | `import_recipe(source=url, kind="url", dry_run=True)` |
| `import_recipe_to_mealie` | `import_recipe(source=url, kind="url", dry_run=False)` |
| `analyze_video_recipes` | `import_recipe(source=url, kind="video", dry_run=True)` |
| `import_video_recipes_to_mealie` | `import_recipe(source=url, kind="video", dry_run=False)` |
| `add_items_to_shopping_list` | `add_to_shopping_list(list_id=id, items=[...])` |
| `add_recipe_ingredients_to_list` | `add_to_shopping_list(list_id=id, recipe_slugs=[slug])` |
| `bring_get_lists` | `get_shopping_sync_targets(provider="bring")` |
| `bring_sync_list` | `sync_shopping_list(mealie_list_id=id, target={"provider":"bring","list_id":target_id}, mode="replace", confirm=False)` |
| `bring_add_items` | `sync_shopping_list(mealie_list_id=id, target={"provider":"bring","list_id":target_id}, mode="append", confirm=False)` |
| `spoonacular_search_by_nutrients` | `spoonacular_search_recipes(query="", max_calories=..., min_protein_g=...)` |

Map the nutrient search's `max_calories_kcal` to `max_calories`; retain the
other matching nutrient filters using the new schema. Import commits now require
explicit `dry_run=False`. For sync, create/populate the Mealie source first,
resolve the target, preview, ask, then repeat with `confirm=True`.

Environment changes:
- `SABOR_TOOLSETS` defaults to `core,import,shopping_sync`; explicitly empty
  means discovery only. Credentials no longer opt legacy tools in.
- `SABOR_MERCADONA_ENABLED=true` is required alongside `legacy_pricing`.
- `SABOR_LLM_BASE_URL`, `SABOR_LLM_MODEL`, `SABOR_LLM_API_KEY` configure
  compatible text/video processing. Remote endpoints require all three;
  localhost/127.0.0.1 may omit the key.
- `SABOR_VIDEO_PROVIDER` selects `gemini_native` or `openai_compatible`.
  Unset prefers configured Gemini, then compatible. Native Gemini requires the
  existing `GEMINI_API_KEY`; `VIDEO_RECIPE_GEMINI_MODEL` keeps its 0.1.x default `gemini-2.5-flash-lite`.
- Existing normalization/nutrition settings remain, but the unified importer
  does not currently run the old post-import normalization/nutrition hooks.

To keep the **remaining 0.1 domains** (not removed aliases), select all legacy sets:

```dotenv
SABOR_TOOLSETS=core,import,shopping_sync,legacy_spoonacular,legacy_pricing,legacy_memory,legacy_nutrition,legacy_catalog
SABOR_MERCADONA_ENABLED=true
```

Keep the corresponding Mealie, Spoonacular, Gemini and Bring! credentials and
existing nutrition flags. No selection restores the removed names or old result
shape. Update structured recipe consumers, list parameter names and approval
flows using the [current reference](README.md).


## [0.1.1] - 2026-10-19

### Fixed

- Bring! sync rejects unknown list names with the available names instead of
  silently replacing the first list.
- Mercadona cost estimates require whole-word matches and strip leading
  quantities and units; salt no longer matches salsa or salmon.

### Changed

- **Breaking for 0.x callers:** `bring_sync_list`, `clear_shopping_list`,
  `delete_shopping_list` and `clear_mealplan_week` now preview by default and
  make no content changes unless `confirm=True`. Review the preview and obtain
  user approval before confirming.
- Cost responses explicitly report `cost_basis: full_package_price`, a note,
  and `total_full_package_cost`; `total_estimated_cost` is retained for compatibility.
- Offline regression tests cover previews, confirmation and cost matching.

## [0.1.0] - 2026-10-19

Initial public release.

### Added

- A single Streamable HTTP MCP endpoint with 52 tools for Mealie recipes,
  shopping lists, meal planning, tags, comments and cooking history.
- Spoonacular recipe and nutrient search, web scraping/import, Gemini video
  recipe extraction/import, Bring! shopping sync and Mercadona price lookup.
- Persistent feedback, pantry notes and learned preferences.
- Spanish catalog reconciliation and conservative import normalization.
- Opt-in nutrition evidence, readiness reports, reviewed mappings and profiles,
  calculation, guarded publication and bounded backfill.
- Portable Docker Compose setup, configuration example, operations and backup
  guides, and an optional generalized OpenClaw/Telegram persona example.
- MIT license.

### Changed

- Integration code is split into a `sabor/` package while preserving the
  `sabor_mcp.py` entry point and public tool contract.
- Nutrition and automatic publication remain disabled by default.
