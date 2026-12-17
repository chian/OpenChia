# The `openchia` interface

`openchia` is OpenChia's own interface: a conversation in the terminal, the
way Codex or Claude Code is one. The human types, the model works, and both are
seen in one conversation. It differs from those tools, and from the Hermes chat
it borrows parts from, in one way: everything the human and the model do acts
on Episodes, their goal, task, credit, yield estimator and stop, messages,
versions, runs and records. The model the human talks with is always an
Episode at its goes, never a chat assistant, and a turn ends when that
Episode's own yield estimator and stop rule end it, never when the model says
it is done.

The interface is built on GPAL and the runner: GPAL's root Episode and its
designing Episode do the work, `episode_runtime/folder_runner.py` runs it and
writes the record, `function_library/versions/version_tree.py` keeps every
version of a folder, and the `function_library/` shelves are what the human
browses and copies from.

This page replaces the earlier Target Workflow coding conversation and the
Refiner terminal viewer; their parts that still serve are folded in below (the
input that stays open while work runs, the saved human messages, the inspector
panes and their navigation).

## The screen

`openchia` opens the borrowed Hermes shell: an input line with history,
completion and paste, a streaming transcript above it, a status bar under it,
modal prompts over it. Beside the transcript, behind a key, are three panes
over the Episode tree the conversation is about:

- **Folder pane.** The tree: the root, the designing Episode, the built
  Episodes and their children. Each row shows the current version number, who
  made it (`by`), the latest credit, and, when a run exists, the last fit and
  stop reading.
- **Version pane.** The selected folder's version tree. Each version shows its
  number, `by`, `made_from`, what changed, and its evidence (tests, checks,
  grader sheets, real runs). Selecting a version shows its diff against the
  version it was made from. A second tab shows what that Episode's model is
  shown at its next go: for the root, `task_view.as_of_now`; for any other
  Episode, its own `messages/internal_summary.py` on its summary.
