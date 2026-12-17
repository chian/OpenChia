# OpenChia

OpenChia builds Episodes. An Episode is a bounded attempt to settle one
question when nobody knows in advance how to settle it: it tries something,
looks at what came back, and adjusts. Each Episode is a folder of its own
parts, and its children are folders inside it:

| Part | File |
|---|---|
| Goal: what is being settled | `goal.py` |
| Task: one go at it | `task.py` (`go(summary, tools, children)`) |
| Credit: what counts as closer | `credit.py` |
| Yield estimator and stop: when another go is not worth it | `yield_estimator.py`, with its tunable `SETTINGS` |
| Messages: what crosses its edge | `messages/` |
| The library tools it binds by name | `episode.py` |

An Episode ends only when its own yield estimator and stop rule end it, never
when a model says it is done and never because a counter ran out. Its behaviour
is changed through its credit, never by a gate that forces or forbids a choice.
The folder contract is in
[`docs/openchia/episode_folder.md`](docs/openchia/episode_folder.md).

## The parts of the repository

- **The folder contract and runner** (`episode_runtime/`, on the loop in `method_loop/`). `episode_folder.py`
  loads a folder and says in plain words what is wrong with one;
  `episode_folder_messages.py` checks a message against what its receiver
  requires and offers, and a report against what was asked;
  `episode_folder_run.py` runs one folder go by go; `folder_runner.py` runs a
  whole tree, writes `record.jsonl` as it goes, and continues a run that was
  cut off.
- **GPAL** (`gpal/`), the general purpose agentic loop OpenChia is based on.
  Its root Episode takes a task; its designing Episode writes and revises
  Episode folders, tests them, keeps every change as a version, and runs them.
  GPAL's support (`gpal/episodic_workflow/episode_support/`) is private to
  GPAL.
- **The library** (`function_library/`), shelves by type that a designer
  copies from: `episodes/` (example Episode folders with their cards),
  `yield_estimators/` (the accumulation and completion formulas, the ready
  stop rules, and the incidence, preferential-discovery and
  value-of-computation estimators), `credit_assignors/`, `commands/`,
  `file_tools/`, `model_asking/`, `judging/`, `reports/`,
  `statistical_tests/`, `printed_numbers/`, `outcome_words/`, `web_reading/`
  and `clock/`. A library file is a standalone copy: it imports nothing from
  `gpal/`.
- **The interface** (`openchia`): a conversation in the terminal, the way a
  coding assistant is one, in which everything the human and the model do acts
  on Episodes (below).

## Run GPAL on a task

```bash
python -m episode_runtime --episodes gpal/episodic_workflow/root \
  --problem F --work DIR --out DIR --model-url URL --model NAME
```

This is the one command that launches any folder of Episodes; GPAL's root is one
such folder, and another is run by naming it after `--episodes`. `F` holds the
task statement, `--work` is the folder the run works in, and `--out` holds the
record, the log and `result.json`. The same command given again takes up a run
that was cut off. `--help` lists the other options.

## The interface

From this checkout:

```bash
source ./activate
openchia
```

`openchia` opens a conversation in the terminal. The model the human talks
with is always an Episode at its goes, never a chat assistant:

- With nothing open, what the human types is the task of a new run, sent to
  GPAL's root Episode.
- With a folder open, it is a message to the designing Episode working on that
  folder, in the form a parent sends.
- While that Episode is running, it is a further message from its parent,
  recorded in the run's record at once. (A run taking such words at its next
  go is still to be built.)

The Episode's goes stream into the conversation: each choice, tool call, file
written as a diff and the version it was saved as, test, credit, fit, and each
child's report. The turn closes with the stop decision in words, as that
Episode's stop rule gave it. A run is always a process of its own,
so closing the interface stops nothing.

| Command | What it does |
|---|---|
| `/open <folder>`, `/edit <part>` | Open a folder, or one of its parts, in the folder workspace or `$EDITOR`. |
| `/save "<what changed>"` | Save the human's edit as a version, `by="human"`. |
| `/versions`, `/diff [a] [b]`, `/use <n>` | List the folder's versions, compare two, check one out. |
| `/test [level]` | Run the folder checks, tests and graders on the current version and attach the results to it. |
| `/design [words]` | Start or continue the designing Episode on the open folder. |
| `/run <task-file> [dir]`, `/continue [dir]`, `/watch <dir>` | Start, continue or follow a run in its own process. |
| `/record [episode]` | One Episode's goes, credit, fits, stop and report, from the record. |
| `/library [type]`, `/copy <entry>` | Browse the library's shelves and copy an entry into the open folder, as a new version. |
| `/resume` | Pick up a run directory or a folder with its versions. |
| `/model`, `/setup`, `/doctor` | Choose the model transport, set the terminal, and check that both work. |

No command marks an Episode done, stops one, or approves or forbids a choice.
`hermes` in this checkout runs only PM (`hermes pm lock`, `hermes pm install`);
it starts no chat. The interface is described in
[`docs/openchia/openchia_interface.md`](docs/openchia/openchia_interface.md),
and the whole layout in [OpenChia architecture](OPENCHIA_ARCHITECTURE.md).

## Lineage and license

OpenChia uses the terminal, file-tool and provider infrastructure originally
developed in [NousResearch/hermes-agent](https://github.com/nousresearch/hermes-agent):
GPAL wraps single Hermes tools as one step of a go, and the interface borrows
Hermes interface parts with the Hermes agent turn taken out. The Episode method
loop derives from nano-graphrag. Attribution and license details are in
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md), [LICENSE](LICENSE), and
[method_loop/LICENSE](method_loop/LICENSE).
