# OpenChia architecture

OpenChia builds Episodes, and has four parts: the folder contract and its
runner, GPAL, the reference library, and the interface. Nothing else in
OpenChia is a unit of work. An Episode is a folder; the runner runs a tree of
them; GPAL's Episodes design, test, version and run them; the library holds what
a designer copies from; and the interface lets a human take a parent's seat in
that work.

```text
 human <-> openchia (the interface)
              |  every act is on an Episode
              v
   gpal/  root Episode ---- designing Episode (root/design_child/)
              |                 writes, tests and versions folders
              v
   episode_runtime/  folder contract, runner -> record.jsonl
              |
   method_loop/  the Episode loop, its forms and the Episode type
              |
   function_library/  shelves by type, copied from by a designer
```

## The folder contract and the runner: `episode_runtime/`

An Episode is found by its folder, and its children are folders inside it. The
files and the names each must define are `PARTS` in
`episode_runtime/episode_folder.py`, and nowhere else: `goal.py`, `task.py`,
`credit.py`, `yield_estimator.py`, `messages/` and `episode.py`. The contract,
the message and report forms, what a go is and what a run supplies are in
[`docs/openchia/episode_folder.md`](docs/openchia/episode_folder.md).

- `episode_folder.py` loads a folder privately and says in plain words which
  file is missing what.
- `episode_folder_messages.py` checks a message against the receiver's
  `REQUIRED` and `OFFERS`, and a report against what was asked.
- `episode_folder_run.py` runs one folder: summary, go, credit, fit, and, once
  fitted, the Episode's own `should_stop`, which is the only thing that ends it.
- `folder_runner.py` runs a tree (`run_tree`), continues one that was cut off
  (`continue_tree`), reads a record back (`recorded_runs`), follows one as it
  grows (`RecordTail`), and records a human's further words to a live run
  (`send_to_run`). Every message, tool call, go, credit, fit, stop decision
  and report is a line of `record.jsonl`.
- `episode.py`, `communication.py`, `identities.py` and `runtime.py` are the
  method loop every go runs on.

A child is sent one message when it is commissioned and sends one report at its
end. A parent asks for what its next decision needs, and the child returns
that; see [`docs/openchia/episode_communication.md`](docs/openchia/episode_communication.md).
The only further words a running Episode can be sent are a human's, from a
parent's seat in the interface; they are recorded, and a run does not take
them at its goes yet.

## GPAL: `gpal/`

GPAL (general purpose agentic loop) is the system OpenChia is based on.
`python -m episode_runtime --episodes gpal/episodic_workflow/root ...`, the one launch command, runs its root Episode
(`gpal/episodic_workflow/root/`) on a task until the root's own stop rule ends
it. The root commissions its designing Episode (`root/design_child/`), which
writes or revises one Episode folder, tests it, saves each change as a version,
and runs it. `gpal/run.py` is the entry and calls
`episode_runtime.folder_runner.run_tree`, or `continue_tree` when `DIR` already
holds that task's record. It is also the interface's only door into GPAL: it
runs the designing Episode on a named folder with a human's message
(`design_message`, `design_folder`, `design_to_continue`) and makes and
attaches a version's checks, tests and graders (`version_tested`).
`gpal/config.py` reads the model transport and the run's terminal from the
environment.

`gpal/episodic_workflow/episode_support/` is GPAL's own support: the tools its
Episodes bind by name, the checks of a folder, the graders and the scoring
sheet, the prebuilt folder tests, and the ready stop rules. It is private to
GPAL; nothing outside GPAL imports it.

## The library: `function_library/`

The library is the shared reference a designer copies from, kept by type:

| Shelf | Holds |
|---|---|
| `episodes/` | Example Episode folders, each with a card in `index.json`; the designing Episode finds them through its lookup. |
| `yield_estimators/` | The accumulation and completion formulas, the ready stop rules (`finite_target`, `bounded_quality`, `open_search`), and the paired-incidence, preferential-discovery and value-of-computation estimators. |
| `credit_assignors/` | Credit formulas, among them the volume spanned by several result columns. |
| `commands/`, `file_tools/`, `web_reading/` | Single steps of a go: one command, one file read, write, patch or search, one web search or page read. |
| `model_asking/`, `judging/`, `printed_numbers/`, `statistical_tests/`, `reports/`, `outcome_words/`, `clock/` | Asking the model with a checked form, a stand-in judge, the printed-number check, the statistical tests, reading reports, the four outcome words, the clock. |

A library file is a standalone copy: it imports nothing from `gpal/` or the
old packages, and a helper it needs is in the library too. A built Episode
gets its own copy of what it takes, in `support/` of its folder.

## The interface: `openchia`

The interface is OpenChia's own, conversational the way a coding assistant
is: the human types, the model works, and both are seen in one conversation.
Everything in it acts on Episodes. The model the human talks with is always an
Episode at its goes, and a turn ends when that Episode's yield estimator and
stop rule end it. A run is a separate process of the launch command the conversation
follows; a human edit is saved as a version through
`episode_runtime/version_tree.py`; the library is browsed and copied
from through its shelves.

It is built from Hermes interface parts with the Hermes agent turn taken out
from under them: the prompt_toolkit shell (`cli.py` and the kept
`openchia_cli/` mixins), the model providers (`providers/`, the provider
plugins, the auth and model-switch modules), which resolve to a
`ModelTransport` in `llm_call_library/`, the permission and secret prompts
(a run's command asks through the run's approvals folder,
`tools/approval_bridge.py`, and the answer goes back as the command's result),
and session handling reduced to run directories and version trees. The
inspector (`openchia_cli/inspector/`, fed by `inspector/gpal_record.py`) shows
the folder, version and record panes; one mixin,
`openchia_cli/cli_episode_turn_mixin.py`, starts or messages an Episode and
streams its goes from the record. See
[`docs/openchia/openchia_interface.md`](docs/openchia/openchia_interface.md).

## What of Hermes is on GPAL's path

GPAL uses no Hermes agent and no Hermes concept. The only Hermes code a run
reaches is the wrapped tools: the terminal tool (`tools/terminal_tool.py` and
its environments), the file tools (`tools/file_tools.py` and their
operations), and the web search and page reading, each wrapped by the library
(`function_library/commands/terminal_command.py`,
`function_library/file_tools/file_tools.py`,
`function_library/web_reading/web_reading.py`) and called as one step of a go,
with the process basics they import (`hermes_constants.py`, `utils.py`,
`openchia_cli/config.py` and its helpers, `pm/`, `hermes_platform/`).

The rest of Hermes (its agent loop, gateway, scheduler, state store and old
commands) has been removed, except the few `gateway/` files the wrapped tools
still reach (`session_context.py`, `status.py` and what they import), which go
when those reach-throughs are cut. What was removed, and why, is in
[`docs/openchia/openchia_on_gpal.md`](docs/openchia/openchia_on_gpal.md).

## Decisions

The decision to follow this scheme, and the records it replaced, are in
[ADR 0012](docs/adr/0012-openchia-follows-the-gpal-scheme.md). Why an
Episode tree is not a CWL workflow is in
[ADR 0003](docs/adr/0003-episode-workflows-are-not-cwl-workflows.md).
