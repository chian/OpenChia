# OpenChia on GPAL: what stays, what goes, what is ported, and the interface

Written 2026-12-12 from a read-only map of the repository, and revised the
same day after the user's answers. It was the plan; it was carried out the
same day, and "Status" below says what was done and what is left. Sections
1 to 7 are kept as the plan was written, so a path named there may already
be gone.

The user's answers, which this revision follows:

- "i mean not hermes specific chat product, but openchia still needs an
  interface which borrows a lot of these parts. you understand the
  difference?"
- "if they do not fit the scheme that cannot stay. porting depends on if we
  already have that function in our library or not. I thought I moved
  everything into gpal already, but if you see functions that do not have
  equivalents in gpal and can be ported into the scheme do it".

Settled with them: `ui-tui` goes unless the interface needs it (it does
not, section 2); profiles and session leases go unless the interface needs
them for resuming (it does not); a grader for the human's own judgement of
a version is not added now.

## Status (end of 2026-12-12, uncommitted)

**Done.**

- **Ports (section 3, PORT): all six rows.** `function_library/credit_assignors/column_volume.py`
  (both the dominated and the balanced volume); `function_library/yield_estimators/paired_incidence.py`,
  `preferential_discovery.py` (no minimum-goes gate or step cap; prior tunable as
  `DiscoveryPrior`), `value_of_computation.py` (`lookahead` required);
  `function_library/web_reading/web_reading.py` (`search_web`, `read_page`). Each has
  tests in `tests/function_library/`. Not ported, as section 3 says: the forecast half
  of the old credit assignment, the controllers, and the Duet profile's secret scope.
- **Removals (section 3, REMOVE), first pass.** Gone: A1 except `episode_runtime/`;
  A2; A3 except `agent/coding_context.py` and `agent/duet_coaching.md`; A5; from A4 only
  `pm/prepared_project.py` and the scripts; the parts of B1 to D3 that nothing kept
  imported (among them `skills/`, `optional-skills/`, `optional-mcps/`,
  `plugins/platforms/`, the updater, `ui-tui/`, `tui_gateway/`, `apps/`, `web/`,
  `website/`, `native/`, `evals/`), each with its tests.
- **Reworks (section 3, REWORK): all nine groups.** The interface shell
  (`cli.py`, `cli_episode_turn_mixin.py`, the command table, editor, inspector
  provider `inspector/gpal_record.py`, `openchia_banner.py`); providers to a
  `ModelTransport` (`llm_call_library/provider_transport.py`, `adapter_transport.py`,
  `openchia_cli/runtime_provider_transport.py`); permission prompts through a
  run's approvals folder (`tools/approval_bridge.py`); sessions as run directories
  and version trees; setup and doctor for a GPAL run (`openchia_cli/setup_gpal.py`);
  the GPAL surface (`gpal/run.py`: `design_message`, `design_folder`,
  `design_to_continue`, `version_tested`; `episode_runtime/folder_runner.py`:
  `send_to_run`, `ParentMessages`, `RecordTail`, `supplying`, `event_line`); the cuts
  that free the wrapped tools (`hermes_platform/host/processes.py`,
  `tools/environments/credential_env_names.py`); the `method_loop/` trims; packaging
  (project `openchia`, one script `openchia`, `hermes` runs PM only); documents.
- **Section 4: every item.** README, the architecture page, AGENTS.md, the
  `openchia` help, banner and tips, the GPAL docstrings, the index at the top of
  `episode_folder.md`, ADR 0012, and `/resume` saying in words why an old run
  cannot continue. The Hermes names of kept process basics stay, as section 4 says.
  Also rewritten: `CONTRIBUTING.md`, which described the Hermes agent.
- **Removals, second pass.** What the first pass held back because kept code
  still imported it, once the shell rework had cut those imports: `episode_runtime/`
  and `tests/episode_runtime/`; `agent/coding_context.py`, `agent/duet_coaching.md`;
  the A4 `openchia_cli/` files; the kanban chain of B1; B2 to B6, C1 (`gateway/`
  except `session_context.py`, `status.py` and the 15 files they import),
  C2 to C8, D1 (`run_agent.py`, `model_tools.py`, `agent/conversation_loop.py`,
  `openchia_cli/main.py`, the old `cli_*` mixins) and D2 (`hermes_state*.py`);
  `plugin-catalog/`; the tests of the old API; and the CI workflows, Nix
  packages, config sections and locale strings that named the removed code.

**Still open.**

- **GPAL additions:** a run taking further messages at its goes
  (`episode_runtime/episode_folder_run.py` and both `read_from_parent.py`); a design
  mode of its own for a design; a level for `/test`; `gpal/config.py` reading
  `GPAL_MODEL_PROVIDER`; a public "judge this version" in `design_child/task.py`
  in place of the private helpers `version_tested` calls. The list is kept in
  [`openchia_interface.md`](openchia_interface.md), "What GPAL exposes".
- **Library entries.** The ports have no entry yet in
  `function_library/statistical_tests/library_entries.py` (section 3 asked for one each).
- **The real-conversation test** of section 5, step 6, has not been run.
- **Held back while benchmark runs are live** (they import these files):
  the rest of `gateway/`, reached from `agent/skill_utils.py` and the wrapped
  tools' support; the guarded lazy imports of removed modules in
  `agent/message_sanitization.py`, `agent/skill_utils.py` and the
  `tools/registry.py` dispatch. Also left: the updater's remains
  (`openchia_cli/update_channel.py`, `steward.py`, `pm/update.py`,
  `scripts/write_install_stamp.py`, `urllib_security`) and
  `openchia_cli/_launchers.py`, which still launches the deleted
  `openchia_cli.main`; both are packaging work.

## 1. What OpenChia is now

OpenChia builds Episodes. An Episode is a folder (`goal.py`, `task.py`,
`credit.py`, `yield_estimator.py` with its settings, `messages/`,
`episode.py`). The runner in `episode_runtime/` loads it and runs it on the loop in `method_loop/`, and
`episode_runtime/folder_runner.py` runs a whole tree of them and writes
`record.jsonl`. Nothing else in OpenChia is a unit of work. There is no
Duet, no Architecture to approve, no Builder that emits modules, and no
campaign Refiner.

OpenChia is based on GPAL (`gpal/`). GPAL's root Episode takes a task,
and its designing Episode writes and revises Episode folders, tests them,
keeps each one as a version, and runs them. The shared library
`function_library/` at the repository root holds references by type
(`episodes/`, `yield_estimators/`, `credit_assignors/`, `commands/`,
`file_tools/`, `model_asking/`, `judging/`, `reports/`, `versions/`,
`statistical_tests/`, `printed_numbers/`, `outcome_words/`, `clock/`) that a
designer copies from. GPAL's own support,
`gpal/episodic_workflow/episode_support/`, is private to GPAL. A
hand-designed Episode carries its own support and runs on the same
backbone.

What OpenChia adds to GPAL is a human, and an interface for them. The
interface is OpenChia's own, conversational the way Codex or Claude Code
is: the human types, the model works, and both are seen in one
conversation. It differs from those tools, and from the Hermes chat it
borrows parts from, in one way: everything the human and the model do acts
on Episodes. The model the human talks with is always an Episode at its
goes, never a chat assistant, and a conversation's turn ends when that
Episode's own yield estimator and stop rule end it, never when the model
says it is done.

The repository grew out of Hermes (hermes-agent). GPAL uses no Hermes
agent and no Hermes concept. It wraps single Hermes tools (the terminal
command and the file tools, and after the ports in section 3 the web
search and page reading) as one step of a go. The interface borrows Hermes
interface parts: the prompt_toolkit shell, its full-screen layout and
streaming display, the model providers, the permission prompts and the
secret prompt. It borrows them as parts, with the Hermes agent turn taken
out from under them. Everything else of the Hermes chat product goes.

