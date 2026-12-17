# openchia_cli/ + cli.py — the `openchia` interface, its commands, config and skins

Applies on top of the root `AGENTS.md`. What the interface is for: `docs/openchia/openchia_interface.md`.

## Interface architecture

`openchia_cli/openchia_main.py` is the installed `openchia` command. `cli.py` holds `OpenChiaCLI`, built
from mixins, each one part of the screen or of the turn: `cli_commands_mixin.py` (where each line goes:
a slash command to its handler, plain words to an Episode), `cli_episode_turn_mixin.py` (the turn: an
Episode run by GPAL in a process of its own, ended only by that Episode's own stop rule),
`cli_stream_mixin.py`, `cli_status_bar_mixin.py`, `cli_modal_mixin.py`, `cli_info_mixin.py`,
`cli_init_mixin.py`, `cli_terminal_mixin.py`, `cli_tui_mixin.py` (widgets, keybindings, panels) and
`cli_tui_runtime_mixin.py` (run-loop phases). Module-level helpers live in topical siblings:
`cli_config_load.py` (`load_cli_config()`: defaults + YAML merge), `cli_render.py` (colours, markdown,
panel wrap), `cli_terminal_input.py` (file drops, paste/Enter-key sequences), `cli_shutdown.py`.
**Rich** renders banner/panels; **prompt_toolkit** handles input and autocomplete.

The folder editor is `openchia_episode_editor.py` (a part in `$EDITOR`, `/save` as a version made by
the human, diffs, copies from the library); the record and version panes read a run through
`inspector/gpal_record.py`; `setup_gpal.py` keeps the settings a GPAL run is started with.

Rules: interactive menu-pickers use curses (`openchia_cli/curses_ui.py`). Never emit `\033[K` (ANSI
erase-to-EOL) in spinner/display code — it leaks as literal `?[K` under prompt_toolkit's
`patch_stdout`; space-pad instead: `f"\r{line}{' ' * pad}"`.

## Slash command registry (`openchia_cli/commands.py`)

`COMMAND_REGISTRY` (list of `CommandDef`) is the single source; dispatch (`resolve_command()`), help
(`help_lines()`) and completion derive from it. Fields: `name` (no slash), `description`, `category`,
`handler` (a key in `openchia_commands.HANDLERS`), `args_hint`, `aliases`, `subcommands`.
`slash_exec.run_slash` parses a line and calls `handler(cli, args)`. Every handler acts on an Episode:
the open folder and its versions, a run and its record, or the library; none ends, stops or approves
anything an Episode does.

**Adding a command:** (1) a `CommandDef` row in `COMMAND_REGISTRY`; (2) a `handler(cli, args)` function
in `openchia_commands.py` and its entry in `HANDLERS`. **There is no `elif` ladder — do not add one.**
**Adding an alias** = add to `aliases`; every surface updates automatically.

## Config system (`openchia_cli/config.py`)

- **config.yaml option:** add to `DEFAULT_CONFIG` (`openchia_cli/config_defaults.py`). Bump
  `_config_version` ONLY to actively migrate/transform existing config (rename keys, restructure);
  new keys deep-merge automatically. The settings a GPAL run is started with live in the `gpal:`
  section and the model in `model:` (`setup_gpal.py`).
- **.env = SECRETS ONLY** (keys, tokens, passwords): add to `OPTIONAL_ENV_VARS` with
  `{"description", "prompt", "url", "password": True, "category"}`. Non-secret settings go in
  config.yaml; if internal code needs an env mirror, bridge it in code (`terminal.cwd` →
  `TERMINAL_CWD`).
- **One writer.** Every write of a `config.yaml` goes through
  `openchia_cli.config.atomic_config_write` (→ `utils.atomic_roundtrip_yaml_save`, ruamel
  round-trip merge): comments, key order, quoting and blank lines survive, absent keys are
  deleted, and the fail-closed unreadable-file guard runs first. Never call
  `atomic_yaml_write` / `yaml.dump` / `yaml.safe_dump` on a config path;
  `tests/openchia_cli/test_config_yaml_comment_preservation.py` guards each path (#92554).
- **Three loaders — know which you're in:** `load_cli_config()` (the interface,
  `cli_config_load.py`); `load_config()` (setup and most readers, `openchia_cli/config.py`, merges
  `DEFAULT_CONFIG`); `openchia_cli/config_effective.py::load_user_config_effective()` (user file +
  managed overlay + `${VAR}` expansion + model-key canon, NO defaults — for presence-sensitive
  readers). Never hand-roll raw-read → overlay → expand; `read_user_config_raw` is for write-back
  round-trips only.
- **Working directory:** the interface uses `os.getcwd()`; a GPAL run acts in
  `GPAL_WORKING_DIRECTORY`.

## Skin engine (`openchia_cli/skin_engine.py`)

Skins are **pure data** (`SkinConfig`); no code change to add one. `init_skin_from_config()` reads
`display.skin` at startup; `get_active_skin()` (cached), `set_active_skin(name)`,
`load_skin(name)` (user `~/.hermes/skins/*.yaml` → built-ins in `_BUILTIN_SKINS` → default; missing
values inherit from `default`). Keys: `colors.*`, `spinner.*` (waiting/thinking faces, thinking_verbs,
wings), `tool_prefix`, `tool_emojis`, `branding.*` (agent_name, welcome, response_label,
prompt_symbol). The commented template is in `cli-config.yaml.example` under `display:`.
