# ADR 0012: OpenChia follows the GPAL scheme

Status: Accepted

## Context

OpenChia grew a pipeline around a human and a conversational model: a Duet that
owned a Workflow Architecture, an approval step that froze it, an
EpisodeBuilder that emitted one Python module per Episode, an isolated Run with
a brokered sandbox, and a campaign Refiner that proposed a successor design.
Each stage had its own store, its own records and its own admission rules.

GPAL (`gpal/`) was built beside it for long benchmark tasks with no human in the
loop, and it settled the same problems more simply. An Episode is a folder of
its own parts (`goal.py`, `task.py`, `credit.py`, `yield_estimator.py`,
`messages/`, `episode.py`); `episode_runtime/folder_runner.py` runs a tree of them
and writes one record; GPAL's root Episode takes a task, and its designing
Episode writes, tests, versions and runs Episode folders. The shared
reference a designer copies from is `function_library/`, by type.

The old pipeline decided for Episodes through gates (approval, host admission,
role grants, write permissions) and held contracts that are now a folder's own
parts. It also kept a Hermes chat product as its front end, with an agent turn
that ends when a model says it is done.

## Decision

OpenChia is based on GPAL and follows its scheme:

- The only unit of work is an Episode, found by its folder. It is ended only
  by its own yield estimator and stop rule, and its behaviour is changed only
  through its credit, never by a gate that forces or forbids a choice.
- The loop lives in `method_loop/`; the folder contract and the runner live in `episode_runtime/`, apart from it. GPAL's
  root and designing Episodes design, test, version and run folders. The
  library `function_library/` holds the shared reference by type; GPAL's
  support is private to GPAL.
- OpenChia's human-facing part is its own conversational interface,
  `openchia`, in which everything the human and the model do acts on
  Episodes, through GPAL's root and designing Episode, the runner, the version
  tree and the library ([`openchia_interface.md`](../openchia/openchia_interface.md)).
  It borrows Hermes interface parts (the shell, the model providers, the
  permission prompts, session handling as far as resuming needs it) but not
  the Hermes chat product or its agent turn.
- GPAL uses no Hermes agent and no Hermes concept. A single Hermes tool may be
  wrapped in the library and called as one step of a go.
- A function of the old code is kept only when the library lacks it and it fits
  the scheme, as a standalone file on its library shelf.

## Superseded records

These records described the machinery this decision removes. They are
superseded by this record and were removed with that machinery, which is why
the numbering has gaps:

| ADR | Title | Why it no longer applies |
|---|---|---|
| 0001 | Interrupt messages carry only human-typed text | The Hermes agent turn's interrupt field is gone. Its rule is kept: a message the human sends an Episode carries only what the human typed ([`openchia_interface.md`](../openchia/openchia_interface.md)). |
| 0002 | Run HTTP requests are host-brokered | There is no isolated Run or host broker. An Episode reaches the network with the command tool or the web-reading tool, and a run's sandbox decides what is reachable. |
| 0004 | Interpret the Episode wiring instead of emitting it | There is no Builder. An Episode is a folder the runner loads. |
| 0005 | Target Workflow execution supports containers and systemd | There is no Target Workflow executor. A run's terminal backend is set by `GPAL_TERMINAL`. |
| 0006 | Support systemd 255 with host-controlled job lifecycle | As 0005. |
| 0007 | OpenChia owns the full build → refine → validate cycle after one start | There is no Builder or campaign Refiner; the designing Episode writes, tests, versions and runs folders. |
| 0008 | Retry silent LLM calls after a successful parallel health probe | The model is a swappable transport; a run's transport reports a model it cannot reach, and the run stops with that error. |
| 0009 | Implementer uses an existing coding agent for codebase work | GPAL uses no Hermes agent and no Hermes concept; a single tool of that code may be wrapped in GPAL's library and called as one step of a go. |
| 0010 | Target Workflow environments follow candidate revisions | There are no candidate revisions; a folder's versions are kept by `episode_runtime/version_tree.py`. |
| 0011 | Episodic refinement and materialization API authority | There is no Materialization Spec, host admission or role grant; behaviour is changed through credit. |

ADR 0003 (Episode workflows are not CWL workflows) stands, restated in the
terms of Episode folders.

## Consequences

- The old packages (`iterative_episode_refiner/`, `episode_builder/`,
  `episode_library/`, `handoff_library/`, `question_table_goal_library/`,
  `episode_runtime/`, `http_call_library/`, `numeric_control_library/`) and the
  Duet and Episode-contract code in `agent/`, `tools/` and `openchia_cli/` are
  removed, with their tests and documents.
- Estimators and credit formulas of the old code that the library lacked are
  ported to `function_library/yield_estimators/` and
  `function_library/credit_assignors/`; the web search and page reading to
  `function_library/web_reading/`.
- The interface is rebuilt on GPAL: what it needs from GPAL that GPAL does not
  yet expose (a designing-Episode entry, a test-and-attach call, a message to a
  live run, a reader of new record lines) is added to `gpal/run.py` and
  `episode_runtime/folder_runner.py`.
- Run records made before the library move, whose folders import
  `numeric_control_library`, can no longer be loaded or continued.