State on 2026-12-12, checked on disk: the runner has already moved to
`episode_runtime/folder_runner.py`, and the move is still uncommitted.
`llm_call_library/definitions.py` is gone, and so are the old
`function_library/*.py` registry modules. The accumulation and completion
estimators now live in `function_library/yield_estimators/`, beside the
ready stop rules. Nothing under `gpal/` imports `numeric_control_library`
any more, and `import numeric_control_library` now fails because
`function_library` no longer exports `FunctionImplementation`; every port
below is therefore a copy of the code, never an import. A live import of
`tools.terminal_tool` and `tools.file_tools` loads `agent`, `openchia_cli`
(config, auth, plugins, personality, the updater channel), `plugins.model_providers`,
`providers` and `registration_lifecycle`, and none of `gateway`,
`hermes_state`, `model_tools`, `toolsets`, `run_agent` or `cli`.

## 2. The interface

### What it is

`openchia` opens a conversation in the terminal, in the borrowed Hermes
shell: an input line with history, completion and paste, a streaming
transcript above it, a status bar under it, modal prompts over it. Beside
the transcript, behind a key, are three panes over the Episode tree the
conversation is about:

- **Folder pane.** The tree: the root, the designing Episode, the built
  Episodes and their children. Each row shows the current version number,
  who made it (`by`), the latest credit, and, when a run exists, the last
  fit and stop reading.
- **Version pane.** The selected folder's version tree. Each version shows
  its number, `by`, `made_from`, what changed, and its evidence (tests,
  checks, grader sheets, real runs). Selecting a version shows its diff
  against its parent. A second tab shows what that Episode's model is
  shown at its next go: for the root this is `task_view.as_of_now`, and for
  any other Episode it is its own messages.
- **Record pane.** It tails `record.jsonl`, grouped by Episode and run:
  goes, tool calls, credit (split the way that Episode's `credit.py` splits
  it), fits, the stop decision in words, and each child's report as its
  parent took it.

### Who the human talks with

Plain words are a message to an Episode, in the seat of that Episode's
parent:

- **With a folder open,** the words go to the designing Episode
  (`root/design_child/`) working on that folder, in the form the root
  sends: what to settle, what it is for, what is asked, what is given.
- **With nothing open,** the words are the task of a new run, and they go
  to GPAL's root Episode.
- **While that Episode is running,** the words are a further message from
  its parent. It is recorded at once as a `message` event and shown to the
  Episode at its next go through its own `messages/read_from_parent.py`.
  A message carries only what the human typed; nothing the interface
  generates is ever passed off as the human's words.

What the model does then streams into the conversation as that Episode's
goes, the way a coding assistant's turn streams: the choice it made, each
tool call and its answer, each file it wrote or patched as a diff and the
version it was saved as, each test or check and its result, its credit,
its fit, and its children's reports as it took them. The turn closes with
the stop decision in words, as the Episode's stop rule gave it. There is
no other way for it to close. Closing the interface does not stop a run
either: a run is always a separate process of the launch command inside the
repository, which the conversation follows.

### Commands (one dispatch table)

| Command | What it does |
|---|---|
| `/open <folder>`, `/edit <part>` | Open a folder, or a part of it (`goal.py`, `task.py`, `credit.py`, `yield_estimator.py` with its settings, a file in `messages/`, `episode.py`) in the folder workspace or in `$EDITOR`. |
| `/save "<what changed>"` | Save the human's edit as a version with `by="human"`. |
| `/versions`, `/diff [a] [b]`, `/use <n>` | List the tree, compare two versions, check one out. `/use` is also how the human goes back to earlier text. |
| `/test [level]` | Run the folder checks, the prebuilt folder tests (static, scripted) and the graders on the current version, and attach the results to it as evidence. |
| `/design [words]` | Start or continue the designing Episode on the open folder; the words are its message. Plain words do the same. |
| `/run <task-file> [dir]`, `/continue [dir]`, `/watch <dir>` | Start, continue or follow a run in its own process. |
| `/record [episode]` | That Episode's goes, credit, fits, stop and report, filtered from the record. |
| `/library [type]`, `/copy <entry>` | Browse the `function_library/` shelves and copy an entry into the open folder. A copy is an edit, so it becomes a version. |
| `/resume` | Pick up an earlier session: a run directory or a folder with its version tree (below). |
| `/model` | Choose the provider and model through the borrowed provider picker. The choice is the run's model transport. |
| `/setup`, `/doctor` | Set the model, `GPAL_TERMINAL` and `GPAL_WORKING_DIRECTORY`, then check that the model answers and the terminal backend runs. |

No command marks an Episode done, stops one, or approves or forbids a
choice. Only each Episode's own yield estimator and stop rule end it.

### Borrowed parts, and what each does here

- **The shell** (`cli.py` and the `openchia_cli/cli_*` mixins it keeps):
  input, history, completion, the full-screen prompt_toolkit layout, the
  status bar, streaming display, modal overlays, the external editor, the
  slash-command registry and its completion. Its chat turn
  (`cli_chat_turn_mixin.py`, which runs a Hermes `AIAgent`) and agent setup
  (`cli_agent_setup_mixin.py`) are taken out. One new mixin starts or
  messages an Episode and streams its goes from the record.
- **The model providers** (`providers/`, `plugins/model-providers/`,
  `openchia_cli/auth*.py`, `runtime_provider*.py`, `model_switch*.py`, the
  model catalogue files, the credential pool, and the per-provider wire
  adapters in `agent/`). The human picks a provider and model with
  `/model`; what the provider stack resolves (endpoint, credential, model,
  wire format) becomes a `ModelTransport` in `llm_call_library/`, which is
  what GPAL already calls. The model stays a swappable transport, never a
  design decision. A provider whose wire format the Responses transport
  does not speak is reached through its adapter, wrapped as a transport.
- **Permission prompts** (`tools/approval*.py`,
  `agent/terminal_approval_batch.py`, the approval and secret modals in
  `cli_modal_mixin.py`, `openchia_cli/approval_mode.py`,
  `callbacks.py`, `secret_prompt.py`). When an Episode's command would run
  something dangerous on the human's own machine (the local terminal
  backend), the human is asked, as Hermes asks today. A refusal goes back
  to the Episode as that command's answer, recorded like any other, so the
  Episode's credit, not the prompt, decides what it does next. A benchmark
  run has no human and runs in its sandboxed backend as it does today.
- **Session handling, as far as resuming needs it** (`cli_session_mixin.py`,
  reworked). A session is a run directory, or a folder with its version
  tree; the conversation's history is the run's record, where the human's
  messages are `message` events. `/resume` lists sessions from disk.
  Nothing else is needed: no session database, no profiles, no leases.

Nothing of `ui-tui/` (the Ink front end) or `tui_gateway/` is borrowed: the
prompt_toolkit shell is the one screen.

### How a human edit becomes a version

The designing Episode checks out its best-judged version between goes, so
an edit written straight onto the folder would be lost. Every `/save`,
`/copy` and `/use` therefore goes through `function_library/versions/`
(`save(folder, made_from=<version being viewed>, said=<the human's line>,
by="human")`, or `check_out`). Earlier text is never lost.

Nothing is taken on trust. `/test`, or the designing Episode's own next
check go, attaches evidence to the human's version exactly as it does for
its own versions. At its next go the designing Episode sees the human's
version in its tree, with `by` shown, and may build on it, compare against
it, or move away from it.

Which run picks up the edit follows the runner's existing rules:

- **A built folder.** Its hash changes, so its next commission is a fresh
  run tied to the human's version.
- **The root.** `continue_tree` refuses a changed root. The interface
  says so before saving and offers a new run directory. `continue_from`
  carries the version tree across.

A live run is never stopped to apply an edit.

### Credit and record

The human's say-so is never a gate. A human version earns or loses credit
by what the tests, graders and real runs measure on it, the same as any
other version. The designing Episode earns nothing for a version marked
`by="human"`; it is credited for what it does from that version. Every act
is already recorded: versions carry `by="human"`, `/use` adds a `reached`
line to the version log, and human messages are `message` events in the
run they went to. No grader of the human's own judgement is added now.

### What GPAL must expose (new code, all small)

1. **A designing-Episode entry in `gpal/run.py`.** It runs
   `root/design_child/` on a named folder with a message the human wrote,
   so the human takes the root's seat as that Episode's parent.
2. **A public test-and-attach call** in the same module. It runs the
   folder checks, folder tests and graders on a named version and attaches
   the results. The designing Episode already makes this call inside its
   goes.