- **Record pane.** It follows `record.jsonl`, grouped by Episode and run:
  goes, tool calls, credit (split as that Episode's `credit.py` splits it),
  fits, the stop decision in words, and each child's report as its parent took
  it.

The panes observe. They start no model call, edit nothing, and stop nothing.

## Who the human talks with

Plain words are a message to an Episode, from the seat of that Episode's
parent:

- **With a folder open,** the words go to the designing Episode
  (`gpal/episodic_workflow/root/design_child/`) working on that folder, in the
  form the root sends: what to settle, what it is for, what is asked, what is
  given.
- **With nothing open,** the words are the task of a new run, and they go to
  GPAL's root Episode.
- **While that Episode is running,** the words are a further message from its
  parent. `episode_runtime.folder_runner.send_to_run` records them at once as a
  `message` event of that run, holding `"said"` (the words unchanged), `"by"`
  and `"after_go"`, and `ParentMessages` reads them back for the run. The run
  does not take them yet: showing them to the Episode at its next go, through
  its own `messages/read_from_parent.py`, waits on the change to
  `episode_runtime/episode_folder_run.py` listed at the end of this page. Until
  then they are in the record and nowhere else.

The input stays open while an Episode works. Each line the human sends is saved
at once, as an event in the run it went to; sending a line never interrupts the
go in progress.

**A message carries only what the human typed.** Nothing the interface
generates, no control event, status line, error text or summary, is ever
placed in a message as if the human had written it. Closing the interface,
Ctrl-C, a refused permission prompt or a failed command carries no typed text,
so none of them becomes a message. Whether a line is the human's is known from
where it was made (the input line), never inferred from its text. (This
restates, for Episodes, the rule of the former ADR 0001: an interrupt message
carried only human-typed text.)

What the model does then streams into the conversation as that Episode's goes,
the way a coding assistant's turn streams: the choice it made, each tool call
and its answer, each file it wrote or patched as a diff and the version it was
saved as, each test or check and its result, its credit, its fit, and its
children's reports as it took them. The turn closes with the stop decision in
words, as the Episode's stop rule gave it. There is no other way for it to
close, and no turn timeout. Closing the interface does not stop a run either:
a run is always a separate process of the launch command (`python -m episode_runtime`),
which the conversation follows from its record.

## Commands

One dispatch table, name to handler:

| Command | What it does |
|---|---|
| `/open <folder>`, `/edit <part>` | Open a folder, or a part of it (`goal.py`, `task.py`, `credit.py`, `yield_estimator.py` with its settings, a file in `messages/`, `episode.py`) in the folder workspace or in `$EDITOR`. |
| `/save "<what changed>"` | Save the human's edit as a version with `by="human"`. |
| `/versions`, `/diff [a] [b]`, `/use <n>` | List the tree, compare two versions, check one out. `/use` is also how the human goes back to earlier text. |
| `/test [level]` | Run the folder checks, the prebuilt folder tests (static, scripted) and the graders on the current version, and attach the results to it as evidence (`gpal.run.version_tested`). The level cannot pick a subset yet: every test a change triggers is made. |
| `/design [words]` | Start or continue the designing Episode on the open folder; the words are its message. Plain words do the same. |
| `/run <task-file> [dir]`, `/continue [dir]`, `/watch <dir>` | Start, continue or follow a run in its own process. |
| `/record [episode]` | That Episode's goes, credit, fits, stop and report, filtered from the record. |
| `/library [type]`, `/copy <entry>` | Browse the `function_library/` shelves and copy an entry into the open folder. A copy is an edit, so it becomes a version. |
| `/resume` | Pick up an earlier session: a run directory, or a folder with its version tree. |
| `/model` | Choose the provider and model through the borrowed provider picker. The choice is the run's model transport. |
| `/setup`, `/doctor` | Set the model, `GPAL_TERMINAL` and `GPAL_WORKING_DIRECTORY`, then check that the model answers and the terminal backend runs. |
| `/help` | The commands, and the keys of the panes. |

No command marks an Episode done, stops one, or approves or forbids a choice.
Only each Episode's own yield estimator and stop rule end it.

## How a human edit becomes a version

The designing Episode checks out its best-judged version between goes, so an
edit written straight onto the folder would be lost. Every `/save`, `/copy`
and `/use` therefore goes through `function_library/versions/version_tree.py`:
`save(folder, made_from=<the version being viewed>, said=<the human's line>,
by="human")`, or `check_out(folder, number)`. Earlier text is never lost.

Nothing is taken on trust. `/test`, or the designing Episode's own next check
go, attaches evidence to the human's version (`attach`) exactly as it does for
its own versions. At its next go the designing Episode sees the human's version
in its tree, with `by` shown, and may build on it, compare against it, or move
away from it.

Which run picks up the edit follows the runner's rules:

- **A built folder.** Its content hash changes, so its next commission is a
  fresh run tied to the human's version.
- **The root.** `continue_tree` refuses a changed root. The interface says so
  before saving and offers a new run directory; `continue_from` carries the
  version tree across.

A live run is never stopped to apply an edit.

## Credit and record

The human's say-so is never a gate. A human version earns or loses credit by
what the tests, graders and real runs measure on it, the same as any other
version. The designing Episode earns nothing for a version marked
`by="human"`; it is credited for what it does from that version. Every act is
already recorded: versions carry `by="human"`, `/use` adds a `reached` line to
the version log, and human messages are `message` events in the run they went
to. No grader of the human's own judgement is added now.

## Reading the record in the panes

The record and version panes read what is on disk and nothing else: the run's
`record.jsonl` and the folder's `.versions/` store.

- A record is read as the prefix written so far. A last line cut short by a
  process that is still writing is left for the next read, as `continue_tree`
  drops it.
- Following a live run reads only the lines added since the last read, and
  keeps the selection, the expanded rows and the detail position across reads.
- What a pane shows is what the record holds: a go with no recorded outcome is
  shown as begun, not as failed; a child run with no `report` or `failed` event
  has not ended. A reference to something not on disk is shown as missing,
  never rebuilt.
- A record from before the library move whose folders import
  `numeric_control_library` cannot be loaded or continued. `/resume` and
  `/continue` say so in words instead of failing on import.

| Key | Action |
|---|---|
| Up / Down | Select a row; stop following the live run |
| Right / Left | Expand / collapse, or go to the parent |
| Enter | Open the details of the row; on a reference, follow it |
| Tab | Move between the panes and the input line |
| Space | Show or hide details |
| `n` / `p` | Next / previous detail section |
| `z` / `u` | Focus the selected subtree / the enclosing one |
| `f` | Follow the Episode that is working now |
| `[` / `]` | Previous / next event of the selected run |
| `l` | Back to the live end of the record |
| Backspace | Back from a reference |
| Escape, `q` | Close the panes and return to the conversation |
| `:` | An inspector command: `:runs`, `:run DIR`, `:episode PATH`, `:go N`, `:version N`, `:live`, `:help` |

When standard input is not a terminal, the same projections are printed as a
snapshot, plain or as JSON, so a script or a coding assistant can read them.

## Borrowed Hermes parts, and what each does here

- **The shell** (`cli.py` and the `openchia_cli/cli_*` mixins it keeps):
  input, history, completion, the full-screen prompt_toolkit layout, the status
  bar, streaming display, modal overlays, the external editor, the
  slash-command registry and its completion. The Hermes chat turn and agent
  setup are taken out. One new mixin, `openchia_cli/cli_episode_turn_mixin.py`,
  starts or messages an Episode and streams its goes from the record.
- **The model providers** (`providers/`, the provider plugins,
  `openchia_cli/auth*.py`, `runtime_provider*.py`, `model_switch*.py`, the
  credential pool, and the per-provider wire adapters in `agent/`). What the
  provider stack resolves (endpoint, credential, model, wire format) becomes a
  `ModelTransport` in `llm_call_library/` (`llm_call_library/provider_transport.py`,
  `openchia_cli/runtime_provider_transport.py`), which is what GPAL calls. A
  provider whose wire format is not Responses is reached through its own
  adapter wrapped as a transport (`llm_call_library/adapter_transport.py`).
  The model stays a swappable transport, never a design decision. A run
  started as its own process is given the choice in its environment
  (`gpal_environment()`, never the credential); `gpal/config.py` reading
  `GPAL_MODEL_PROVIDER` from it is still to be added.
- **Permission prompts** (`tools/approval*.py`, `tools/approval_bridge.py`, the
  approval and secret modals, `openchia_cli/approval_mode.py`, `callbacks.py`,
  `secret_prompt.py`). When an Episode's command would run something dangerous
  on the human's own machine (the local terminal backend), the request is
  written into the run's approvals folder (named to the run by
  `OPENCHIA_APPROVALS`), and the interface asks the human. The answer, or a
  refusal, goes back to the Episode as that command's answer, recorded like any
  other, so the Episode's credit, not the prompt, decides what it does next. A
  run no interface follows (a benchmark run) has no human and runs in its
  sandboxed backend with the configured mode.