3. **A message from the parent to a live run** in
   `episode_runtime/folder_runner.py`: it appends the human's words to the run
   as a `message` event addressed to one Episode, and that Episode's
   `read_from_parent` shows it at the next go.
4. **A tailing reader** in `episode_runtime/folder_runner.py` that returns only
   the lines added since the last read. Today `recorded_runs` reads the
   record once.
5. **One public surface.** `gpal/run.py` plus these calls, so the
   interface never imports `episode_support/`. The interface takes the
   version store from `function_library/versions/version_tree.py`.

**Later option, not built now: a human seat.** A model transport that, for
a chosen Episode, writes the request to `DIR/seat/<n>.json` and waits for
the human's answer, checked by that Episode's own form. It needs
`episode_path` stamped on `ModelTransportRequest` and an `answered_by`
label on `ask_model` returns.

## 3. Keep, port, remove, rework

Each path has one line of reasoning.

### KEEP

**GPAL and its backbone**

- `gpal/` (all of it): the system OpenChia is based on.
- `episode_runtime/episode_folder.py`, `episode_folder_messages.py`, `episode_folder_run.py`: the folder contract, message checks, and running one folder.
- `episode_runtime/folder_runner.py`: runs a tree and writes the record; the interface's entry to runs.
- `method_loop/episode.py`, `communication.py`, `identities.py`, `runtime.py`: the loop every go runs on.
- `function_library/` (all shelves, plus the new ones from PORT): the reference a designer copies from; also the interface's version store.
- `llm_call_library/responses_transport.py`: the run's model transport (`gpal/config.py`), and the target of the provider rework.
- `tests/gpal/`, `tests/method_loop/`, `tests/function_library/`, `tests/llm_call_library/`: they test what is kept.

**What the wrapped Hermes tools need at run time**

- `tools/terminal_tool.py`, `tools/terminal_tool_*.py`, `tools/terminal_scope.py`, `tools/environments/`, `tools/process_registry*.py`, `tools/shell_heredoc.py`, `tools/interrupt.py`, `tools/tool_backend_helpers.py`, `tools/tool_output_truncate.py`: wrapped by `function_library/commands/terminal_command.py`.
- `tools/file_tools*.py`, `tools/file_operations*.py`, `tools/file_state.py`, `tools/fuzzy_match.py`, `tools/patch_parser.py`, `tools/binary_extensions.py`: wrapped by `function_library/file_tools/file_tools.py`.
- `tools/web_tools.py`, `web_tools_extract.py`, `web_tools_rescue.py`, `web_tools_truncate.py`, `web_result_cache.py`, `website_policy.py`, `url_safety.py`, and `plugins/web/` (its search and extract providers): wrapped by the ported `function_library/web_reading/` (PORT).
- `tools/approval*.py`, `agent/terminal_approval_batch.py`: in the terminal tool's import closure, and the permission prompts the interface borrows.
- `tools/registry.py`, `tools/skill_provenance.py`, `registration_lifecycle.py`, plus the generic support files in `tools/` (`tool_output_limits.py`, `tool_result_storage.py`, `spill_safety.py`, `managed_tool_gateway.py`, `path_security.py`, `env_passthrough.py`, `credential_files.py`, `ansi_strip.py`, `thread_context.py`, `threat_patterns.py`, `tirith_security.py`, `debug_helpers.py`, ...): the wrapped tools register with them or import them. Prune by import once the removals land.
- `agent/file_safety.py`, `redact.py`, `runtime_self_protection.py`, `search_policy.py`, `tool_result_classification.py`, `jiter_preload.py`, `deadline.py`, `runtime_cwd.py`, `proxy_sources/`, `secret_scope.py`, `secret_sources/`, `terminal_env_registry.py`, `portal_tags.py`, `prompt_cache_scope.py`, `reasoning_effort.py`, `credential_persistence.py`: imported by the wrapped tools, at module level or lazily.
- `hermes_constants.py`, `hermes_constants_scratch.py`, `utils.py`, `hermes_yaml.py`, `hermes_logging.py`, `hermes_time.py`, `hermes_bootstrap.py`: process basics; GPAL calls `set/reset_hermes_home_override` and `atomic_yaml_write` directly.
- `openchia_cli/config.py`, `config_defaults.py`, `config_home.py`, `config_providers.py`, `config_read_errors.py`, `config_backups.py`, `config_effective.py`, `config_env_routing.py`, `config_migrations.py`, `managed_scope.py`, `stale_modules.py`, `env_loader.py`, `_early_recovery.py`, `route_identity.py`, `__init__.py`: the wrapped tools and the interface read and write config through them. Their imports are trimmed under REWORK.
- `openchia_cli/_subprocess_compat.py`, `version_info.py`: imported by `tools/process_registry.py`; code identity for the banner.
- `pm/` (all except `prepared_project.py`): dependency ownership, the test interpreter, `pm.shell` on the command path.
- `hermes_platform/`: machine facts; also the new home of the process-identity helpers (REWORK).
- `tests/tools/` (the files for kept tools), `tests/pm/` (all except `test_prepared_project.py`), `tests/hermes_platform/`, the top-level `tests/*.py` that test kept code, and the small infrastructure test folders (`tests/ci`, `conformance`, `verify`, `secret_sources`, `security`, `perf_guards`, `integration`, `installation`, `fixtures`, `fakes`, `_fixtures`, `compat`, `install`, `manual`).

**Hermes interface parts the interface borrows** (each is reworked; see REWORK group "Interface shell" and the three after it)

- The shell: `cli.py`; `openchia_cli/cli_terminal_mixin.py`, `cli_terminal_input.py`, `cli_render.py`, `cli_stream_mixin.py`, `cli_status_bar_mixin.py`, `cli_modal_mixin.py`, `cli_commands_mixin.py`, `cli_info_mixin.py`, `cli_init_mixin.py`, `cli_tui_mixin.py`, `cli_tui_runtime_mixin.py`, `cli_shutdown.py`, `cli_config_load.py`, `cli_footer_split.py`, `cli_unknown_command.py`, `commands.py`, `commands_completion.py`, `completion.py`, `slash_exec.py`, `pt_input_extras.py`, `input_sanitize.py`, `prompt_stash.py`, `clipboard.py`, `banner.py`, `skin_cmd.py`, `status_bar_git.py`, `terminal_breadcrumbs.py`, `cli_chat_error_copy.py`.
- The OpenChia front: `openchia_cli/openchia_main.py`, `openchia_commands.py`, `openchia_episode_editor.py`, `duet_banner.py` (renamed), `tips.py`, and the inspector shell `openchia_cli/inspector/terminal.py`, `navigation.py`, `model.py`, `render.py`, `__init__.py`.
- Look and terminal helpers with no agent concept: `openchia_cli/skin_engine.py`, `colors.py`, `cli_output.py`, `timefmt.py`, `sizefmt.py`, `stdio.py`, `fs_utils.py`, `terminal_notify.py`, `curses_ui.py`, `locales/` (pruned to what the shell's strings use).
- Model providers: `providers/`, `plugins/model-providers/`, `openchia_cli/auth.py` and `auth_*.py` (except `auth_spotify.py`), `auth_commands.py`, `runtime_provider*.py`, `providers.py`, `provider_catalog.py`, `model_switch.py`, `model_switch_providers.py`, `cli_model_switch_mixin.py`, `models*.py`, `model_catalog.py`, `model_normalize.py`, `model_search.py`, `model_selection_guards.py`, `model_setup_flows*.py`, `main_provider_setup.py`, `credential_lifecycle.py`, `copilot_auth.py`, `codex_models.py`, `azure_detect.py`; `agent/transports/` (except the refinement and coding-container files), `agent/anthropic_*.py`, `bedrock_adapter.py`, `gemini_native_adapter.py`, `gemini_schema.py`, `vertex_adapter.py`, `azure_identity_adapter.py`, `codex_responses_adapter.py`, `codex_headers.py`, `provider_*.py`, `credential_pool*.py`, `credential_sources.py`, `model_metadata*.py`, `models_dev.py`, `reasoning_params.py`.
- Permission prompts: `openchia_cli/approval_mode.py`, `callbacks.py`, `secret_prompt.py` (with `tools/approval*.py` above).
- Session handling: `openchia_cli/cli_session_mixin.py` (reworked to run directories and version trees).
- Setup and checks: `openchia_cli/setup_terminal.py`, `doctor.py`.

**Repository process and documents**

- `scripts/run_tests.sh`, `scripts/run_tests_parallel.py`, `scripts/ci/list_os_marked_tests.py`, `scripts/_activation.sh`, `scripts/_hermes-python`: the required test runner.
- `scripts/install.sh`, `install.ps1`, `write_install_stamp.py`, `build/`, `bundles/`, `nix/`: how the checkout is installed; pruned once the removals land.
- `docs/openchia/episode_folder.md`: the canonical folder contract.
- `docs/openchia/episode_communication.md`: kept and reworked (section 6).
- `docs/openchia/episode_message_passing_sources.md`, `episode_message_patterns.md`, `message_edit_cases_openchia.md`, `message_edit_cases_gene_annotation_episode.md`, `message_edit_cases_episodic_and_orbital.md`, `message_edit_cases_nano_graphrag.md`: source material for Episode messages.
- `docs/adr/README.md`: ADR process; it defines the Superseded status ADR 0012 uses.

### PORT

Every function in the code to be removed was checked against
`function_library/` on disk. These have no equivalent there and fit the
scheme: each is a pure formula or a single step, takes plain numbers or one
request, and decides nothing for an Episode. Each lands as a fresh,
standalone file (it imports nothing from `gpal/`, `method_loop/` or the old
packages), with one or two invariant tests in
`tests/function_library/<type>/`, and an entry in
`function_library/statistical_tests/library_entries.py` saying what it is
for. Its old doc page is folded into its module docstring, and its
attribution moves in `THIRD_PARTY_NOTICES.md`.

| From | To | What |
|---|---|---|
| `numeric_control_library/credit_assignment.py` (`dominated_hypervolume`, `marginal_dominated_hypervolume`, the column-progress core of `MarginalHypervolumeAssignment`) | `function_library/credit_assignors/column_volume.py` | Credit for work with several result columns: each column's progress is its distinct accepted results over that column's total, and a go earns the gain in the volume those progresses span. |
| `numeric_control_library/preferential_discovery.py` (`_relaxed_geometric_volume`, `_volume_relaxation`, `_progress_denominator`, the score of `VolumeCredit`) | `function_library/credit_assignors/column_volume.py` | The balanced variant of the same credit: `geomean(eps + progress) - eps` with `eps = 1/(2C)`, so an empty column is no zero cliff and progress on a lagging column earns more. |
| `numeric_control_library/rarefaction.py` (`paired_incidence` with `_wilson_probability`, `_conditional_next_yield`, `_remaining_richness`, `_product_band`) | `function_library/yield_estimators/paired_incidence.py` | Full-history incidence estimate of how many distinct results remain (Chao2 from singletons and doubletons) and of the next go's yield, with bands; takes plain counts instead of the old state record. |
| `numeric_control_library/preferential_discovery.py` (`_IncidenceEstimator`, model `joint_preferential_discovery_v1`, with its banded estimate) | `function_library/yield_estimators/preferential_discovery.py` | Joint fit of whether a go observes anything and how many new results it finds, through a shared latent variable with a declining rank trend; MAP fit over the whole ordered history, Laplace bands on the log of the amount above the floor; forecasts next and remaining discoveries. |
| `numeric_control_library/value_of_computation.py` (`value_of_computation`, `BayesianTransitionModel`, `Prediction`, `HypotheticalObservation`) | `function_library/yield_estimators/value_of_computation.py` | Finite-lookahead Bayesian value of computation: the expected terminal score after one more action and adaptive continuation, against the score now, from a Dirichlet transition model learned from observed transitions. |
| `iterative_episode_refiner/research_sources.py` (`_web_search`, `_read_url` with its public-address check, `validate_request` for those two) | `function_library/web_reading/web_reading.py` | Two single steps for an Episode that reads the web: one search query, one page read as markdown. Each wraps one Hermes web tool, as `terminal_command` wraps the terminal; whether the network is reachable is the run's sandbox's business. |

Checked and not ported, because the library already has the equivalent or
it does not fit the scheme:

- `numeric_control_library/accumulation.py`, `accumulation_control.py` (`estimate_accumulation_yield`, `_filled_outstanding`): `function_library/yield_estimators/accumulation.py` with `outstanding_history`, and `stop_rules.open_search`.
- `numeric_control_library/completion.py`: `function_library/yield_estimators/completion.py`, and `stop_rules.finite_target` and `bounded_quality`.
- `numeric_control_library/continuation.py` (`predicted_credit_upper_bound`): `completion.predicted_gain_upper_bound` and the stop rules.
- `numeric_control_library/controller.py`, `computation_adapter.py`, `preferential_control.py`, and the controller half of `preferential_discovery.py` (`_NumericalController`, `EstimatorController`, `bind_controller`, `ControllerConfig`): composition glue for the old controller boundary; an Episode now binds an estimator and a stop rule in its own `yield_estimator.py`.
- `preferential_discovery.adaptive_marginal_credit_threshold`: it sets the stop threshold from recent productive credit, which is counting productive goes, not fitting a formula.
- `research_sources._library_search`, `_read_library`: `function_library/file_tools/` search and GPAL's `example_lookup`.
- `episode_builder/emitter.py`, `planner.py`, `inspection.py`: the designing Episode writes folders with the file tools; `function_library/file_tools/episode_folder_static.py` is the static reading.
- `episode_library/*.py`: old-format declarations whose code lives in nano-graphrag, not here; an example Episode enters `function_library/episodes/` only as a folder that has run end to end.
- `iterative_episode_refiner/` (measurement, judgment, cycles, control, grounding, ...), `episode_runtime/` (broker, executor, sandbox, harness, learning ledger), `handoff_library/`, `question_table_goal_library/`, `http_call_library/`, and the `agent/` Duet and Episode-contract files: host admission, grants and schedules for the Duet, Builder and Refiner. They decide for an Episode, or hold contracts that are now a folder's own parts. The network is reached through the command tool or the web-reading port.

### REMOVE

The groups below are disjoint and can be deleted in parallel. Before any of
them, the REWORK group "Cuts that keep the wrapped tools working" and the
interface shell's cut (step 1 of section 5) take every import of a removed
module out of kept code; then no group's deletion needs an edit in another
group's paths. Each group removes its own tests in the same commit
(`tests/test_tests_tree_layout.py` requires that), and every test file
that imports a removed module, found by import, goes with that module's
group.

**A1. Old Episode packages** (Duet → Architecture → Builder → isolated Run → campaign Refiner): `iterative_episode_refiner/` (the four uncommitted files included, section 6), `episode_builder/`, `episode_library/`, `handoff_library/`, `question_table_goal_library/`, `episode_runtime/`, `http_call_library/`, `launch_default.json`. Replaced by GPAL's root, designing Episode, checks, graders, stop rules, version tree and runner. Tests: `tests/iterative_episode_refiner/`, `tests/episode_builder/`, `tests/episode_runtime/`.

**A2. `numeric_control_library/`**, after its PORT rows land. Tests: `tests/numeric_control_library/` (their invariants move with the ports).

**A3. Old Episode code in `agent/` and `tools/`**: `agent/openchia_host.py`, `openchia_agents.py`, `openchia_build_continue.py`, `openchia_build_job.py`, `openchia_build_recovery.py`, `openchia_run_continue.py`, `openchia_run_job.py`, `duet_contracts.py`, `duet_service.py`, `duet_store.py`, `duet_episode_transport.py`, `duet_coaching.md`, `episode_contracts.py`, `episode_contract_models.py`, `episode_call_contracts.py`, `episode_blueprints.py`, `episode_advisories.py`, `episode_launch.py`, `episode_launch_host.py`, `episode_launch_transport.py`, `model_call_recovery.py`, `model_call_recovery_policy.py`, `build_refinement.py`, `build_refinement_authority.py`, `refinement_coding.py`, `refiner_role_routes.py`, `workflow_coding.py`, `workflow_editing.py`, `coding_context.py`; `agent/transports/refinement_chat.py`, `refinement_claude.py`, `refinement_codex.py`, `coding_container.py`; `tools/duet_tool.py`. Tests: the `tests/agent/` files listed in the earlier map (`test_episode_advisories.py`, `test_refiner_role_routes.py`, `test_refinement_chat_coding.py`, `test_episode_testing_launch.py`, `test_build_refinement_job.py`, `test_repeatable_episode_calls.py`, `test_egress_allowlist_contract.py`, `test_run_environment_status.py`, `test_duet_store_transactions.py`, `test_model_call_liveness.py`, `test_model_call_failed_attempt_replacement.py`, `test_build_result_publication.py`, `test_episode_model_failure_reporting.py`, `test_inline_episode_architecture_cas.py`, `test_launch_transport_streams.py`, `test_secret_scope_pinned_launch_home.py`, `test_episode_launch_receipts.py`).

**A4. Old Episode code in `openchia_cli/`, `pm/` and `scripts/`**: `openchia_cli/duet_cli.py`, `openchia_background.py`, `openchia_episode_views.py`, `episode_launch_command.py`, `episode_launch_setup.py`, `episode_test_command.py`, `refiner_command.py`, `workflow_coding_command.py`, `doctor_episode_runtime.py`; `openchia_cli/inspector/refiner.py`, `refiner_details.py`, `refiner_controller.py`, `archive.py`, `run_reader.py`; `pm/prepared_project.py`; `scripts/openchia_live_model_bridge.py`, `scripts/apparmor/`, `scripts/openchia-codex`. Tests: `tests/openchia_cli/test_background_duet_recovery.py`, `test_episode_launch_setup.py`, `test_episode_test_continuation.py`, `test_episode_architecture_structure.py`, `test_doctor_episode_runtime.py`, `inspector/test_recorded_history.py`, `inspector/test_run_history.py`, `inspector/test_observation_cache.py`, `inspector/test_reader_failures.py`; `tests/scripts/test_openchia_live_model_bridge.py`; `tests/pm/test_prepared_project.py`.

**A5. Old Episode documents**: `LAUNCH_HANDOFF.md`, `reports/`, `hermes_cli/`; `docs/openchia/duet_owned_episode_design.md`, `build_continuation.md`, `materialization_refiner_handoff.md`, `target_workflow_environment.md`, `implementer_coding_workspace.md`, every `iterative_episode_refiner_*` page and `iterative_episode_refiner_goal.json` (the uncommitted `iterative_episode_refiner_episodes.md` included), `unified_episode_test_harness_*.md`, `episode_launch_configuration.md`, `model_call_recovery.md`, `systemd_setup.md`, `numeric_credit_intervals.md`, `epistemic_yield.md`, `epistemic_yield_acceptance.md`, `codebase_design_draft.md`, `architecture-review.md`, `refiner_terminal_viewer_validation.md`, `acceptance/`, `figures/`, and `preferential_discovery.md`, `value_of_computation.md` once folded into their ports; `docs/adr/0001-*` (the Hermes agent turn's interrupt field; its rule, that a message carries only what the human typed, is restated in the interface page), `0002-*`, `0004-*`, `0005-*`, `0006-*`, `0007-*`, `0008-*`, `0009-*`, `0010-*`, `0011-*` (0007, 0009 and 0011 are the user's uncommitted files, section 6). ADR 0012 names them as superseded. No tests.

**B1. Kanban and projects**: `openchia_cli/kanban*.py`, `projects_cmd.py`, `projects_db.py`, `blueprint_cmd.py`; `tools/kanban_tools*.py`, `tools/kanban_toolset_context.py`, `tools/blueprints.py`; `agent/kanban_stop.py`; `plugins/kanban/`. A second way of splitting work beside the Episode tree. Tests: the `tests/openchia_cli/`, `tests/tools/`, `tests/agent/`, `tests/plugins/` files that import them.

**B2. Delegation and subagents**: `tools/delegate_tool*.py`, `tools/async_delegation*.py`, `tools/delegation_live_log.py`, `tools/delegation_output_schema.py`, `tools/subagent_worktree.py`, `agent/subagent_lifecycle.py`, `openchia_cli/cli_subagent_monitor.py`. The unit of work is an Episode, never a subagent. Tests: those that import them.

**B3. Model-says-done loops and Mixture-of-Agents**: `openchia_cli/goals.py`, `goal_command.py`, `loops.py`, `heartbeat.py`, `cli_loops_mixin.py`, `moa_cmd.py`, `moa_config.py`; `agent/moa_*.py`. They end when a model says done, and "goal" collides with `goal.py`. Tests: those that import them.

**B4. Self-improvement and memory**: `agent/curator.py`, `curator_backup.py`, `background_review.py`, `review_idle_queue.py`, `review_engine.py`, `learning_graph.py`, `learning_graph_render.py`, `learning_mutations.py`, `learn_prompt.py`, `insights.py`, `memory_manager.py`, `memory_provider.py`; `tools/memory_tool*.py`, `tools/session_search_tool.py`; `plugins/memory/`; `openchia_cli/curator.py`, `journey.py`, `memory_setup.py`, `memory_oauth.py`, `memory_provider_migration.py`, `profile_memory_config.py`, `write_approval_commands.py`. In OpenChia learning happens through credit. Tests: `tests/honcho_plugin/`, `tests/openviking_plugin/`, and those that import them.

**B5. Scheduled agent turns**: `cron/`, `tools/cronjob_*.py`, `plugins/cron_providers/`, `openchia_cli/cron.py`, `agent/periodic_scheduler.py`. Tests: `tests/cron/`.

**B6. Skills**: `skills/`, `optional-skills/`, `optional-mcps/`, `agent/skill_*.py`, `agent/skill_bundles.py`, `tools/skill*.py` except `skill_provenance.py` (until the cut removes its import), `openchia_cli/skills_hub.py`, `skills_config.py`. A general-assistant catalogue. Tests: `tests/skills/` and those that import them.

**C1. Messaging gateway**: `gateway/` (after `status.py`'s helpers move), `plugins/platforms/`, `plugins/teams_pipeline/`, `openchia_cli/gateway*.py`, `service_manager.py`, `container_boot.py`, `commands_platforms.py`, `setup_platforms.py`, `setup_whatsapp_cloud.py`, `main_platform_setup.py`, `send_cmd.py`, `slack_cli.py`, `telegram_managed_bot.py`, `dingtalk_auth.py`, `pairing.py`, `webhook.py`, `platforms.py`, `setup_hidden_env.py`, `quiet_single_query.py`, `mem_trim.py`; `tools/send_message*.py`, `react_to_message_tool.py`, `discord_tool.py`, `feishu_*.py`, `yuanbao_tools.py`, `homeassistant_tool.py`, `microsoft_graph_*.py`, `openrouter_client.py`, `bot_*.py`, `bot_desktop/`; `agent/reactions.py`, `outbound_webhooks.py`; `scripts/whatsapp-bridge/`. Tests: `tests/gateway/` and those that import them.

**C2. Nous account, billing, usage and telemetry**: `openchia_cli/cli_billing_mixin.py`, `nous_*.py`, `anon_*.py`, `free_tier_bootstrap.py`, `portal_cli.py`, `diagnostics_upload.py`, `observability/`; `plugins/observability/`; `agent/billing_*.py`, `account_usage.py`, `credits_tracker.py`, `rate_limit_credits.py`, `subscription_view.py`, `usage_anchor.py`, `usage_pricing.py`, `aux_accounting.py`, `nous_rate_guard.py`, `nous_wire.py`, `trace_upload.py`; `scripts/observability/`. Tests: those that import them.

**C3. The Hermes updater and release**: `openchia_cli/update_*.py`, `_old_updater.py`, `_update_takeover.py`, `old_updater_*.py`, `npm_engine.py`, `psutil_android.py`, `managed_uv.py`, `build_info.py`, `runtime_paths.py`, `post_update.py`, `boot_bootstrap.py`, `source_*.py`, `github_api.py`, `gitlock.py`, `security_advisories.py`, `security_audit*.py`, `release_channels.py`, `steward.py`, `urllib_security.py`, `backend_retirement.py`, `relaunch.py`; `scripts/releases/`, `scripts/desktop-update/`, `scripts/release-content-types.json`. OpenChia runs from a git checkout. Tests: those that import them.

**C4. Plugin management**: `openchia_cli/plugins*.py`, `plugin_*.py`, `agent_plugins.py`, `platform_actions.py`, `approval_transport.py`, `middleware.py`, `relay_plugin_*.py`, `personality.py`, `default_soul.py`, `SOUL.md`; `plugins/plugin_loader.py`, `plugin_storage.py`, `plugin_utils.py`, `plugins/__init__.py` (after `providers/` and `plugins/web/` load their providers directly); `plugin-catalog/`. Tests: `tests/plugins/` for these, and those that import them.

**C5. Agent tool providers**: `plugins/browser/`, `image_gen/`, `video_gen/`, `spotify/`, `google_meet/`, `context_engine/`, `hermes-achievements/`, `disk-cleanup/`, `security-guidance/`; `openchia_cli/auth_spotify.py`. Tests: those that import them.

**C6. Browser, media, voice and desktop-GUI tools**: `tools/browser_*.py`, `vision_tools*.py`, `image_generation*.py`, `image_source.py`, `video_generation_tool.py`, `xai_video_tools.py`, `xai_http.py`, `fal_common.py`, `tts_*.py`, `neutts_*`, `transcription_*.py`, `voice_*.py`, `wake_word*.py`, `wakewords/`, `audio_container.py`, `computer_use_tool.py`, `computer_use/`, `tour_tool.py`, `tip_tool.py`, `focus_pane_tool.py`, `apply_layout_tool.py`, `annotate_preview_tool.py`, `open_preview_tool.py`, `preview_tool.py`, `read_preview_tool.py`, `drive_preview_tool.py`, `read_window_tool.py`, `desktop_ui.py`, `project_tools.py`; `agent/browser_*.py`, `image_gen_*.py`, `image_*.py`, `video_gen_*.py`, `tts_*.py`, `transcription_*.py`, `vision_message_prep.py`, `terminal_env_provider.py`, `pet/`; `openchia_cli/cli_voice_mixin.py`, `voice.py`, `setup_tts.py`, `pets.py`. Tests: `tests/computer_use/` and those that import them.

**C7. Hermes agent tool configuration and MCP**: `openchia_cli/tools_config*.py`, `toolset_scope.py`, `toolset_validation.py`, `tool_availability_notices.py`, `mcp_*.py`, `browser_connect.py`, `browser_runtime.py`, `sandbox_image_switch.py`, `vercel_auth.py`, `proxy/`, `proxy_cli.py`, `local_runtime/`; `tools/mcp_*.py`; `mcp_serve.py`; `tools/code_execution_*.py`. Tests: `tests/test_mcp_serve.py` and those that import them.

**C8. Install administration**: `openchia_cli/backup*.py`, `uninstall.py`, `gui_uninstall.py`, `data_cleanup*.py`, `home_data_layout.py`, `archive_safe.py`, `migrate.py`, `setup_migration.py`, `xai_retirement.py`, `bundles.py`, `vault.py`, `secrets_cli.py`, `onepassword_secrets_cli.py`, `_secrets_common.py`, `git_credentials.py`, `approvals_suggest.py`, `approvals_test.py`, `hooks.py`, `worktree_*.py`, `console_engine.py`, `image_provenance.py`, `timeouts.py`, `_install_repair.py`, `main_install_repair.py`, `_scan_venv_blockers.py`, `install_identity.py`, `inventory.py`, `checkpoints.py`, `dump.py`, `debug.py`; `scripts/docker_config_migrate.py`, `scripts/termux/`. Tests: `tests/tools/test_docker_config_migrate.py` and those that import them.

**D1. The Hermes agent turn** (the chat product's core; the interface takes no part of it): `run_agent.py`, `model_tools.py`, `toolsets.py`, `trajectory_compressor.py`, `hermes_startup_watchdog.py`, `acp_adapter/`, `evals/`; in `agent/`: `conversation_loop.py`, `turn_*.py`, `agent_init.py`, `agent_runtime_helpers.py`, `legacy_cli.py`, `oneshot*.py`, `context_*.py`, `conversation_compression*.py`, `compression_*.py`, `micro_compaction.py`, `native_compaction.py`, `manual_compression_feedback.py`, `compaction_display.py`, `prompt_builder.py`, `prompt_caching.py`, `prompt_cache_boundary.py`, `system_prompt.py`, `plan_prompt.py`, `subdirectory_hints.py`, `iteration_budget.py`, `verification_*.py`, `verify/`, `verify_hooks.py`, `tool_executor.py`, `tool_dispatch_helpers.py`, `tool_guardrails.py`, `inline_tool_executors.py`, `repetition_guard.py`, `empty_response_guard.py`, `chat_completion_*.py`, `stream_*.py`, `display.py`, `auxiliary_*.py`, `title_generator.py`, `trajectory.py`, `transcript_repair.py`, `history_commentary.py`, `side_question.py`, `relay_*.py`, `monitoring/`, `lsp/`, `codex_runtime*.py`, `acp_openai_bridge.py`, `copilot_acp_client.py`, `onboarding.py`, `think_scrubber.py`, `thinking_timeout_guidance.py`, `estop.py`, `shell_hooks.py`, `api_request_hooks.py`, `plugin_llm.py`, `plugin_stream_hooks.py`, `session_activity.py`, `session_persistence.py`, `activity_tracking.py`, `delegation_context.py` (after its one function moves, REWORK); in `openchia_cli/`: `main.py`, `_parser.py`, `subcommands/`, `main_agent_cmds.py`, `main_dep_hints.py`, `cli_chat_turn_mixin.py`, `cli_agent_setup_mixin.py`, `cli_single_query.py`, `cli_process_notifications.py`, `cli_process_dock.py`, `cli_session_dock.py`, `cli_auto_maintenance.py`, `oneshot.py`, `stream_json.py`, `chat_catalog.py`, `agent_import*.py`, `foreign_sessions*.py`, `suggestions_cmd.py`, `init_command.py`, `partial_compress.py`, `prompt_size.py`, `focus_view.py`, `bang_shell.py`, `claw.py`, `context_switch_guard.py`, `fallback_cmd.py`, `fallback_config.py`, `model_cost_guard.py`, `model_data_policy_guard.py`, `codex_runtime_*.py`; `scripts/openchia-codex` goes in A4. Tests: `tests/acp_adapter/`, `tests/monitoring/`, `tests/e2e/`, `tests/evals/`, `tests/test_trajectory_compressor*.py`, `tests/test_agent_close_lifecycle.py`, `tests/test_model_tools_async_bridge.py`, `tests/test_get_tool_definitions_cache_isolation.py`, `tests/run_interrupt_test.py`, `tests/tools/test_model_tools.py`, and the `tests/agent/` and `tests/openchia_cli/` files that import them.

**D2. Sessions and profiles**: `hermes_state*.py`, `native/`, `openchia_cli/active_sessions.py`, `session_*.py`, `sessions_*.py`, `shared_session_attach.py`, `profiles*.py`, `profile_*.py`, `setup_profile.py`, `shared_profile_warning.py`, and `sqlite_*.py` once nothing kept imports them (`runtime_state.py` and `process_identity.py` stay: `pm/` imports them). A session is a run directory or a folder's version tree; resuming needs no database, profile or lease. Tests: `tests/hermes_state/` and those that import them.

**D3. Second front ends**: `ui-tui/`, `tui_gateway/`, `apps/`, `tests-js/`, `web/`, `website/`, `package.json`, `package-lock.json`, `eslint.config.shared.mjs`; `openchia_cli/main_tui_launch.py`, `pty_bridge.py`, `pty_session.py`, `win_pty_bridge.py`, `windows_ssh_runtime.py`, `desktop_console.py`, `main_desktop.py`, `desktop_update_verify.py`, `linux_desktop_entry.py`, `macos_*.py`, `bundled_app.py`, `web_server*.py`, `web_routers/`, `web_*.py`, `main_dashboard.py`, `main_web_build.py`, `dashboard_*`, `dashboard_auth/`; `plugins/dashboard_auth/`. The prompt_toolkit shell is the one screen. Tests: `tests/tui_gateway/`, `tests/desktop/`, `tests/dashboard/` and those that import them.

### REWORK

Grouped by component; the groups touch disjoint paths.

**Interface shell.** `cli.py`; the kept `openchia_cli/cli_*` mixins; `commands.py`, `slash_exec.py`; `openchia_main.py`, `openchia_commands.py`, `openchia_episode_editor.py`, `duet_banner.py`, `tips.py`, `cli_chat_error_copy.py`; `openchia_cli/inspector/terminal.py`, `navigation.py`, `model.py`, `render.py`, `__init__.py`; two new files (`openchia_cli/cli_episode_turn_mixin.py`, `openchia_cli/inspector/gpal_record.py`). Take the Hermes turn out of `OpenChiaCLIBase` (chat turn, agent setup, billing, loops, voice, process docks, subagent monitor); add the Episode turn that starts or messages an Episode and streams its goes from the record; replace the command registry's rows with the table in section 2 and drop the build and run state tables; give the editor the six folder parts, the version tree and diff; add the record and version provider to the inspector; rename the banner and drop the Duet wording; keep one tips block with the new commands; drop `openchia_duet_init_failure_message`; `openchia_main.py` stops calling `openchia_cli.main` and launches the reworked shell. Tests: rewrite `tests/openchia_cli/test_openchia_cli_commands.py`, `test_banner_identity.py`, `inspector/test_terminal_and_cli.py` against the new commands, banner and provider.

**Model providers to GPAL's transport.** `providers/`, `plugins/model-providers/`, `openchia_cli/auth*.py`, `runtime_provider*.py`, `model_switch*.py`, `cli_model_switch_mixin.py`, `main_provider_setup.py`, `agent/transports/`, the provider adapters in `agent/`; `llm_call_library/transport.py`, `calls.py`, `contracts.py`, `responses_transport.py`. Make provider resolution produce a `ModelTransport`, wrapping a non-Responses adapter as one; let `/model` and first-run setup write the run's model setting; load provider plugins directly so `plugins/__init__.py` and the plugin core can go; drop the `_host_transport` fallback to `agent.auxiliary_client` and the Hermes request fields (`task`, `main_runtime`, `reasoning_config`); keep `structured_json_completion`, `CallOptions`, `CallFailureKind` and `StructuredJSONRequest`, and drop the probability judgments and the role/tier to auxiliary-task table.

**Permission prompts.** `tools/approval*.py`, `agent/terminal_approval_batch.py`, `openchia_cli/approval_mode.py`, `callbacks.py`, `secret_prompt.py`, the approval modal in `cli_modal_mixin.py` (with the shell group, so it lands in that group's commit). Route the terminal tool's approval request, raised in a running Episode's process, to the interface's modal, and return the answer to the command as its result; cut `approval_gateway_wait.py`'s gateway path; with no human (a benchmark run) the configured mode applies as now.

**Sessions.** `openchia_cli/cli_session_mixin.py` (new, resume, exit summary). Make a session a run directory or a folder with its version tree, list them from disk for `/resume`, and drop the session database, undo/retry rewinds, compression and leases.

**Setup and checks.** `openchia_cli/setup.py`, `setup_quick.py`, `setup_summary.py`, `setup_terminal.py`, `doctor.py`, `doctor_*.py`, `status.py`, `config_defaults.py`. Setup sets the model (through the provider picker), `GPAL_TERMINAL` and `GPAL_WORKING_DIRECTORY`; doctor checks that the model answers, the terminal backend runs and where records are, and drops the `doctor_episode_runtime` row (`:26`, `:123`) and the gateway, platform, tool and memory checks; drop the `model_call_recovery` key (`config_defaults.py:35`).

**GPAL surface** (after the library job). `gpal/run.py`, `episode_runtime/folder_runner.py`. Add the designing-Episode entry and the public test-and-attach call; add the parent message to a live run and the tailing reader; each with one or two invariant tests. Point `terminal_command.py:119` (now in `function_library/commands/`, and its copy in `episode_support/`) at the moved process helper.

**Cuts that keep the wrapped tools working.** `gateway/status.py` → `hermes_platform/` (`get_process_start_time`, `_get_process_start_time`, `_pid_exists`, pointed at from `tools/process_registry.py:903,910`); `tools/environments/local_env_policy.py` with `openchia_cli/auth.py` (the credential-variable scrub list gets a data-only home, so scrubbing no longer loads the provider registry; drop the platform-gate scan at `:225`, `:241` and the Buzz check at `:155`); `openchia_cli/config.py` (drop the module-level imports of `personality`, `update_channel`, `steward` and the plugin modules); `openchia_cli/lifecycle.py` (a seam that does nothing with no plugin; cut its lazy imports of `plugins` and `observability`); `tools/terminal_tool_result.py:140`, `tools/process_registry_results.py:90`, `tools/process_registry.py:300,1199`, `tools/terminal_tool_background.py:106,267` (cut the `gateway.session_context` and `gateway.restart` reach-throughs); `agent/delegation_context.py` (move `delegated_child_subprocess_env`, used at `tools/environments/local.py:281,366`, beside the terminal tool); `tools/skill_provenance.py` (cut its import from the file tools if it is skills-only); `pm/workspace.py` (cut its use of `plugins_manifest`). Afterwards a live import of `tools.terminal_tool`, `tools.file_tools` and `tools.web_tools` loads none of `gateway`, `plugins.plugin_loader`, `openchia_cli.plugins`, `openchia_cli.personality` or `openchia_cli.steward`.

**`method_loop/` trims.** `method_loop/binding.py` (keep the JSON freeze/thaw helpers, drop the Builder binding declarations), `__init__.py` (re-export and describe the folder-run backbone only), `communication.py` (reword the docstring), `episode.py` (trim `GoalProposal`, `GoalPreview`, `GoalState`, `EpochMutation`, `ChildEpisodeUnit`, `UnitSource`, `Contribution` once A1 has landed, in its own commit).

**Packaging.** `pyproject.toml` (drop the eight old packages from `[tool.setuptools.packages.find]`, `agent = ["duet_coaching.md"]`, the duplicate `tools` entry, the scripts `hermes`, `hermes-agent` and `hermes-acp`, the `[tool.hermes]` tables and the extras of removed subsystems; name the project `openchia` and describe it as building Episodes on GPAL; then `hermes pm lock` and commit `uv.lock`); the top-level `hermes` and `openchia` launchers; `setup.py`, `setup-hermes.sh`, `setup-hermes.ps1`, `activate`, `activate.ps1`, `cli-config.yaml.example`; `tests/test_packaging_metadata.py:31` (stop importing `episode_runtime.identity.ADMITTED_LOCAL_ROOTS`), `tests/test_project_metadata.py`, `tests/test_packaging_py_modules.py`; `THIRD_PARTY_NOTICES.md` (move the `numeric_control_library/` and preferential attributions to the ported files and to `function_library/yield_estimators/`).

**Documents.** `README.md`, `OPENCHIA_ARCHITECTURE.md`, `AGENTS.md` (section 4); `docs/openchia/episode_communication.md` (section 6); `docs/openchia/accumulation_yield.md` (describe `function_library/yield_estimators/accumulation.py`, drop the controller and Builder-catalogue half); `docs/adr/0003-episode-workflows-are-not-cwl-workflows.md` (restate in folder terms); `docs/openchia/workflow_coding_conversation.md` (retarget to section 2 and rename to `docs/openchia/openchia_interface.md`, restating ADR 0001's rule for human messages); `docs/openchia/refiner_terminal_viewer.md` (fold into the interface page as the record and version panes, then remove); a new `docs/adr/0012-openchia-follows-the-gpal-scheme.md`; the GPAL docstrings in `episode_support/example_lookup.py:3` and both `completion.py` files (after the library job).

## 4. What would still confuse intent after the removals

Done, every item (Status).

- **`README.md`.** Every section describes Duet → Architecture →
  EpisodeBuilder → Run → Refiner, and GPAL is not mentioned at all. Say
  instead: section 1 of this page in short; how to run GPAL (`python -m
  gpal --task-file F --out DIR`); how to start `openchia`, whom the human
  talks with, and its commands; where the folder contract is
  (`docs/openchia/episode_folder.md`). Keep "Lineage and license" (Hermes,
  and the nano-graphrag method loop). Drop the links to
  `duet_owned_episode_design.md` (`:136`) and to the ADRs (`:172`).
- **`OPENCHIA_ARCHITECTURE.md`.** Rewrite it around four parts: the folder
  contract and runner (`method_loop/`); GPAL (`gpal/`, whose
  `episode_support/` is private); the reference library
  (`function_library/`, by type); and the interface (`cli.py` with the
  kept `openchia_cli/` shell, the provider stack, the inspector and the
  editor), where every act is on an Episode. Say that the wrapped terminal,
  file and web tools are the only Hermes code on GPAL's path. Drop the
  links at `:11`, `:12` and `:235`.
- **`AGENTS.md`** (after the library job). In the project tree, the root
  is named `hermes-agent/`, and `numeric_control_library/` is described as
  "credit, rarefaction, continuation, and composition". Replace the tree
  with `gpal/`, `method_loop/` (folder contract, loop, runner),
  `function_library/` (reference shelves), `cli.py` and `openchia_cli/`
  (the `openchia` interface, its providers, and the config the wrapped
  tools read), `providers/`, `tools/` (the wrapped tools), `pm/`,
  `hermes_platform/`, `scripts/` and `tests/`. Add a routing-table row for
  the interface (`docs/openchia/openchia_interface.md`). The
  Episode-communication row stays, pointing at the reworked
  `episode_communication.md`. Do not add rules about how Episodes behave at
  run time.
- **The `openchia` help text, banner and tips** (`openchia_main.py`,
  `duet_banner.py`, `tips.py`, `commands.py`): they say "Duet", `/episode`,
  `/approve`, and the registry still holds the Hermes chat's commands. They
  should say instead: open a folder, talk to its designing Episode, edit,
  save, test, run, watch, resume.
- **Docstrings in GPAL code** (after the library job):
  `episode_support/example_lookup.py:3` cites
  `iterative_episode_refiner_integration.md` §5, so state the idea in place.
  `episode_support/completion.py:46` and
  `function_library/yield_estimators/completion.py:46` name
  `episode_runtime.progress`, which should be `episode_runtime.folder_runner`.
- **`docs/openchia/`**, once trimmed, holds the folder contract, the
  message sources and cases, `episode_communication.md`,
  `accumulation_yield.md`, the interface page and this page. A two-line
  index at the top of `episode_folder.md` (after the library job), or a
  `docs/openchia/README.md`, keeps a reader from looking for the Refiner.
- **`docs/adr/`.** ADR 0012 "OpenChia follows the GPAL scheme" records the
  decision and lists the ADRs removed with the machinery, so the gap in
  numbering explains itself.
- **Hermes words left in kept code.** `hermes_constants.py` (`HERMES_HOME`),
  the `hermes_*` process modules, `scripts/_hermes-python`, and the
  config's profile wording. These are names of kept process basics, not
  concepts an Episode meets; rename them only in their own commits, with
  their tests.
- **Old run records.** Folders under `runs/` from before the library move
  have `yield_estimator.py` files that import `numeric_control_library`.
  They already fail to load today, so `continue_tree` on them is not
  possible either way. `/resume` and `/continue` should say this plainly
  instead of failing on import.

## 5. Order of execution

Carried out through step 6 except the real-conversation test, with the removals
of step 3 made before the shell cut of step 2 had landed, which is why they
took a second pass (Status).

Each step is its own commit and leaves `gpal.run` importable. Check
this with a fresh `.venv/bin/python -B -c "import gpal.run"`, plus
`scripts/run_tests.sh tests/gpal/ tests/method_loop/
tests/function_library/`, after every step. No live run is stopped for any
of it.

0. **Wait for the library job.** Until it ends, do not edit `gpal/`
   (including `episode_support/` and `run.py`), `tests/gpal/`,
   `AGENTS.md`, `docs/openchia/episode_folder.md`,
   `episode_runtime/folder_runner.py`, `episode_runtime/episode_folder_run.py`,
   `tests/method_loop/` or `llm_call_library/__init__.py`. The new
   `function_library/` shelves of step 1 touch no file it has in flight;
   check `git status` before writing them.
1. **Port** (PORT table): each row is one new file with its tests and its
   `library_entries.py` entry, copied from the old source (which no longer
   imports). The rows are independent and may run in parallel.
2. **Cut the interface loose and make the wrapped tools independent**
   (REWORK "Cuts that keep the wrapped tools working", and the first part
   of "Interface shell": `openchia_main.py` stops importing `duet_cli`,
   `refiner_command`, `episode_test_command` and `openchia_cli.main`, and
   `OpenChiaCLIBase` loses the mixins of the D1 and B/C groups). Afterwards
   no kept file imports a module in any REMOVE group; check with a grep of
   every kept file for the removed module names.
3. **Remove** the REMOVE groups, in parallel, each with its tests. A1 goes
   in the same commit as the `pyproject.toml` package list and
   `tests/test_packaging_metadata.py:31`. A2 goes only after step 1.
4. **Documents**: A5's removals, ADR 0012, README, architecture page,
   `accumulation_yield.md`, `THIRD_PARTY_NOTICES.md`, ADR 0003,
   `episode_communication.md`.
5. **After the library job ends:** the GPAL surface group, the GPAL
   docstrings, `AGENTS.md`, and the index line in `episode_folder.md`.
6. **Build the interface:** the REWORK groups "Interface shell" (the rest),
   "Model providers to GPAL's transport", "Permission prompts",
   "Sessions" and "Setup and checks", in parallel where their paths do not
   meet, then the interface page. Then the `method_loop/` trims and the
   packaging group. The test that it is done is a real conversation: a
   human opens a folder, talks to its designing Episode with a real model,
   sees its goes stream and its stop in words, saves an edit, and resumes
   the session after closing the interface.

## 6. Uncommitted files of the user's, judged against the scheme

Done: the eight files marked remove are gone, and `episode_communication.md`
was reworked.

The user's word: "if they do not fit the scheme that cannot stay."

- `docs/adr/0007-build-owns-iterative-finalization.md` (modified): **remove.** It decides how the Builder hands a build to the campaign Refiner; neither exists in the scheme, and its uncommitted edit only points at ADR 0011.
- `docs/adr/0009-implementer-uses-an-existing-coding-agent.md` (modified): **remove.** There is no Implementer: the designing Episode writes and tests folders itself, and GPAL uses no Hermes agent.
- `docs/adr/0011-episodic-refinement-and-materialization-api-authority.md` (untracked): **remove.** It protects a Materialization Spec by host admission and role grants: behaviour set by gates rather than credit, over artifacts the scheme no longer has.
- `docs/openchia/episode_communication.md` (modified): **keep, reworked.** Its opening principle (a parent asks for what its next decision needs, and the child returns that synthesis) is the scheme's own; keep it, restate it over a folder's `messages/`, and cut the Refiner, Builder, Materialization and verification-boundary sections, which hold all of the uncommitted edits.
- `docs/openchia/iterative_episode_refiner_episodes.md` (modified): **remove.** It is the old Refiner's role tree with write grants and host-enforced permissions.
- `iterative_episode_refiner/measure_design_runtime.py` (modified): **remove.** Model-facing operations of the campaign Refiner's Measure role, which the designing Episode's checks and graders replace.
- `iterative_episode_refiner/model_inputs.py` (modified): **remove.** Per-role working-input projections for Refiner Episodes; a folder's `messages/` now say what its model is shown.
- `iterative_episode_refiner/records.py` (modified): **remove.** Immutable campaign records in the Duet store; the run record and version tree replace them.
- `iterative_episode_refiner/runtime_proposals.py` (modified): **remove.** Host admission of role-scoped proposals (grants, authority, inherited constraints): gates on choices, not credit.

## 7. Open questions

None blocks the plan. The earlier ones are answered: the Hermes chat
product goes and the interface borrows its parts (section 2); `ui-tui`,
profiles and session leases go; the old estimators are ported where the
library lacks them (PORT); `clipboard.py` stays with the shell; no
human-judgement grader now.