- **Session handling, as far as resuming needs it**
  (`openchia_cli/cli_session_mixin.py`). A session is a run directory, or a
  folder with its version tree; the conversation's history is the run's record,
  where the human's messages are `message` events. `/resume` lists sessions
  from disk. There is no session database, profile or lease.
- **The inspector shell** (`openchia_cli/inspector/model.py`,
  `navigation.py`, `terminal.py`, `render.py`): snapshots, selection and
  expansion, the terminal layout and refresh, and plain rendering, fed by one
  new provider, `openchia_cli/inspector/gpal_record.py`, that projects a record
  and a version tree.
- **The editor** (`openchia_cli/openchia_episode_editor.py`): the six parts of
  a folder, its version tree and diffs.

Nothing of the Hermes agent turn, its tools catalogue, memory, skills,
delegation, scheduled turns, messaging gateway or second front ends is
borrowed. The prompt_toolkit shell is the one screen.

## What GPAL exposes to the interface

The interface imports `gpal.run`, `episode_runtime.folder_runner` and
`function_library.versions.version_tree`, never
`gpal/episodic_workflow/episode_support/`.

- **`gpal/run.py`.** A task: `run_task`, `run_to_continue`, `recorded_run`,
  `root_message`, `supplies_for`. A design, with the human in the root's seat
  as the designing Episode's parent: `design_message(folder, settle, needs,
  known)` puts the human's words under `given` exactly as written,
  `design_folder` runs `root/design_child/` on that message until its own stop
  rule ends it, and `design_to_continue` continues one that was cut off. A
  version's evidence: `version_tested(folder, number, message, ...)` checks
  the version out under the run directory (the open folder is not touched),
  makes the checks, prebuilt tests and graders the designing Episode makes
  after a change, and attaches what they found to that version.
- **`episode_runtime/folder_runner.py`.** `run_tree`, `continue_tree` and
  `recorded_runs`; `send_to_run` (a further message to a live run, above);
  `ParentMessages` (the further messages the record holds for a run);
  `RecordTail` (the events written since the last read, whole lines only, each
  once); `supplying` (a run's supplies for checks made between runs);
  `event_line` (one readable line for an event).

Still to be added:

1. **A run takes further messages.** Before each go, `episode_runtime/episode_folder_run.py`
   reads `ParentMessages` for its run and, when there are new ones, gives them
   to the Episode's `read_from_parent` (and both of GPAL's `read_from_parent.py`
   files accept that piece). This is the one widening of "One message in, one
   report out" in [`episode_folder.md`](episode_folder.md); a child still has
   no way to ask its parent anything.
2. **A design as its own process:** the designing Episode launched on an open
   folder by the launch command, so the conversation can follow a design as it
   follows a task run.
3. **A level for `/test`:** the table of which test a change triggers has no
   level filter yet.
4. **The run's model from the interface:** `gpal/config.py` `transport_from`
   reading `GPAL_MODEL_PROVIDER`, so a run of a provider that needs a
   credential can start.

## Where this is going (the user's, 2026-12-17; not designed yet, not built)

OpenChia is to be the interface to episodic workflows in general, not to GPAL
alone: any valid Episode folder, GPAL's root or one designed by hand, can be
opened, run and watched in it, and run semi-automated, with a person able to
step in. Nothing of the interface has been used or tried as a whole yet; it is
a placeholder for this.

What is there now: `/run` launches the folder that is open, or GPAL's root when
none is, by the one launch command, and follows its record.

The direction for stepping in: every choice an Episode makes goes out as one
ask, through `ask_model` and the run's one model transport, with the form its
answer must have. A person can take that seat for an ask: see what the Episode
is shown, answer it in its form, or let the model answer. Because it is done at
the transport, no Episode is changed for it, and a folder runs the same with a
person there or without. The pieces it needs: the Episode's path stamped on
`ModelTransportRequest`, a way to choose which asks come to the person (one
Episode, one kind of choice, or all), and who answered kept in the record.

To be thought out before it is built:

- whether the person is asked only where they chose to be, or an Episode can
  also offer them a choice it finds hard. An Episode asks its parent nothing;
  a person at the transport is in the model's seat, not the parent's;
- what a run does while it waits, and what time a person's answer counts as in
  a stop rule that reads time;
- whether what a person chose is credited as the model's choices are.
