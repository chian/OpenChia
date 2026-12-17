# Episode folders

> This is the canonical folder contract. Beside it in `docs/openchia/`: what crosses an Episode's edge
> ([`episode_communication.md`](episode_communication.md)) with its sources (`episode_message_*`, `message_edit_cases_*`),
> the library's open-search estimator ([`accumulation_yield.md`](accumulation_yield.md)), the `openchia` interface
> ([`openchia_interface.md`](openchia_interface.md)), and the plan of the move to GPAL ([`openchia_on_gpal.md`](openchia_on_gpal.md)).
> The old Duet, EpisodeBuilder and campaign Refiner are gone ([ADR 0012](../adr/0012-openchia-follows-the-gpal-scheme.md)).

An Episode is a bounded attempt to settle one question when nobody knows in
advance how to settle it. It has to try something, look at what came back, and
adjust. If nothing needs repeating and adjusting, the work is a procedure, not
an Episode.

This document covers what an Episode is, the folder that holds it, what a go is
(including how a parent commissions children), what crosses an Episode's edge,
what a parent receives when a child's run fails, what a run supplies, the tools
(the statistical tests and the clock among them), the checks of a folder, the
graders and the scoring sheet, GPAL's root Episode and its designing Episode,
and how to run a tree, read its record and continue it. It ends with one example
walked through.

## What an Episode is, and why it is not supervised

The common picture of a parent with something under it is a parent that starts
the thing, holds a handle to it, watches it, limits what it may touch and can
stop it. An Episode is not that, and nothing of that picture is in the code.

An Episode is one question with its own measure of progress and its own stop.
Nobody supervises it: its credit and its yield estimator do. It is designed, not
trusted or distrusted. What it can do is what its own files bind from its
own copies of the library's tools, and what it knows is its goal and what its parent's message tells it.
That is all the control there is.

The parts of an Episode:

- **Goal: what is being settled.** It fixes a direction, so any piece of work can
  be judged as toward it or away from it.
- **Task: how this Episode works on the goal.** This is the part that repeats,
  and its form belongs to the Episode. One go at a hands-on task is one step its
  model chooses from what came back (run a command, read, write or change a
  file), carried out by code with a library tool; what came of it is kept for
  the next go, a whole output in a file and, in the summary, where that file is
  and the lines the next choice needs.
- **Credit: what counts as closer.** The Episode's own measure, in the terms of
  its own question, of how much is now established that was not before. Finding
  out that an approach fails counts.
- **Yield estimator and stop: when another go is not worth it.** The estimator
  fits a formula to how credit has been coming in and judges what one more go
  would likely add. The Episode ends itself on its own record of credit, never because a
  model said "done" and never because a counter ran out.
- **Messages: what crosses its edge.** Downward, what the parent needs settled
  and what it will do with what comes back. Upward, what was found, what could
  not be settled and what was missing. To itself, only what its next choice
  needs.

Every Episode owns its parts and can be tuned on its own. Episodes share no
code: each holds its own copy of the library tools it uses, in its own support,
each bound by name. An Episode is found by its folder,
and its children are folders. The same shape holds at every depth.

## One message in, one report out

A child is sent one message when it is commissioned. It works until its own stop
rule ends it, and then it sends one report, once, at its end. It can never ask
its parent anything: there is no channel for a question. After the report that
instance is dead.

The one exception is a human in a parent's seat (the `openchia` interface,
[`openchia_interface.md`](openchia_interface.md)): their further words to a run
that is going on are recorded in its record by
`episode_runtime.folder_runner.send_to_run`. A run does not take them yet; when it
does, they reach the Episode at its next go through its own `read_from_parent`.
No Episode sends a running child a further message.

A report may say what could not be settled and what was missing. That is a
statement in a finished report, not a question. The parent responds only by what
it commissions next. A new commission is a new run with an empty record and no
memory of an earlier run: it starts from its message and finds the working
folder as the work so far has left it. A parent that wants a child to take into
account what an earlier run found says so in the message it sends.

Every Episode acts in the run's working folder. None needs an absolute path to
it, a path in a message is relative to it, and a parent never needs to tell a
child where it is.

A message is

    {"settle": str, "for": str, "asked": [piece names], "given": {piece: value}}

`settle` is what the parent needs settled and `for` is what it will do with what
comes back. `asked` names pieces from the receiver's `OFFERS`, and `given`
carries every piece of the receiver's `REQUIRED`, the pieces its `ACCEPTS` names
(those it knows by name), and anything else the parent has learned that its
question needs, under a name of the parent's own. The four are the message's own
parts: a piece under `given` named `settle` or `for` is another thing, looked
for only inside `given`.

A report is exactly

    {"found": {piece: value}, "not_settled": {piece: why}, "needs": [{"what": str, "why": str}]}

Every asked piece is in `found` or in `not_settled`, and every piece reported is
one the Episode offers. For each asked piece the report says how it came out in
one of four words (`episode_support/outcome_words.py`): under `found`, the found
thing itself, or `nothing_there` when the piece was looked at and holds nothing
for what was asked; under `not_settled`, `not_looked` when it is known of and
was not looked at, or `could_not_look` when the step that would have looked
failed, the word first and then what the failure said. Every way tried that could not be done goes under `needs` too, with what its failure said as the why, even when every asked piece is found: a failure is what the parent chooses its next step by. The four are kept apart
because each calls for a different next choice by whoever reads them.

## The folder

Every Episode, whether fixed in advance or written during a run, is a folder
holding these files. The list of files and the names each must define is
`PARTS` in `episode_runtime/episode_folder.py`, and nowhere else.

| File | Defines | What it supplies |
|---|---|---|
| `goal.py` | `GOAL: str`, `RESULT: str` | What is being settled, and the form of what the Episode comes back with. |
| `task.py` | `async def go(summary, tools, children) -> dict` | One go at the task; it returns the go's outcome (see below). |
| `credit.py` | `MEANING: str`, `def credit(summary) -> float` | How much is established as the Episode stands, as a finite number. `MEANING` says in words what the number measures. |
| `yield_estimator.py` | `FORMULA: str`, `SETTINGS: dict`, `def fit(record, settings) -> dict`, `def should_stop(fit_result, settings) -> bool` | When another go is not worth it. |
| `messages/read_from_parent.py` | `ACCEPTS: dict`, `REQUIRED: tuple`, `def read_from_parent(message) -> dict` | The pieces it knows by name (piece to meaning), which of them are required, and what the Episode takes from a message. A message may give other pieces too. |
| `messages/internal_summary.py` | `def internal_summary(given, outcomes) -> dict` | Where the Episode stands, worked out from what it was given and the outcomes of its goes in order. It holds only what the next choice needs. |
| `messages/final_to_parent.py` | `OFFERS: dict`, `def final_to_parent(summary, asked) -> report` | The pieces it can report (piece to meaning), and the report it builds for the pieces asked. |
| `messages/msg_to_child.py` | `def msg_to_child(child, summary, request) -> message` | Only when the Episode has or builds children. It makes the message sent down to a child, named by `child`. |
| `messages/read_from_child.py` | `def read_from_child(child, report, summary, goes) -> dict` | Only when the Episode has or builds children. It decides what to take from a child's report. `goes` is what `children.goes(name)` gives (see below), for code that traces a number back to a command that printed it. |
| `episode.py` | `TOOLS: dict` | Binds, by name, the tools this Episode's task uses (name to function): its own copies of library functions, in `support/` of its folder. |

A folder's own files may import each other relatively (`from .credit import
credit`). They import nothing of another Episode. A file that is not in `PARTS`
is simply a module of that Episode.

### The yield estimator

`fit(record, settings)` receives one entry per go:

    {"go": int, "credit_before": float, "credit_after": float, "outcome": dict, "seconds": float or None}

`"seconds"` is the real time the go took, the runs of the children it
commissioned included and no pause of a run that was cut off and continued in
it; it is `None` for a go whose record lacks it. So an estimator can read real
time with no pause in it.

`fit` returns a dict with `"fitted"` (a bool), `"expected_next_gain"` and
`"upper"`, and may add more. Once fitted, the last two are finite numbers; before that they
may be `None`. `FORMULA` says in words which formula is fitted, and `SETTINGS`
holds the parameters that can be tuned; the Episode's own `SETTINGS` go to both
functions. `should_stop(fit_result, settings)` is not consulted until `fit` has
returned `fitted: True`, and its `True` is the only thing that ends an Episode.

An estimator fits a formula to how credit has been coming in. It never counts
goes. The library holds one for each kind of job:
`completion.py` for a job with a finite target, and `accumulation.py` for an
open search (GPAL's own copies in its support folder, the library's in
`function_library/yield_estimators/`). A built Episode
need not write its own: `stop_rules.py` (under Tools) gives three ready rules
made of them; the Episode copies it into its own support with the modules it
imports, and its `yield_estimator.py` is then the few lines that bind one from
that copy.

A go that brings nothing is a zero, however it came to nothing: an answer that
could not be used, a request refused, a run that could not start. Every go is
registered with the credit it added, so an Episode whose own work has stopped paying is shown that, and for
how long. GPAL's two Episodes do this, and so do the ready stop rules. The
designing Episode observes its writes, patches, checks, reads, searches,
lookups, tries and replays, each at the real time it ended; a
go whose model answer could not be used is left out. The root registers every go that made a choice; a go whose request was
refused before it reached the model, whose choice could not be used, or whose
view was too long to send names no choice and is left out, only its time and
what it spent read.

Behaviour is changed through credit. What an Episode's credit pays for is what
its goes are pulled toward; no rule in it forces or forbids a choice, and no
order of choices is imposed.

## What a go is

`go(summary, tools, children)` returns one dict, the go's outcome. A go is
either the Episode's own work with its bound tools, or the commissioning of
children. It is never both mixed by a task that holds a running child, because
there is no running child for a task to hold.

**Own work.** The go uses its tools (`await tools["run_command"](command)`)
and returns what came of it. `"nothing_done": True` in the outcome says the go
did nothing; it does not end the Episode.

**Commissioning.** The go returns a dict with the key `"commission"`:

    {"commission": [{"child": "child", "request": {...}}, ...]}

There may be one entry or several; several are run at once. The system then does
the rest, as part of that same go. For each entry it makes the message with
`msg_to_child(child, summary, request)`, checks it against what the child
requires and offers, runs the child Episode to its own stop, checks its report, and reads it
with `read_from_child(child, report, summary, goes)`. The child's whole run is
one go of its parent. Nothing is left running when the go ends, and the task
holds no handle to anything, so there is nothing to wait for, cancel or stop.

The go's recorded outcome is the returned dict without `"commission"`, plus

    "commissioned": [{"child", "request", "taken": <what read_from_child took>}
                     or {"child", "request", "failed": <plain words>}]

in the order of the commission.

A commission entry may also bound its run: `"seconds"`, a number above 0,
the time given to it, `"goes"`, a whole number from 1, the goes given to it,
or both. It is the only way a run is ended from outside the Episode, and only
the designing Episode's try uses it, as a failsafe it sets itself (below). The
runner ends such a run between its goes once either bound is reached (a go in
progress finishes, and the first go is always made), unless its own stop rule
ends it first. Its `final_to_parent` is still called on its summary as it
stands; its `report` event says `"ended_by": "time_given"` or
`"goes_given"`, with what was given and what was taken (`seconds_given` and
`seconds_taken`, `goes_given` and `goes_taken`, for each bound it carried);
and its entry under `"commissioned"` says the same `"ended_by"`. Nothing gives
a run a bound its commission does not carry: a commission with neither runs
the child until its own stop rule ends it, and how long that is is set by that
rule's parameters, its `SETTINGS`, which the folder's
`yield_estimator_settings.json` may replace. A resumed run counts the seconds
and the goes the record holds for it as already taken.

**What `children` is.** `children` is information only:

- `children.names()` lists the child Episodes there are: the folders inside the
  Episode's own folder and inside `children.folder`, read again before every go,
  so a folder written during the run is found at once.
- `children.folder` is the directory where this Episode may write new child
  Episode folders during this run. Each run of an Episode that builds children
  gets a folder of its own, so a new run does not see what an earlier run left.
- `children.goes(name)` gives the last run of that child that has ended,
  whether it reported or failed, and gives the same answer after a run has been
  continued. It is a list with one entry per go, in order:

      {"go": n, "outcome": {...},
       "calls": [{"call": k, "tool": name, "library": "module.qualname" or None,
                  "arguments": {...}, "returned": value}]}

  A call that raised has `"raised": "Type: words"` in place of `"returned"`,
  and beside it `"rejected"`, the text a check refused, when what was raised
  carries it (a model's answer its Episode's check refused, as `Rejection`
  carries what the model gave).
  `n` and `k` count from 1, as the record does; goes, calls, commands and runs
  are all counted from 1. `library` says where the tool comes from: `module.qualname`
  only when looking that name up (the module in `sys.modules`, then the qualified
  name inside it) gives back the very same object as the bound function (after
  taking a `functools.partial`'s `func`); otherwise `None`
  (`episode_runtime.episode_folder_run.library_name`). A function written in
  the folder is the folder's own whatever name it is given, by `functools.wraps`
  or by setting `__module__` and `__qualname__`, so a built Episode's own copy of
  a library function, in `support/` of its folder, is recorded with `None`.
  GPAL's checks and readings know a tool by its key, its module's last name and
  its own name (`terminal_command.run_command`), wherever the copy stands
  (`episode_support/library_copies.py`); the scripted goes record a copy in
  support as `support.<module>.<name>`.

It has no way to run, start, wait for, stop or reach a child.

**After the go.** Credit is read on the summary that now includes the go, the
record entry is appended, the estimator is fitted and, once fitted, the stop rule
is applied. This happens after the whole go, commissioned children included.

## When a child's run fails

A child whose run fails by its own doing is over, and what came of that run is
that it failed. That is: its folder does not load; the message it was sent
lacks a piece it requires or asks for one it does not offer (`MessageRefused`); the report it sent does not fit what
was asked and offered (`ReportRefused`); its report, or a go of it with what its
tools returned, is nested more than 200 levels deep, too deep for the system to
copy when it is handed to the parent (refused the same way, a fixed bound so a
continued run judges it as the first did); one of its parts answers in a form a
run cannot take, such as a credit that is not a finite number; or one of its
files raises while it runs.

The parent does not stop. Its go's outcome holds, for that child,

    {"child": ..., "request": ..., "failed": "<plain words>"}

where the words name the Episode, the file where it is known, and what was seen,
for example "The run of root/copier failed in messages/final_to_parent.py: its
report was refused: The report has parts that are not part of a report:
account." Nothing is taken from that child. The parent's next summary sees the
failure and its next go commissions what it chooses. The goes that run made
before it failed are still in `children.goes(name)`.

A tool called with values it cannot take is the calling Episode's own doing
too: a call that does not fit the tool's arguments, or a `ValueError` or
`TypeError` the tool raises (a refused model answer, `Rejection`, is a
`ValueError`, and so is `RequestRefused`, a request the model service refuses
as wrong in itself). A task that catches the rejection turns it into a go that
did nothing; one that does not fails its run.

A system failure is not turned into this. Anything else a tool raises, such as
`ModelUnavailable` when the model cannot be reached, is a failure of what the
run is supplied: the whole run stops and the error is raised to the caller.

## What the system does around the files

The system finds an Episode and its children by folder and loads each folder's
files privately. It says in plain words which file is missing what, and which
function does not take the arguments the contract gives it, because the system
calls it that way. It drives the goes, and ends an Episode only when that
Episode's own stop rule says so. It checks a message against what the receiver
requires and offers and a report against what was asked and offered, and delivers both
unchanged. It records, as events, every message, go, tool call (once when it is
made and once when it returns, so an interrupted go shows what it had already
done), commission, child failure, credit, fit, stop decision and report.

The code that finds, loads and runs a folder lives in `episode_runtime`, the runner package, apart from the method loop (`method_loop`), and runs on it: each go is a `Leaf`
of an ordinary method-loop `Episode`, and the Episode folder's own `fit` and
`should_stop` are its controller.

### Loading: `episode_runtime/episode_folder.py`

- `PARTS` is the list of files and the names each defines.
- `problems(path)` returns plain sentences, each naming the file and what is
  wrong: a missing file, a name it does not define, a name of the wrong kind, a
  file that fails to import, a `REQUIRED` piece that `ACCEPTS` does not list, or
  a function that does not take the arguments the contract gives it. When
  `TOOLS` is not a dict of name to function, the sentence names each entry that
  is not a function and what it is; for a module it says so and that the function
  is imported from inside it, for example: TOOLS["run_command"] is the module
  terminal_command, not a function; import the function from it.
  `problems` releases what it loaded.
- `release(folder)` removes that load's private modules, so a long run does not
  pile them up. `loaded(path)` is a context manager that yields a loaded folder
  and releases it; code that only inspects a folder uses it or `problems`.
  `run_episode` releases a child's load when its run has ended.
- `content_hash(path)` is the hash of the folder's own files, not those of child
  Episode folders inside it. A run records it in its first event, as `"folder"`.
- `load(path)` returns an `EpisodeFolder(name, path, parts)`, where `parts` maps
  each part name to its loaded module. When the folder has problems, `load`
  raises `EpisodeFolderError`, whose `.problems` holds those sentences.
- `children_in(directory)` loads the Episode folders directly inside a directory
  and returns them by name; `folder_paths_in(directory)` gives their paths.
- `msg_to_child.py` and `read_from_child.py` are required for the folder to
  load only when it holds child folders. An Episode that builds its children
  during a run needs them too: a go that commissions a child without them fails
  as that Episode's own doing.

### Messages: `episode_runtime/episode_folder_messages.py`

`message_problems(folder, message)` checks a message against the receiver's
`REQUIRED` and, for `asked`, its `OFFERS`. A piece `ACCEPTS` does not name is
taken: `ACCEPTS` names the pieces the receiver knows by name, and a parent
passes whatever else it has learned under names of its own, for the receiver's
`read_from_parent` to keep. A required piece missing is said to be required
under `"given"`, with what `"given"` held; when it has
the name of one of the message's own parts (`settle`, `for`, `asked`, `given`)
the sentence says that part is another thing. A real folder required `"settle"`
and `"for"` under `"given"` and every run of it was refused with "'settle' is
required by model_builder and is not given"; the sentence is now "'settle' is
required by model_builder as a piece under 'given', and 'given' holds needs,
situation. The message's own part 'settle' is another thing: it stands beside
'given', and a piece of that name is looked for only inside 'given'." `report_problems(folder,
asked, report)` checks a report against what was asked and offered. Both return a
list of sentences; an empty list means the message or report is well formed.
`MessageRefused` and `ReportRefused` are what a run raises for a message or
report that is not.

### Running: `episode_runtime/episode_folder_run.py`

    result = await run_episode(folder, message, *, supplies, work_dir,
                               on_event=None, recorded=())

`run_episode` checks the message and reads it with `read_from_parent`. Then it
repeats: compute `summary = internal_summary(given, outcomes)`; call `go`; read
credit, append the record entry, fit, and, once fitted, apply `should_stop`. When
`should_stop` returns `True` it builds `final_to_parent(summary, asked)`, checks
it and returns

    {"report": report, "credit": <last credit_after>, "goes": <number of goes>, "ended_by": "yield_stop"}

`recorded` holds what an interrupted record already has, so that a continued tree
makes no finished go again and no call that came back twice; `continue_tree`
passes it. It is how a tree resumes, never a way to bring back a child that has
ended.

`supplied(name)` returns what the run in progress was supplied under that name.

Every `tool_call` event carries `"library"`, as in `children.goes`. A callable
among a call's arguments is recorded by its qualified name, so a recorded call
reads the same in every process.

## What a run supplies

Supplies belong to the run, not to any Episode, and every Episode of the run
gets the same ones:

- `"model_transport"`: how the model is reached.
- `"terminal"`: the run's one working folder and backend, `{"backend", "cwd",
  ...}`. Every Episode that acts on files or runs commands does so there.
- `"state_dir"`: where the run keeps its state.
- `"settings"`: the run's settings. Two of them are properties of the model, which
  can take only so much in one request: `"shown_text_chars"`
  (`GPAL_SHOWN_TEXT_CHARS`), the longest single text a model is shown, cut to its
  first and last parts; and `"whole_view_chars"` (`GPAL_WHOLE_VIEW_CHARS`), the
  longest whole view the root is shown in one ask. The record keeps everything
  whole.

`supplied(name)` copies dicts, lists, tuples, sets and bytearrays at every level
and hands out, as it is, only a value that is not plain data, so nothing plain is shared between
Episodes, whatever sits beside it. Nothing is supplied per Episode: a child is not given
a narrower set than its parent or a wider one, and what it can do is what its own
`TOOLS` bind.

## Tools

Tools are library functions that an Episode binds in `TOOLS`: a built Episode
binds its own copies of them, an example Episode of the library the library's
own, and GPAL's own Episodes GPAL's support. A go calls every
tool the same way, `await tools["name"](...)`, whether the function bound under
that name is a plain one or an async one. They return JSON values (most a dict)
and reach the run's supplies through `supplied(name)`.

The tools below are GPAL's reusable ones. GPAL's own copies live in its support
folder, `gpal/episodic_workflow/episode_support/`, one file each, private to
GPAL; code that only one Episode uses stays in that Episode's own folder. The
library, `function_library/` at the root of the repository, holds a standalone
copy of each shared function and the example Episodes, kept by type
(`episodes/`, `yield_estimators/`, `credit_assignors/`, `commands/`,
`file_tools/`, `model_asking/`, `printed_numbers/`, `statistical_tests/`,
`judging/`, `outcome_words/`, `clock/`, `reports/`, `versions/`,
`web_reading/`), for lookup reference and inspiration; it imports nothing from
`gpal/`. The library also holds functions GPAL's own Episodes do not bind and
its support has no copy of: the column-volume credit
(`credit_assignors/column_volume.py`), the paired-incidence,
preferential-discovery and value-of-computation estimators
(`yield_estimators/`), and one web search or page read
(`web_reading/web_reading.py`).

GPAL's support is private to GPAL and is no part of the library or of the
lookup. When the designing Episode builds an Episode it copies what it needs
from the library (its `copy` step, `library_copies.copy_from_library`): a
shared function's module goes into that Episode's own support,
`support/<module>.py` in its folder, an example Episode's file becomes the same
file of the folder, and a credit function kept by type becomes `credit.py`.
Every library module a copied file imports is copied into the support with it,
and each import of the library is written as one of that support
(`from .support.terminal_command import run_command` in `episode.py`,
`from ..support.outcome_words import FOUND` in a file of `messages/`,
`from .terminal_command import acting_in` inside the support), so the built
Episode imports nothing of the library or of GPAL and loads on its own as the
runner loads a folder, privately. A file the folder already holds is kept as it
is, since its copy may have been changed on purpose.

**The single command: `terminal_command.py`.** `run_command(command)` runs one
exact command in the working folder and returns `{"command", "exit_code", "output"}`.
It loads the wrapped terminal tool's modules only inside the call and, when
`HERMES_HOME` is unset, first sets it to a folder under `state_dir`, so it
writes only inside the run's `"state_dir"`. When the command returns, what it
started through the terminal's own background option has ended too, so a
command waits for what it starts; a process the command detaches itself
(`screen`, `tmux`, a program that forks away) is not ended.

**The file tools: `file_tools.py`.** One step each on one file, with no model,
acting in the run's working folder (a path is taken from there unless it is
absolute) and answering with a small dict:

    await read_file(path, first_line=1, lines=400)
    # {"path", "found", "text": "<number>|<line>" lines, "first_line", "lines_in_file", "cut", "error"}
    await write_file(path, text)          # {"path", "written", "error", "tested"}: the whole file
    await patch_file(path, old, new)      # {"path", "changed", "diff", "error", "tested"}: exact text replaced
    await search_files(pattern, path=".", name=None, most=50)
    # {"pattern", "matches": [{"path", "line", "text"}], "count", "error"}

They wrap the editing tools of the Hermes code this repository grew from, as
`run_command` wraps its terminal tool. That code refuses to overwrite a file the
same agent conversation has not read whole; here each call is a task of its own
with no conversation, and the Episode that writes has been shown what it
overwrites by its own summary, so that guard is switched off for the process.
A write or a patch of a Python file answers with `"tested"`, the static reading
of that one file as the edit left it (`episode_folder_static.static_reading_of_file`:
whether it compiles, the names nothing defines, the imports not found); None
when nothing was written or the file is no Python file. So an Episode that edits
a file learns in the same go where it is broken.
Nothing a file tool returns is a command of the run. A long file is read in
parts; what a go keeps of one is where it is and the lines its next choice needs.

**Asking the model: `model_asking.py`.** `await
ask_model(role, instructions, text, admit, form)` asks the run's model once and
returns the admitted value, or raises `Rejection(code, where, detail, rejected)`
that carries what the model gave. There is no asking again inside it.

`form` is the JSON schema of one answer, as a dict. It holds the keys every
reply has, in the order a reply opens with them, and a piece that one choice
needs is required by the `anyOf` branch that choice falls in, so the model
service is told of it (as the root's own `CHOICE_SCHEMA` does). For a choice
among "look", "write" and "check", where a write needs its path and its text:

    {"type": "object",
     "properties": {"choice": {"type": "string", "enum": ["look", "write", "check"]}},
     "required": ["choice"],
     "anyOf": [{"properties": {"choice": {"enum": ["write"]},
                               "path": {"type": "string"}, "text": {"type": "string"}},
                "required": ["path", "text"]},
               {"properties": {"choice": {"enum": ["look", "check"]}}}]}

It goes to the model service with the question. A form that leaves such a piece
out lets the service answer that choice without it, and `admit` then refuses
every such answer the form allows: in every one of seven recorded built folders
the task's own check needed the command or the path its form never asked for.

`form_and_check(description, then=None)` makes the form and its `admit`
together from one description, so the two cannot disagree. The description is a
plain dict: `"requires"` and `"may"` name the pieces every answer gives or may
give, each with its kind (`"text"`, `"number"`, `"whole number"`, `"yes or no"`,
`"list"`, `"object"`, or a list of the words the piece is one of, which makes
the piece text that is one of them, and the form lists those very words), and `"choices"` names each step with the pieces it
`"requires"` and `"may"` give (`"choice"` names the piece that holds the step,
`"choice"` when left out). The form above is
`form_and_check({"choices": {"look": {}, "write": {"requires": {"path": "text",
"text": "text"}}, "check": {}}})`, with one branch per step. `admit` returns the step, its pieces and the optional ones given,
leaving out pieces not named for that step, or raises `Rejection` at the first
thing wrong (not an object, an unknown step, a required piece missing or empty
text, a piece of the wrong kind). `then`, the Episode's own further check, is
called with the admitted answer for a rule no kind says. GPAL's own Episodes
still write theirs by hand; the designing Episode is told to use this.

The form need not forbid further keys: `admit(value)` still decides what is
admitted. As `form`, `None` or anything else that is not a dict or other
mapping raises `TypeError`. A form is written as an object at its top, which
every Responses service takes, where some refuse a list there: an answer that is
a list goes under one key. The root Episode's question to the task statement
does this: its form, `READ_TASK_SCHEMA`, is an object holding three lists,
`"judged_on"`, `"limits"` and `"truths"`.

A request the service refuses as wrong in itself (it answers 400, 413 or 422),
such as one whose form has an `"enum"` that is not a list, or whose instructions
and text are together longer than the model reads, makes `ask_model` raise
`RequestRefused` with what the service said. It is a `ValueError`, so it is the
asking Episode's own doing: that Episode's run fails, its parent is told why in
its outcome, and the rest of the run goes on. `ModelUnavailable`, when the model
cannot be reached, is a failure of what the run is supplied and stops the whole
run.

An object in a form that does not say whether it may hold further keys is sent
saying that it may (`"additionalProperties": true`), which is what JSON Schema
means by saying nothing. A live service read the silence as "no further keys":
sent a form of this shape, two models ended every reply after its first keys,
without the command or the measures the choice needed, eighteen times in
eighteen; sent with
`"additionalProperties": true`, all eighteen replies were whole.

The form is sent because asking only for "a JSON object" does not say which
object. Asked that way, a model that opens every reply with a sentence about what
it will do next made that sentence the object, `{"name": "status", "text": ...}`,
and its reply ended there with no choice in it. Asked the same recorded
questions with the form, every reply of two models opened with the keys the form
names.

A task that meets a rejection turns it into a go that did nothing:

    {"nothing_done": True, "rejected": {"gave": ..., "why": ...}}

so the next go shows the model what was refused and why, and the Episode's own
estimator sees the go.

**The printed-number check: `printed_numbers.py`.** A number counts only where a
library terminal tool printed it: `TERMINAL_TOOLS` names `run_command`. What an
Episode's own function returned is not a command of the run,
whatever the tool is called.

A number shown on an output line was written in the command, not worked out by
it, when either of two things holds, and `where_printed` names which:

- `line_in_command_text`: the line, with the space around it removed, stands
  whole in the command's own text, not inside a longer word or number: an echo
  or a print of fixed words, as `echo "count: 2"`;
- `long_number_in_command_text`: the number as the line writes it has three or
  more digits (`LONG`) and the command's own text holds it written the same
  way, as a script that holds 0.142 and prints 0.142.

Otherwise the command printed it. A one- or two-digit number turns up in the
text of nearly any real script (an index, a rounding, a parameter), so its
standing there shows nothing: a script that counts the values above 2.0 and
prints `count above 2.0: 2` worked that 2 out, wherever else a 2 stands in it.
The writing still matters: a command whose text holds 200.0 and that prints 200
printed it. A line that is nothing but the number stands whole in any text that
holds that number on its own, so a count is best printed with words beside it.
Every line a command printed is looked at, so a number counts when any one line
shows it worked out. Every reason a number does not count is one sentence that
names which way it was written there, or that nothing printed it, and ends with
what would count.

- `commands_of(go_entry)` gives the commands that go ran through those tools, in
  order, each `{"command", "exit_code", "output"}`. It never raises.
- `printed_by(value, goes, go, command=None)` answers for one go (counted from
  1). With a `command`, the k-th of `commands_of` that go, it answers for that
  command: the first of its lines that shows the number worked out. With none,
  it looks through the commands that go ran and takes the last one that printed
  the number so. It gives
  `{"printed": True, "line", "command_number", "command", "exit_code"}` or
  `{"printed": False, "why": ...}`, `command_number` counted from 1 in both; the
  `why` says how many commands the go ran and that none printed the number, or
  which printed it only where it was written there and in which of the two
  ways. It never raises. It reads a go of the record, which a parent no longer
  does for a child's report: that carries its own `shown_by`.
- `printed_in(value, command, called, then)` answers for one command:
  `{"printed": True, "line"}`, or `{"printed": False, "why"}`, one sentence
  naming the command as `called` and ending with `then`, what would count.
  `printed_by` and the root's enter both answer through it.
- `where_printed(value, commands)` gives every output line of a plain list of
  commands that shows `value`, each `{"command", "line",
  "line_in_command_text", "long_number_in_command_text",
  "written_in_command"}`, the last true when either of the two before it is.
- `traced(value, goes)` gives the first spot in `goes` where a command printed
  `value` worked out.
- `numbers_in(value)` lists every number inside a JSON value, with its path.
- `row_forms(value)` finds, anywhere inside a report or any JSON value, every
  object written in row form: a dict holding the keys `"measure"`, `"value"` and
  `"go"`; `"command"` may be given and need not be. Each comes back as
  `{"measure", "value", "go", "command", "at"}`, `command` as given or `None`, `at`
  being its path of keys and indexes, in the order found. It never raises. A parent's `read_from_child` finds the row forms of a
  report with it and judges each itself: a measure it has named, a whole number
  from 1 for the go, and a `"shown_by"` whose line `printed_in` finds holds the
  number worked out.

A number matches at the precision it was written: 0.5 is shown by "0.5" and
"0.50", not by "0.51". The terminal cuts long output and puts a notice in it; a
number inside that notice is not printed, and when the output was cut and the
number is not found, `why` says so.

What an Episode expects from a step is not a row. It is written as a plain number
in the report (`{"expected_accuracy": 0.71}`) and listed as written; row form is
only for a value a command of the run printed.

**What a parent takes from a report: `report_reading.py`.** A parent that
builds a child says what it needs back as a list of needs, each `{"name",
"what", "for"}`, and `"measure"` when the need is a task score for one of the
parent's measures. `"what"` is the thing wanted and `"for"` what the parent will
do with it. Any other part a model gives a need (a `"form"`, say) is no reason
to refuse it, and is not kept. Names are unique and usable as keys, and none is
a part of every message. The built folder offers one piece per need under the
need's name; its report holds each asked piece in `"found"` or says under
`"not_settled"` why not, which the runner's own `report_problems` checks. One
code serves the parent that reads a real report and the check that tries a
folder before it runs, so the two cannot drift:

- `need_problems(needs, measures)` says why a list of needs cannot be used, one
  sentence each: not a non-empty list of objects with text for name, what and
  for, a name that is not usable or is taken, or a `"measure"` that names no
  measure of the parent's; the root's admit of a design calls it, and
  `admitted_needs` keeps each need's own parts.
- `code_given(needs, situation, measures, subject, conditions)` and
  `asked_of(needs, asked)` are what code adds to the message of every run of a
  built Episode: under `"given"` the needs as `"needs"`, when it was built
  around items of the situation those as `"situation"`, when it was built for
  measures those as `"measures"`, each `{"name", "meaning"}`, and the subject as
  `"subject"` and the conditions as `"conditions"` whenever the parent holds
  any, each key only when its list is not empty; and `"asked"`, every need by
  name unless the request names the pieces itself.
- `read_report(child, report, measures, run)` sorts every number of what was
  found into task scores (`"rows"`) and numbers only written (`"written"`), as
  the root's `read_from_child` described below does. One measurement is counted
  once: a single measurement beside a sheet of a test of several measurements,
  for the same measure, run, go and command, whose value is the sheet's to the
  digits the single one was written with (within one unit of its last written
  digit), is the same task score; the more certain is taken and the other is
  listed as written with `"counted_once"` and the reason. On a real report a
  child gave the mean of its five folds, 0.428155, beside the
  `scores_over_splits` sheet of the same folds, whose value is
  0.42815440000000005: the sheet is taken and the single is not.
- `needs_answered(needs, found)` names the needs a report answers: each whose
  piece is in `"found"`, and for a need of a measure, whose piece holds a row form
  or a sheet row for that measure. No command is looked at.

**The statistical tests: `statistical_tests.py`.** A statistical test is a
thinking tool an Episode chooses. Each test has its own grader, the function of
the same name, which takes that test's own measurements (numbers a command of
the run printed) and fills that test's sheet. Uncertainty is measured in a
different way by each test, so no one rule reads every test's output: each
grader fills its own sheet, and a scoring sheet combines sheets afterwards.

- `scores_over_splits(scores, level=0.95)`: the scores of one model on several
  different hold-out parts. The value is their mean; the range is the standard
  error of the mean times Student's t quantile. Fewer than two scores give no
  range.
- `count_out_of(count, tried, level=0.95)`: a count out of a number tried, such
  as files that pass among files run. The value is the share; the range is the
  Wilson score range.
- `single_measurement(value)`: one number. It has no range, since one number
  has nothing to measure its uncertainty from.
- `average_of_repeats(values, level=0.95)`: what a procedure with randomness
  gives on average, from several independent runs of it (a model trained with
  different seeds, a stochastic simulation run again). The value is the mean;
  the range is of that average, the standard error of the mean times Student's
  t quantile, and closes in as runs are added. It fits when what is said is
  about the procedure.
- `one_more_run(values, level=0.95)`: what one further run of the same
  procedure is expected to give. The value is the mean; the range is of a
  single run, the spread of the runs times the square root of one plus one over
  their number, times Student's t quantile. It does not close in as runs are
  added: it settles at the spread of the runs. It fits when what is said is
  about one thing made once, such as the single model that will be handed in;
  read through the average, what is said of it would look surer than it is.

The two tests of repeats take the same runs and answer different questions, and
each sheet's `measured` holds both ranges. They differ from
`scores_over_splits` in what they take for granted, not in the arithmetic of
the average: hold-out parts of one data set share the cases a model was fitted
on, so scores over them are not independent, while each run has randomness of
its own. Their assumptions say that the runs are of the same thing, that each
is independent, and that none was picked for what it gave. Runs that are all
the same give a range of no size, and the sheet then says that this usually
means the same seed was used again.

Every sheet holds the same keys: `test`, `measured`, `value`, `lower`, `upper`,
`level`, `measured_by`, `missing`, `parameters` and `assumptions`. `value` is
None when there is nothing to give one from; `lower`, `upper` and `level` are
None when the test has nothing to measure its uncertainty from, and `missing`
then says why. A measurement a grader cannot take (a count above the number
tried, a score that is not a finite number) raises `ValueError`. `TESTS` maps
each test's name to its grader, the names of the measurements it takes, in
order, and its own reading of its sheet as certainty for a measure's scale.

For example, five hold-out splits that scored 0.21, 0.18, 0.24, 0.20 and 0.23
give `scores_over_splits` a sheet with value 0.212 and a range from 0.182 to
0.242; 6 files passing out of 20 run give `count_out_of` the value 0.3 and a
range from 0.145 to 0.519. Five runs that gave 0.21, 0.19, 0.22, 0.20 and 0.23
give `average_of_repeats` the value 0.21 and a range from 0.190 to 0.230, and
give `one_more_run` the same value and a range from 0.162 to 0.258.

**The library describing itself: `library_entries.py`.** The root's words name
each test of the library with the names of its measurements, in order, worked
out from the library's table of tests, so the names an entry must use are always
in front of it. What each test is for and when it fits is not written into
anyone's instructions, and an Episode does not go looking for it: code puts a
test's entry in front of it on the goes where it can use it and leaves it out on
the others. Each test has one entry, saying what it
is for, when it fits as against the ones that look like it, the form it is
entered through, one example, and the condition under which it is shown. The
condition reads plain facts about what the Episode holds, worked out by that
Episode's own code (`FACTS` names them), and never anything read from what a
command printed: `"last_enter_singles"`, for each measure to which the last go,
an enter, added a single measurement, how many single measurements the measure
now holds; `"last_report_unused"`, for a last go that was a run whose report held
numbers standing together in one list (two or more) that were not taken, the
child and how many; `"share_measures"`, the measures whose without_work and target
both lie from 0 to 1; and `"used"`, the tests already entered through.
`relevant(facts)` gives the entries to show, each with why it is shown now, and
leaves out a test the Episode has already used. Adding a test to
`statistical_tests.py` with its entry is all it takes: the root can enter
through it, its measurements are named in the root's words by code, and it is
shown when it fits; nobody's instructions are edited by hand. The
root's view works the facts out in `task_view.library_facts` and shows the
entries under `"library"` when there are any. For the designing Episode,
`FOR_DESIGN` holds one entry, the ready stop rules (below), whose condition
reads the text of the folder's `yield_estimator.py` (`DESIGN_FACTS`):
`relevant_to_design(facts)` gives it while the folder has no stop rule yet or
one of its own, and the designing Episode shows it with the stop rule's part.

**The ready stop rules: `stop_rules.py`.** A built Episode binds one in its
`yield_estimator.py` instead of writing its own, from its own copy of the
library's `yield_estimators/stop_rules.py` in its support, and its whole file
is then

    from .support.stop_rules import finite_target

    RULE = finite_target(target=1.0)
    FORMULA, SETTINGS, fit, should_stop = RULE.FORMULA, RULE.SETTINGS, RULE.fit, RULE.should_stop

Each ready rule takes the rule's numbers and gives back the four things the
runner needs, every number in `SETTINGS`, so `yield_estimator_settings.json`
can replace any of them. There are three, one for each kind of job.
`finite_target(target, continuation_cost, uncertainty_alpha)` is for credit
that runs toward a known most at which the job is done (pieces to settle, files
to get through). `bounded_quality(most, continuation_cost, uncertainty_alpha)`
is for a quality whose definition declares the most it can be, which a run may
never reach (an accuracy, a share of tests passed): the most limits what a go
is expected to add, never the credit. Both are the library's completion
estimator on the share of the declared most held, and stop when the upper bound
of what the next go is expected to add, as a share of the most, is at or below
`continuation_cost`. `open_search(initial_expectation, score_resolution)` is
for credit with no declared limit (things found): the library's accumulation
formula, the credit gained over the time spent with `initial_expectation`
standing for one go, which stops when what the next go is expected to add is
below `score_resolution`; both numbers are in the credit's own units.

Each reads the record alone: the credits and each entry's `"seconds"`, which
the runner puts there, so a task writes nothing for its rule but
`"nothing_done"` on a go that did nothing, which counts as a go that added nothing. A
go counts for the real time it took, in typical goes (the median seconds of the
observed goes), so a long go that adds nothing weighs as the typical goes its
time would have held; a go whose seconds are not known takes the mean of those
that are. A credit below 0 or above the most a rule was declared with is
refused with `ValueError`, in words: either the credit or the declared most is
wrong, and the run fails there. `bound_rule(text)` says which ready rule a
`yield_estimator.py` binds, `declared_most(settings)` the most its settings
declare, and `credit_past_most` is the prebuilt test of a folder's scripted
goes for a credit outside it (below).

**The versions of a folder: `version_tree.py`.** An Episode that improves a
built folder changes it one step at a time, and a step can make it worse, so
every change is saved as a version, kept as a tree beside the folder in
`<directory>/.versions/<name>/` and never inside it: the bytes of each file once,
by their hash; each version, written once, with all its files, the version it
was made from and what changed; and a log, only ever added to, of what was
learned of each version (its tests, its checks, what a real run of it did) and
how versions were reached. A version is identified by a hash of its files, made
as `content_hash` hashes a folder, so a run in any record is tied to the
version that ran, and the settings file is one of the files, so a change of
settings is a version of its own. Versions are also numbered from 1 in the
order they were first made, and the number is how an Episode and its model
name one: going back is naming an earlier one. The tree outlives the run that
made it, so a revision of the folder finds every version and what was learned
of each. Nothing here refuses, chooses or puts anything back by itself, and no
git command is run. The designing Episode binds `save_version`,
`attach_evidence` and `tie_real_runs` from it (see its section).

**The clock: `clock.py`.** `now()` returns the seconds since the epoch. An
Episode whose choices weigh how much time is left binds it in `TOOLS` and calls
it through `tools`, so the reading is a recorded call: a go made again after a
cut is answered with the reading the cut attempt had, and sees the same time it
saw then. The root binds it as `"now"` and reads it at the start of every go;
the designing Episode binds it as `"now"` too and reads it when each go begins
and when its step has finished.

## The prebuilt tests of a folder: `folder_tests.py`

Every Episode folder has the same files and functions, so its tests are built
ahead of time, as a coding platform gives its agent a tester of edits. Each test
is triggered by an event (a file it reads written or patched; a real run coming
back) and is made only when what it needs is in place (a folder that loads; a
run that made a go); one not triggered keeps what it found last time, and one
whose needs are missing says what it needs. `tests_after_change(path, message,
changed, kept)` makes the static and scripted tests a change triggers;
`tests_of_real_run(path, message, goes, report, ended_by)` the real ones. Each
returns `{"results", "by_file", "levels", "not_made"}`, small enough to record
whole, with the share of each level; no model is asked. The tests, with what
triggers each:

- static: `reads_clean`, any file of the folder (`episode_folder_static`: every
  file compiles, every name is defined, every import is found, every part meets
  the runner's contract).
- scripted, made on goes of the folder's own task with scripted tools
  (`scripted_goes`), needing a folder that loads:
  `form_asks_what_check_requires` (task.py, episode.py, read_from_parent,
  internal_summary: the task's own check admits an answer made from what its
  form requires); `answers_are_shown_written_out` (task.py, `answers_shown`: in
  what each ask shows its model, one whole answer stands written out for each
  choice, as a JSON object the task's own check admits, and a written-out answer
  the check refuses counts against it; a model shown its steps only in words
  leaves the choice out and has most of its goes refused);
  `a_go_can_be_made_of_each_choice` (those and credit.py, the
  yield estimator and its settings file); `summary_carries_what_the_task_returns`
  (the first four); `credit_reads_what_the_summary_holds` (those and credit.py);
  `report_is_one_a_run_takes` (those and final_to_parent);
  `functions_give_the_same_again` (all of these, `functions_repeat`);
  `stop_rule_lets_a_gaining_run_go_on` (the goes, credit and the stop rule,
  `stop_rule_reading`); `credit_stays_within_the_declared_most` (the same: the
  credit of the scripted goes stays within 0 and the most the stop rule
  declares, which a real run's stop rule refuses to pass,
  `stop_rules.credit_past_most`); `information_flow_in_scripted_goes` (the goes and
  final_to_parent; shown, not scored); and the pairs of `tells_apart.py`, each
  triggered by the goes' files and final_to_parent and made two scripted runs
  of the folder's own task that differ in one thing, whose reports, as the
  runner makes them, are compared: `report_holds_what_was_found` (a run in
  which two lines came back for what was asked and one that found nothing: the
  report holds the lines themselves, not a count),
  `report_tells_nothing_there_from_could_not_look`,
  `report_tells_looked_from_not_looked`,
  `report_is_the_same_whatever_surrounds_a_finding` (made only once the first
  pair is met) and `report_does_not_grow_with_goes` (made only once the third
  is met). A pair not met says which file lost the difference. `report_carries_what_could_not_be_done` (the goes' files and final_to_parent, `failures_reported`: one scripted run with one way failing, made with `scripted_goes(..., one_way_failing=True)`: the first command, file step or child run comes back failed, printing `WAY_FAILURE_LINE` (a command with exit code 1), and so does that same step whenever it is taken again, while every other step comes back holding the planted findings, so the asked pieces can be found by other means; the report must hold the failure's words under found, not_settled or needs; when it does not, it says which file lost them, task, summary or report, and what was dropped).
  Seven more, each a fault seen in real benchmark runs of hand-built designs,
  each made on scripted runs of its own and saying, when not met, the file at
  fault with what it saw. `scripted_goes` makes those runs with stand-ins
  made for them: `no_hand_in` (every write or patch of a file, and every
  command naming a file RESULT names, comes back failed with
  `HAND_IN_FAILURE_LINE`), `last_go_only` and `then_planted` (where on the
  goes the planted lines come back), `failing_quietly` (the first command,
  and the same command again, exits 0 printing `QUIET_FAILURE_LINE`),
  `records` (every command prints JSON objects run together on one line) and
  `refusing` (every ask raises the `Rejection` beside the bound `ask_model`
  with `REFUSED_ANSWER_LINE`, or its `RequestRefused` with
  `REFUSED_ASK_LINE`). From `results_kept.py`:
  `credit_pays_for_the_result_not_the_evidence` (goal.py, the goes' files and
  credit.py; made when a scripted go writes a file or RESULT names one: of two
  runs with nothing handed in, the one whose tools returned the planted
  findings and a planted measurement earns no more credit after its last go
  than the one that found nothing); `report_holds_what_the_last_go_returned`
  (the goes' files and final_to_parent; made when the last go takes a step
  that returns something: the planted findings come back only on the last
  go, which no go after it reads, and the report holds them in an asked
  piece); `report_carries_the_best_not_the_latest` (those and credit.py; two
  planted results, each returned alone in a run of its own, are told better
  and worse by the folder's own credit, and the test is made only when it
  tells them apart: the report of a run that returns the better on the goes
  of the first half and the worse later holds the better); and
  `findings_held_are_reported_found` (goal.py, the goes' files and
  final_to_parent: in the run of the first with evidence and nothing handed
  in, each finding the last summary holds stands under found in the report
  and not under not_settled). From `failures_said.py`:
  `printed_output_is_read_whole` (the goes' files and final_to_parent; the
  mean of two parts: an error printed with exit code 0 stands in the
  report's needs and the report says could_not_look; and, where the folder
  reads one JSON object a command printed as a record, its words standing in
  an outcome or the last summary outside JSON text, each of three printed run
  together is read so too); `refusal_reaches_the_next_ask_and_needs` (the
  same files: in a run with every answer refused as unusable and one with
  every ask refused by the service, the refusal's words stand in the next ask
  shown to the model and in the report's needs, the share of those four
  places reached); and `go_returns_when_the_model_refuses` (the goes' files:
  in those two runs no go raises, since a go that raises ends a real run with
  no report). A test with nothing to try in the folder waits and says for
  what. Each weighs 2 in the scripted level but the last, which weighs 3.
- criteria, a share beside the levels rather than one of them:
  `criteria_said_in_the_files` (any file: the criteria the request hands over,
  carried where they should be in the folder's text),
  `criteria_carried_in_scripted_goes` (the goes, final_to_parent and credit)
  and `takes_in_what_it_is_handed` (the goes' files, `takes_in`: a run request
  is made with pieces under `"given"` that the folder was not told of, of the
  kinds roots pass, named and valued from the folder's own content, and the
  share is of those taken by the runner's check of a message and by
  `read_from_parent` and in front of the model on its first ask).
- real, made when a real run comes back (`trial_run_reading`, `pieces_read`):
  `goes_take_steps` and `goes_return_something_new` (task.py, episode.py),
  `credit_rises_on_working_goes` (credit.py, internal_summary),
  `not_ended_before_anything_was_earned` (the stop rule),
  `what_was_asked_came_back` (final_to_parent) and `summary_remembers_real_goes`
  (internal_summary, needing a folder that loads too).

A Python file that is no part triggers every test, since any part may import
it. A test that fails says, beside its sentence, a few lines of what it saw
(`seen_lines`, under `"seen"` by file): the thing it planted or handed in, where
that stood after the go that returned it, the same place in the last summary
and the piece of the report where it should have been, each value shown whole.
They are made after the verdict, from the same readings, and change no share.
The designing Episode makes them all by itself (see its section).

## The checks of a folder: `episode_folder_checks.py`

The checks are in GPAL's support folder too (`gpal/episodic_workflow/episode_support/`):
`episode_folder_checks.py`, with the reading of a command as a shell and Python
would read it in `episode_folder_checks_commands.py`, the checks that the
credit and stop rule follow the work, and of a folder's own grader, in
`episode_folder_checks_work.py`, and the checks that a folder takes the message
its parent's code builds and brings back what its parent needs in
`episode_folder_checks_needs.py`.

The checks give whoever builds or revises an Episode folder facts about it. Each
returns `{"passed": bool, "tried": ..., "seen": ..., "reason": str}`. A check
never runs a gate, changes a folder or stops anything: a folder that fails one
still exists and can be run, it scores lower, and the reason says what to
change. If the Episode's own code raises while being tried, that is reported in
`seen` rather than crashing the check. They are `folder_loads`,
`binds_library_tools`, `a_go_can_adjust`, `a_go_can_be_made`,
`runs_its_own_chain`, `credit_responds`, `credit_rises_with_better`,
`work_of_a_command_counts`, `estimator_behaviour`, `stop_holds_while_improving`,
`asked_is_offered` and `report_is_a_report`; `reports_rows`, made only when the
parent's measures are known; `needs_come_back` and `credit_rises_with_needs`, made
when the parent named its needs; `built_around_used`, made only when the parent
named what the Episode is to be built around; and `own_grader_behaves`, made
only when the folder holds a grader of its own. One more, `passes_on_what_matters`
(`episode_folder_checks_messages.py`), measures rather than passes. The checks
that need a go that gets something back (`work_of_a_command_counts`,
`needs_come_back` and `passes_on_what_matters`) share one trial go,
`episode_folder_checks_work._trial_go`: each command the go runs is answered
with the next made-up output it was given, each ask of its model with the next
made-up answer passed through the go's own admit (an ask beyond them is refused
as an answer that cannot be used is), and the file tools answer as their
stand-ins do.

- `folder_loads(path)` loads the folder as a run would. If it fails, `reason`
  holds the loader's sentences.
- `binds_library_tools(path)` passes when every function in `TOOLS` is bound
  from where the folder's tools come from and every tool the task names as
  `tools["name"]` is bound. A built Episode binds its own copies: each function
  is written in `support/<module>.py` of its folder and the library holds a
  function of that name in its module of that name. An example Episode in
  `function_library/` binds the library's own functions, and GPAL's own
  Episodes bind GPAL's support (`library_copies.place_of`). A built Episode
  that binds GPAL's private support, the library itself, a function written
  elsewhere in the folder (whatever name or wrapper it is given) or one from
  outside, such as `os.getpid`, does not pass, and `reason` names, for each
  such tool, the library file to copy into its support and the line that binds
  the copy. `seen` holds where each tool comes from, the names used but not
  bound, and `reach_a_model`, the bound names that are `ask_model`, wherever
  their copy stands.
- `a_go_can_adjust(path, message=None, outcomes=())` sees whether a go actually
  reaches a model. Given the made-up `message` and `outcomes` that
  `a_go_can_be_made` takes, it makes the same two dry goes and passes only when
  one of them called the library's `ask_model` with a call that fits.
  Without them no go is made: it passes when `TOOLS` binds it, and
  `reason` says that whether a go calls it is not yet known. A function written
  in the folder that wraps or is named like one of them is the folder's own and
  does not count. `seen` holds `reach_a_model`, the bound names that are
  `ask_model`; `tools`, every bound name; `dry_goes`, each call each
  go made (`{"tool", "fits"}`), or None when no go was made; and
  `called_a_model`, the names a go called with a call that fits. An Episode
  tries something, looks at what came back and adjusts. When not passed,
  `reason` says that every go is fixed code, so nothing in it can look at what
  came back and adjust, and that a go which asks the model what to do next,
  shown what came back, can; a finished program held as text in `task.py` and run step
  by step is a script and not an Episode.
- `a_go_can_be_made(path, message, outcomes)` makes one go of the folder's task
  on the summary a first go is given (`read_from_parent(message)`, then
  `internal_summary(given, [])`) and one on the summary after the made-up
  outcomes. Nothing real runs: no model, no terminal, no child. Every call is
  bound to the bound function's own signature, so a call the real tool could not
  take is seen as the real tool would refuse it. A bound library
  `run_command`, `ask_model` or file tool is not called; its stand-in gives back
  what the real one gives in form (`ask_model`'s raises `Rejection`, as a
  refused answer does; a file tool's answers as if no file were there and
  writes nothing). `ask_model`'s takes the real one's five arguments, so a call that gives
  no `form` does not fit; nor does one whose `form` is not a dict, or other
  mapping, that JSON can carry, and `reason` then says what a form is, with an
  example. A tool is known as the library function it is wherever its copy
  stands (the folder's own support, the library, GPAL's support), and
  `ask_model`'s stand-in raises the `Rejection` beside the bound `ask_model`, so
  a task catches it as its own copy's. Only the library's functions that change
  nothing, the printed-number functions, the statistical tests and the clock,
  are called for real. Any other bound function is not called and gives back
  `{}`: one written elsewhere in the folder, one from outside the library, and
  any other of the library's (the graders, the checks). Its call's record says so under `"not_called"`, with
  `"written_in"`, the folder's file, for one of the folder's own, and `reason`
  names them.
  Each command a go hands the stand-in of `run_command` is read and not run. It
  is read as a shell takes a line in (text with a quote that never closes cannot
  be read, nor can a command that is not text), and so is every Python program
  the command's own text hands to Python: the word after `-c` where the word
  before it is a Python (`python`, `python3`, `python3.12`, with or without a
  path in front), and the lines of a here-document with a quoted tag fed to such
  a Python that reads its program from standard input (`python3 - <<'PY'`,
  `python3 <<'PY'`). Each program is compiled by this machine's Python and never
  run. A word after `-c` that holds `$` or a backquote is not read, because a
  shell may put something else there before Python sees it. A program is found
  wherever it stands on the line: `$( ... )` inside double quotes is followed,
  and what joins commands (`;`, `&&`, `|`, brackets) is kept apart from words,
  so the programs in `ROWS=$(python3 -c "...")` and `(cd data && python3 -c
  "...")` are read. Where shells do not agree on how far something reaches (a
  `${ ... }` that holds a quote, say), the command is read only up to there and
  nothing is said of the rest. Nothing else in a command is read, so that a
  command reads does not say that it works. The
  call's record holds `"reads": true`, or `"reads": false` with `"cannot_read"`,
  plain words: which quote never closes, or that this machine's Python, with its
  version, cannot read which program, what it said and where in which line of
  the program it stopped. For example,
  `python3 -c "import json; errors = {}; try: ..."` cannot be read: Python said
  SyntaxError: invalid syntax, at line 1 of the program, where it reached
  'try: ...', and it takes try only at the start of a line, never after a
  semicolon. A task that measures with such a command measures nothing on any
  go. The stand-ins count their calls; after 200, the check's
  own walk length, the next call ends that go: the check is not passed, `seen`
  holds `kept_calling`, how many calls were made and of which tools, and `reason`
  says the go kept calling its tools without returning, and that a go which waits
  for something only another Episode could change waits for ever, because nobody
  answers a running Episode. This is the walk's length, not a limit on any
  Episode. `children` is one that has run no child; its `goes` raises
  `LookupError` and its `last_run` gives None. `seen` holds, under `first_go` and `after_outcomes`, the calls
  made (`{"tool", "at", "fits"}`, with `"why"` when a call does not fit,
  `"not_called"` and `"written_in"` as above, and on a call of `run_command`
  `"reads"`) and either `"returned"`, the keys of the dict `go` returned,
  `"returned_instead"`, what it returned that is not a dict, or `"raised"`, with
  the folder's `"file"` and `"line"`. It passes when in both every call fits,
  every command reads, `go` returned a dict, and `go` neither raised nor was
  ended by the walk. A call that does not fit is
  recorded even when the task catches the error itself, and `reason` says it in
  plain words, for example: task.py calls write_file with 1 argument; write_file
  takes path and text.
- `runs_its_own_chain(path, message, outcomes_in_order, asked)` drives the
  folder's own files in the order a run does: `read_from_parent(message)`, then
  `internal_summary(given, outcomes[:k])` and credit for every k, then
  `final_to_parent` and `report_problems`. It says where the chain breaks, or
  what one file writes that another cannot read.
- `credit_responds(path, ...)` takes summaries ordered from least to most
  established. Credit must never read a later one lower, and must read the last
  higher than the first. Summaries that differ only in something the goal is not
  about must read the same.
- `estimator_behaviour(path, records)` walks made-up records go by go with the
  settings a run gives the folder's `fit` and `should_stop`, its `SETTINGS` with
  its `yield_estimator_settings.json` put over them when it holds one
  (`EpisodeFolder.settings`), as `stop_holds_while_improving` does: where credit is still coming in the stop rule must not
  stop; where nothing is coming it must stop; before anything is earned it must
  not. It also says, under `seen["gains_or_count"]`, whether the estimator
  depends on the credits in the record or only on how many goes there are. It
  makes three records as long as the longest given, every go of one gaining
  nothing, of one the largest gain given and of one ten times that. A fit that
  gives the same result on all three at every length is named as depending only
  on the count, and a stop rule that stops at the same go on all three is named
  as counting goes. Two more walks call only the folder's own `fit` and
  `should_stop`, and make no go:
  - Never earning: a record in which no go ever gains anything, walked for four
    times the longest record given, and never fewer than 60 goes.
    `seen["never_earning"]` is `{"goes_walked", "fitted_from", "stopped_at",
    "wrong"}`, `stopped_at` being the go or `None`. When it never stops the
    check is not passed: an Episode with this rule that never earned anything
    would never end. When it stops, `reason` says at which go, passed or not:
    that is the last go an Episode with this rule makes when its work never
    earns anything, a number for its designer to weigh. With the library's
    accumulation curve, an initial expectation of 40 and a score resolution of
    1 end such an Episode at go 40, and an Episode whose go runs a long measuring
    command then runs it forty times over nothing. Which go it is changes nothing about
    what passes.
  - After gains end: three records that each gain the same amount every go, for
    as many goes as the longest record given, and then gain nothing for as many
    goes as the walk without gain; the amount is 1, 4 and 16 times the smallest
    gain given (1 when none is given). `seen["after_gains_end"]` is `[{"gain",
    "goes_gaining", "stopped_at", "goes_without_gain_to_stop", "wrong"}, ...]`,
    the last number being `None` when it never stops, or stops at or before the
    last gain. When all three stop the same
    number of goes after their last gain, the check is not passed: the rule
    stops after that many goes without gain however large the gains before were,
    which is a count of goes without gain and not a fit to the credits.
- `asked_is_offered(path, asked)` checks that every piece a parent would ask for
  is in `OFFERS`.
- `report_is_a_report(path, summaries, asked)` calls `final_to_parent(summary,
  asked)` on each made-up summary and judges what comes back with
  `report_problems`, as a run judges a report.
- `reports_rows(path, summaries, asked, measures)` builds the folder's report from
  each made-up summary, as `report_is_a_report` does, and finds the row forms in
  each with `row_forms`. `measures` is the list of measure names the parent counts.
  It passes when at least one report holds a row form whose `"measure"` is one of
  them, whose `"value"` is a number and whose `"go"` is a whole number from 1;
  when `"command"` is given it must be a whole number from 1 too. `seen` holds
  the row forms found for each summary. When it does not pass, `reason` says that
  a parent that counts rows counts none of the numbers in this report, because
  none is written as `{"measure", "value", "go"}` for one of its measures
  (it names them), and that a plain number such as `{"error_on_heldout": 0.142}` is
  only written. A row may instead hold the sheet a grader returned for
  measurements a command printed, `{"measure", "sheet", "go"}` (`sheet_rows` finds
  them); it counts when the measure is one of the parent's, the go a whole number
  from 1, and the sheet holds at least `"test"` and `"value"`.
- `built_around_used(path, situation, message=None, outcomes=())` takes the list
  the parent gave of what the Episode is to be built around, each `{"name",
  "kind", "what", "how", "mark"}`, the mark a word or phrase every use of the
  thing holds in a command's text. An item is used when its mark stands in one of
  the folder's own files or, given a made-up message and outcomes, in a text the
  dry goes of `a_go_can_be_made` handed a tool (a command, a file's text, what
  a model is shown). It passes when every mark is found, and names those that
  are not. Whether its `ACCEPTS` names `"situation"`, which the parent hands in
  the message of every run, is in what it saw, and is not judged, since a piece
  `ACCEPTS` does not name is taken too.
- `credit_rises_with_better(path, message, better_pairs)` takes pairs of made-up
  outcome lists that are the same but for one measured number, better in the
  second (an error of 0.142, then 0.131). Code checks each pair differs in that
  one number only and does not try one that does not, since a pair with one
  measurement more would pay a credit that counts. On each pair tried the
  folder's own `read_from_parent`, `internal_summary` and `credit` must give the
  second more. A credit that is 1 once any result exists fails it.
- `stop_holds_while_improving(path, message, improving)` builds the record a run
  would make of a made-up run of goes whose measured result keeps improving,
  each go's credit worked out by the folder's own credit, and walks `fit` and
  `should_stop` over it; they must not stop. A rule that halves what it expects
  every go stops an error falling 0.0619, 0.0594, 0.0578, 0.0567, 0.0545 at go 3;
  the reason says at which go and gives the credits.
- `work_of_a_command_counts(path, message, commands, answers=())` makes the
  trial go on the first go's summary, its commands answered with the given
  `commands`, each `{"command", "exit_code", "output"}`, and its asks with
  `answers`. The credit of the summary with that go's outcome must be above the
  credit without it, so a task that keeps nothing of what its command printed
  fails. `seen` says how many commands the go ran, how many times it asked its
  model, and how many rows with a sheet the report then holds; when the go
  asked more often than answers were given, the reason says to give them.
- `needs_come_back(path, settle, needs, situation, measures, commands, answers,
  subject, conditions)` builds the message of a run exactly as the root's own
  code builds it for this folder from the design request (`run_message`: the
  needs, the situation, the measures as the design request hands them, each
  `{"name", "meaning"}`, the subject and the conditions, under `"given"` through
  `report_reading.code_given`, every need asked; nothing a model made up; a
  measure given as a bare name hands nothing), and the loop's own `message_problems` must find nothing wrong with
  it. Then it makes the trial go, its commands answered with `commands` and its
  asks with `answers` (the latest check go's); the folder builds its report on
  the summary after it, and the loop's own `report_problems` must find nothing
  wrong with it for what was asked: every asked need in `"found"` or, with why,
  in `"not_settled"`. It makes no reading of its own: a trial go made with
  stand-ins need not find anything, so no need is required to be found, and rows
  for a measure are the business of `reports_rows`. `seen` holds the loop's
  sentences when the message or the report is refused, or the pieces found and
  what was not settled, as the report gave them. Passed when the message is
  taken and the report is one a run takes. Run on the folder of a real run that passed 14 of 14 checks
  and whose every run was refused, it is not passed: its `REQUIRED` names
  `"settle"` and `"for"` under `"given"`.
- `credit_rises_with_needs(path, needs, filled_pairs)` takes pairs of made-up
  summaries in the folder's own form, the second filling one more need. The
  folder's `final_to_parent` builds the report of each with every need asked,
  `report_reading.needs_answered` says which needs each answers, and a pair is
  tried only when the second answers those of the first and one more. On each pair tried
  the credit must give the second more: an Episode whose credit does not follow
  its needs is pulled away from what its parent asked for.
- `passes_on_what_matters(path, settle, needs, situation, measures, commands,
  answers, subject, conditions)`
  makes the trial go twice on the message the root's code builds for a run, the
  second time with lines that bear on nothing added to every made-up output, and
  measures how much of those lines each hand-off carries on (what the go hands
  its model, its outcome, its summary, its report) and how many needs the report
  still answers (`needs_answered`; none when `report_problems` refuses it). `passed` says only that the measurement could be made; a folder
  that does not load measures nothing, so its share is None and its reason
  begins "Nothing was measured". Otherwise the share,
  from 0 to 1, is `seen["share"]`, and `seen["measured"]` gives it as the
  measured column the scoring sheet takes. A go that hands its model a command's
  whole output scores lower than one that hands on the lines it read.
- `own_grader_behaves(path, measurements)` tries each grader of the folder's
  own: a Python file at the folder's top, beside `task.py`, that is no part of an
  Episode folder and defines `grade(measurements)`. Its sheet has the parts
  `OWN_SHEET`: `test`, `measured`, `value`, `certainty` (from 0 to 1),
  `certainty_how` (one sentence saying how the certainty was reached) and
  `assumptions`; the root reads the same list, so the two cannot come apart.
  `measurements` is `{"less_sure": ...,
  "surer": ...}`, two made-up sets, the second the surer. Code sees that the
  sheet has every part, that the certainty is from 0 to 1, that two calls on the
  same measurements give the same sheet, that the surer set gets a higher
  certainty, and, when the measurements are a list, that the same list in another
  order gets the same certainty. The task imports the grader from its own folder
  and calls it directly, so a dry go calls it for real and its report can hold a
  real sheet; the library's statistical tests are called for real too.

## The graders and the scoring sheet: `episode_graders.py`

The code checks say what a folder does on made-up inputs. Whether it is a
proper Episode for its question is judged by basic questions, element by
element. `ELEMENTS` names seven: `goal`, `task`, `credit`, `yield_estimator`,
`messages`, `always_holds` and `fit` (how it fits what its parent asked). Each
entry says what the element is, the files its grader reads and the code checks
whose facts it reads; its questions are in `episode_graders_questions.py`.

A question asks one thing answered yes or no by pointing at lines of a file or
at their absence, never how good something is, and is a principle (yes is good)
or a violation (yes is bad). For example, of `credit`: "Does credit() read a
value out of the summary it is given?" (a principle) and "Does credit() pay the
same once a measurement exists, whatever its value: does it count measurements,
take len() of them, or test only that one is there?" (a violation, which real
designs committed). Some questions are asked only when they apply: the rows of
a measure when the request names measures, the needs when it names them (whether
`OFFERS` offers a piece under each need's name, answered by code, and whether
each piece is put in found under its need's name, or said not settled), the use of each item when it names what the
Episode is built around, and two questions about a grader of the folder's own
when it holds one. Of `messages`, code answers whether `read_from_parent`'s
`ACCEPTS` or `REQUIRED` names, as a piece under `"given"`, one of the parts
every message carries as its own. Of `yield_estimator`, code answers whether
the stop rule is one the library gives, bound from the Episode's own copy of
`stop_rules` (or, in GPAL and the library's examples, from theirs), and not one
written in the folder (a principle); for a folder that binds one, it answers the
questions about its formula, its settings and what its fit reads from the rule
it binds. Of `always_holds`, the question about a step
that uses up something finite or cannot be undone names what counts (submitting
to a scorer that counts submissions, spending a use of a limit the request
names, deleting or overwriting something the Episode did not make) and says that
writing or overwriting a file of its own in the working folder, which can be
written again, does not: asked of the same untouched folder six times, the
earlier wording was answered yes twice. Of `task`, a principle judged only when
the task works through several things of one kind (files, cases, candidates,
search results): its summary keeps which are done by where each is, and its
model is shown what is left, not what was read.

Four questions put to a folder what its result is about, asked when the
request's subject names it (`"subject"`) or the request puts conditions on what
counts (`"conditions"`): of `goal`, whether GOAL says which particular thing each
result is about, and whether it carries each condition (code answers yes when
GOAL holds the words, and otherwise the grader judges); of `task`, whether the
words its model is given say what in a source would show that it is that thing
and not a similar one; and of `credit`, the violation of paying as much for a
result reported without its conditions shown as for one whose every condition a
quote shows, put to the grader on the file.

`grade(element, files, request, facts)` answers every question code can answer
by code, and puts no such question to a model: whether a name is defined,
whether a function reads its argument, whether a text holds a question or a word.
Every question about a file that is missing or does not load is answered by
code too, against the folder (a principle not followed, a violation found). The
rest go to the element's grader in one ask of the model, with short
instructions: answer each question yes or no from the files shown; for a yes,
quote one unbroken run of lines. It is shown the request, the facts of the
checks its element reads (whether each passed and why) and the files its
element reads.

`quote_in(file, quote, files)` looks a grader's quote up: in the file named, or
in the one file of the folder with that bare name (`final_to_parent.py` for
`messages/final_to_parent.py`); as written, runs of space and line breaks
counted as one space, or line by line, when each of its lines, and each part
joined to another with `...`, stands in the file though they are not next to
each other. The sheet says which. A yes whose quote is not found is unproven and
counts for nothing, and the sheet says why: the file is not in the folder, the
name fits more than one file, or which line of the quote is not in the file.

Each element's sheet tabulates its questions:

    {"element": "credit",
     "questions": [{"question", "kind", "about", "by": "code" | "grader", "answer": "yes" | "no",
                    "file", "quote", "quote_found", "found_as", "not_found", "why", "counts"}, ...],
     "principles": {"followed", "of"}, "violations": {"found", "of"}, "unproven",
     "met", "of", "share": met / of, "failed": None, "kept": False, "read": {...}}

`met` is the principles followed and the violations answered no, so the share is
(principles followed + violations not found) / all questions. An answer that
cannot be used gives a sheet whose `failed` says why and whose `share` is None;
a model that cannot be reached still raises.

`grade_all(files, request, facts, before=None)` grades every element at once.
Given `before`, the sheets of the time before, an element whose sheet there did
not fail and whose files, request, facts and questions are unchanged (each sheet
keeps a mark of them under `"read"`) keeps that sheet, marked `"kept": True`,
and its grader is not asked: the same unchanged file is not judged again, so a
designer's credit moves only when its work does.

`scoring_sheet(sheets, checks_passed, checks_made)` combines the sheets
afterwards, with the code checks as one more column, `code_checks`, the share
passed of those made:

    credit = (1 + K * share_1) ** weight_1 * (1 + K * share_2) ** weight_2 * ... - 1
    K = (1 - epsilon) / epsilon

A column at nothing multiplies the rest by 1 and erases nothing; a full column
multiplies them by 1 + K; the same total share spread over several columns
earns more than all of it on one. A sheet that failed, an element with no sheet,
and the code checks when none were made are left out, never counted as 0.
`SETTINGS` holds `epsilon` (0.5, so K is 1) and a weight for each column (each
1). It returns `{"columns", "left_out", "credit", "most", "settings"}`. For
example, goal 1.0, task 0.5, credit 0.0 and code checks 6 passed of 8, the other
elements left out: 2 * 1.5 * 1 * 1.75 - 1 = 4.25, of a most of 2 ** 4 - 1 = 15.

## GPAL's root Episode: `gpal/episodic_workflow/root/`

The root stays for the whole task. It is given the task statement (`ACCEPTS`
holds only `"task"`) and works by having child Episodes built, running them and
reading the report each sends at its end. Its `TOOLS` bind `ask_model`,
`run_command`, the clock as `"now"` and `read_file`, with which code reads the
file the judge reads at the end of every go. Every word its model is shown is in its
own folder: `task.py` holds `go` and the carrying out of each choice;
`task_words.py` the instructions (`INSTRUCTIONS`), the forms and their examples
(`READ_TASK_SCHEMA`); `task_view.py` what it is shown at a go (`as_of_now`, the
compact view); `task_tried.py` the list of what it has tried and what its
commands printed; `task_shorter.py` how that view is shown shorter still when it
is longer than `"whole_view_chars"`; and `task_admit.py` the checks of each
choice (`ADMIT`, `CHOICE_SCHEMA`).

**A go.** Each go reads the clock, shows the model where the root stands, and
asks for one choice with `CHOICE_SCHEMA`, whose names are those of `ADMIT`. The
choices come in no fixed order, and each can be made at any go:

- `name_measures`: name the measures, the subject and the conditions, what must
  be handed in, the limits and truths, and the judge (below).
- `note`: suss out what the task provides, as items of the root's situation (below).
- `read_task`: one fixed question is put to the task statement, with
  `READ_TASK_SCHEMA`; each entry found is marked with whether the sentence it
  quotes is in the statement.
- `read_requirements`: the outlet a refusal points to. The task statement is read
  again, once in a run, by a reader shown only the statement and one fixed
  question and nothing of the run (so a reading cannot be fitted to the evidence
  the run happens to have), for three different readings of its subject and
  conditions in ONE reply (`READ_REQUIREMENTS_SCHEMA`). One reading asked again of
  the same model is no second look: on real statements it gave a wrongly named
  subject again in half its readings and dropped a real condition in others,
  while three readings asked for at once have to differ and a restriction the
  statement states plainly stood in nearly all of them. Code offers a reading
  only when every entry of it is found in the statement (case and spacing
  ignored for where two entries overlap, `task_admit.readings_made`), shows
  readings that restrict the same once, and changes nothing the root holds. A
  reply that leaves no reading is a go that did nothing and does not use up the
  run's reading. From then on the view shows, under `"task_read_again"`, each
  reading in one line with what it keeps, leaves out and adds of what the root
  holds, and for each requirement held, which readings hold it. What must be
  handed in is no reading's: it stays as named.
- `take_reading`: `"reading"` is a number; the root holds from that go on the
  subject and conditions of that reading, or with 0 what it named at its first
  go, always applied to what the first go named: a requirement it named that the
  reading holds, by overlap of the quoted words in the statement, keeps its name
  and what entries showed for it; one the reading does not hold is left out; one
  it adds stands as `not_looked` on entries already made. Rows are weighed
  against what is held from then on, and a built Episode is handed what is held.
  It may be chosen again with another number at any later go: the readings are
  fixed, and the root writes none of its own.
- `design`: commission the designing Episode (next section) to write a new
  folder under a new name, or a revision of a built one (`"revise"`,
  `"went_wrong"`), for a list of `"needs"`, each `{"name", "what", "for"}` and
  `"measure"` for a task score for one of the root's measures (under
  `report_reading.py` above); a list code cannot use (no need, a `"measure"` the
  root did not name or the design does not hand on, a name twice or the name of
  a message part) is a go that did nothing, with why, and any other part of a
  need is left behind. The designing Episode is given the measures the design
  concerns (those of `"scores_for"`, all when left out), each `{"name",
  "meaning"}`, and so is every run of the Episode built, under `"given"` as
  `"measures"`, and only for those measures does the run's `"for"` say how a
  task score is reported. The subject and the conditions say what the task's
  result is about and what counts, not a number: whenever the root holds any,
  the designing Episode and every run of the Episode built are given them under
  `"given"` as `"subject"` and `"conditions"`, whatever `"scores_for"` says, so
  a built folder's `read_from_parent` accepts all three. `"scores_for"`
  names the measures the new Episode's report is to hold task scores for; left out
  it is all of them, and `[]` suits an Episode that only plans a step.
  `"pass_in"` is what the root would give the new Episode under `"given"` when
  it runs it, real values under the names it will use: every real go, try and
  scripted go of the design sends them, beside what code adds, so the Episode
  is run for real on them while it is built. Code adds
  the directory where folders are written and takes it out of everything the
  root's model is shown.
- `run`: commission one or several built Episodes, each named once, each with the
  message the model wrote; code adds the Episode's needs and situation, the
  measures it was built for, and the subject and the conditions under
  `"given"`, and asks for every need unless the request names `"asked"` itself;
  to its `"for"` code adds how a task score is reported only for the measures it
  was built for, and nothing of that for an Episode built for none. The root is
  shown, for each built Episode, the pieces it knows by name
  (`"knows_by_name"`, its `ACCEPTS`), those it requires and those it offers;
  under `"given"` it gives those it chooses and anything else it has learned
  that the question needs, under names of its own, which the Episode takes too.
  Nothing the model writes into an entry is dropped: a piece beside the entry's
  own parts goes under `"given"` (one whose name `"given"` already holds with
  `_outside_given` after its name), and a piece under a name code also fills is
  kept beside code's with `_as_written` when the two differ.
- `connect`: `{"episode", "measures"}`. From then on every traced task score
  the built Episode named brings for those measures counts in the root's
  credit, with no step of the root's, those its runs already brought included.
  A built Episode may not be fully designed yet (its runs fail, or what it
  prints does not measure the measure), so whether to trust it is the root's
  judgment: code admits an Episode the root built and measures of the root's
  not held by the judge, and refuses anything else with what would be
  admitted. It may be made again for more measures. A revision is a new
  Episode under a new name and is connected on its own.
- `carry_out`: run one exact command itself with `run_command`, naming the truth
  it asks and what it spends of a limit of uses, when it does, and in
  `"measures"` those of the root's measures (not held by the judge) the command
  measures, whose task scores register by themselves (below).
- `enter`: name measurements that one carried-out command printed (below).

No choice ends the root; only its stop rule does.

An answer that cannot be used is a go that did nothing, holding what was given
and why. Every outcome holds `"at"`, the seconds from the start of the first go
to the start of this one, and `"started"`, the clock's reading at the first go.
A command a cut-off go began and never saw come back stands under `"cut_off"`
until a `carry_out` names it; naming it the first time holds it back, since it
may already have run.

**What it sets up from the task statement.** `name_measures` names six lists,
every entry quoted from the statement: an entry of the subject is the
statement's own words, and every other entry holds them in
`"quoted_from_task"`:

- measures: what the work will be judged on, each with `"better"`,
  `"without_work"`, `"target"` (the best result the task could ask for: the
  best value possible, or a threshold the statement sets, not what the root
  expects to reach), `"change_that_matters"` and `"weight"`. Where the statement
  says how the work is judged, the measure quotes that; where it does not, the
  root works it out from what the statement asks for (who will judge the work,
  against what, and what they would count), and the words it reads that from
  are the quote;
- subject: runs of the statement's words that name the particular thing the
  result concerns (a study, a dataset, a file, a model, an experiment);
- conditions: each condition the statement puts on what counts, `{"name",
  "quoted_from_task"}`, each once, `[]` when it puts none;
- handed_in: what the statement says must be handed in for the work to be
  judged (where, in what form), each entry in the form of a condition,
  `{"name", "quoted_from_task"}`, `[]` when it names nothing; no entry shares a
  condition's name or is called `"subject"`;
- limits: what the task allows only so much of, in `"uses"` or in `"seconds"`,
  at most one in seconds;
- truths: what the task returns during the work that tells about one measure or
  more, its `"measure"` one measure's name or a list of names, each naming the
  limit of uses one asking spends, or null when asking is free.

Code checks each: within a list the names differ, the conditions and the
`handed_in` entries too, a measure's target is on the better side of
`"without_work"`, a truth names measures named with it, none of them twice, and a
limit in uses named with it, and the `"quoted_from_task"` of every measure,
limit and truth is in the statement (a run of spaces and line breaks counts as
one space). The `"subject"`, `"conditions"` and `"handed_in"` are kept as the
model gave them, `[]` when left out; code looks for each entry's words in the
statement, the outcome's `"parts_found"` names those it found (`"subject[0]"`,
`"conditions[1]"`, `"handed_in[0]"`), which alone sussing credit pays for, and
its `"parts_not_found"` says of each other where code looked. Once made, the
measures, subject, conditions, `handed_in`, limits and truths are fixed: naming
them again keeps the first. Only the subject and the conditions can move
afterwards, and only to a reading of the statement made by `read_requirements`
(above). The words say outright what a subject is not (`SUBJECT_IS_NOT_A_NAME`):
the name of the benchmark, competition, quiz or question set, a title, or the
file the answer goes in; replayed on recorded first goes, a root named its
task's title as the subject in six of eight without that sentence and in none
of eight with it. For example, the measure
`error_on_heldout`, lower better, 1.0 without work and a target of 0.15, with
the subject "the held-out files" and no conditions; a statement that asks "How
many otters did the 2015 survey of Mill Brook count, counting only adults?"
gives the measure `otter_count` with the subject "the 2015 survey of Mill
Brook" and the condition `adults_only`, "counting only adults"; a statement
that also says "Write the count in answer.txt." gives the `handed_in` entry
`answer_file`; the limit `submissions`, 3 uses, quoted from "You may submit to
the scorer at most 3 times."; and the truth `scorer`, which tells about `error_on_heldout` and
spends one of `submissions`.

A `name_measures` whose measures cannot be used is a go that did nothing.

**The judge, and a measure held by it.** A statement may say what to hand in and
in what form, and nothing of how its content is scored. Ten roots given such
statements named only what the statement states with a number (how many columns,
how many rows, a valid form), or scored the content by their own judgement;
every measure stood at its target with the first draft, and the stop rule ended
them with nothing of the content established. So `name_measures` may name
`"judge"`, `{"who", "file", "said", "quoted_from_task"}`: who or what will score
the work and against what (the root's own words), the file in the working folder
it reads, `"stated"` when the statement says how the work is scored or
`"inferred"` when it does not, and the statement's words it is read from, found
in the statement or the naming is refused, as for a measure. It is fixed once
made, and sussing credit pays for it as a part found (`credit.SETTINGS["part"]`).
A measure may say `"held_by_judge": true`: its truth is with the judge and is not
returned during the work. It is a share from 0 to 1 of what the judge would
count (`"better": "higher"`, `"without_work"` 0 or more, a target of at most 1),
and the judge is named beside it or the naming is refused. Measures of form stay
as they are. An `enter` whose entry names a measure held by the judge is refused,
saying why; a number a built Episode reports for one is listed as written, with
why, and a built Episode is not told the root counts one (`msg_to_child`).

Its rows are made by code outside the root's choice, and what they measure is
decided by a model standing in for the judge, never by code. At the end of every
go, whatever was chosen (a go that did nothing too), `task.judged` reads the
judge's file through `read_text`, whole, so it works whatever the run's terminal
is; when it holds content whose hash is not the one last asked about, the
library's stand-in judge reads it (`episode_support/judging.py`, `judge_file`),
each ask through the root's own `ask_model` binding, so recorded and answered from
the record when a go is made again. Its asks are made by code with roles and
instructions of their own, shown nothing of the root's reasoning. Once a run,
when a measure held by the judge first has a file to read, one ask
(`stand_in_judge.questions`), shown only the statement and the judge the root
named, acts as that judge and writes down what it would check in the handed-in
file: as many versions as judges of that kind differ in what they check, each as
a different judge of that kind would write it, each a list of yes-or-no questions
answerable from the file alone and each worth the same (as the `read_requirements`
reader, one reply holds all of them, since the same model asked again is no second
look). How many is the stand-in's judgment, not a number of code's; the certainty,
read from how far the versions' scores differ, keeps it honest. The reply's form
and its check allow any number of versions and of questions, so nothing of the reply
is cut. The versions are kept for the whole run and never made again, so readings
of different contents are made by the same questions. Each reading has every
question answered yes or no of the content (`stand_in_judge.answers`, each ask shown
the file whole and the questions), read in windows: the first ask takes every
question, and an ask whose reply cannot be used or that the service refuses is made
again over each half of its window, so the window follows what one ask can take;
the sheet's `"answer_asks"` says how many asks it took. The file is read whole
(`read_text` cuts nothing). When even one question cannot be asked of the whole
file, it is read in windows, in order, and each of three things that go wrong at
a seam is met. A window ends only at a natural boundary (a blank line, a line end,
a sentence end, an item separator, a space; the coarsest one near the middle), so
no row, cell or sentence is cut. The unit before the seam is given again at the
start of the next window, when it is shorter than what is new there, so what a
seam touches stands whole in one window; that repeated part is shown apart, as
read already, so it is not counted twice. And each window's ask answers every
question still open for the whole file in one of four ways: settled yes or
settled no (true or false whatever the parts to come hold), resting on words of
the window that code finds there (a settled answer whose words are not found is
taken as an answer so far), or so far yes or no, with a note carried to the next
window. A settled question is final and not asked again; one answered only so
far takes its last answer. A window still too long is split again. The sheet
says how many windows were read (`"file_windows"`) and, for each question, the
window that settled it and its words, or that it was answered so far to the end
(`"how"`). A version's score
is its share of yes; the value is the mean of the versions' scores, and its range
is the one that mean is expected to lie in, from how far those scores differ, by
the rule of `statistical_tests.scores_over_splits`. The sheet says how each
number was made and what it assumes (the versions come from one model, so they
agree with each other more than with the real judge and the value runs high; a
question the stand-in judge wrote may not be one the real judge asks; every
question counts the same; a yes is the model's reading, checked against no
source), what is missing (fewer versions than asked, a version cut, a file longer
than the file tool reads), every answer, and the questions answered no, those
that most versions ask in the same words (case and punctuation aside) first. The reading stands in the go's outcome under `"judged"`,
with a calculated row on each measure held by the judge, graded by the stand-in
judge, whose certainty is read from that range by the rule the statistical tests
read a range by (`certainty_of_judging`: 1 less the range as a share of the
scale, never below one measurement's). Only the rows of the latest reading made
stand among the rows, so the measure is of the file as it is now and can fall
when the file gets worse. An ask that fails or answers what cannot be used
leaves the reading unmade with why, the go as it was, and the same content is not
asked about again; the root is shown so, and it is read again when the file next
changes (with the versions made then, when they were not made before). What an
Episode a go commissions writes is read at the end of the next go, since the
commission runs after the go's own code returns. The root is shown, on the sheet
of a measure held by the judge, under `"judged"`: the go of the latest reading,
its value, the lowest and highest score of a version, every question answered
no with how many versions ask it, those most versions ask first, and why the latest
content could not be judged when it could not; nothing else of the versions. A
measure held by the judge reaches the stop rule as any other, through its rows:
the yield estimator is unchanged. The root's first step holds its examples as
data (`task_words.NAMING_EXAMPLES`), which code checks as it checks a naming: one
statement that says how the work is judged, its measure quoting that, and one
invented statement that asks for bird species by pond and says nothing of how
they are judged, from which the root works out the judge, a measure of the form,
and a measure of content held by that judge, both quoting the words that ask for
what they measure.

**What it susses out of its situation.** What the root establishes about what
the task provides becomes items of its situation, beside its measures for the
whole run; sussing credit pays for it. The choice `note` names items, each
`{"name", "kind": "tool" | "data" | "other", "what", "how", "mark",
"quoted_from_task", "seen_in", "spends"}`: `"mark"` is words every use of it
holds in a command's text and stands in `"how"`; it comes from the statement's
own words (`quoted_from_task`, checked as a measure's quote is) or from words a
carried-out command printed (`"seen_in": {"go", "text"}`, which that go's output
holds and its command's own text does not); `"spends"` is null or a limit in
uses. An item may also say what it can show: `"can_show"`, for each measure, one
of `"result"` (a result for the measure), `"identifies"` (it only helps find or
identify the subject) or `"neither"`, each `{"measure", "shows",
"quoted"}` with the words it rests on; and `"covers"` and `"leaves_out"`, the
words in which it says what it covers and what it leaves out (a tool whose own
help says "does not search the text of a report"). Each of these words is
looked for in the statement and in what the command of the item's `"seen_in"`
go printed, not in that command's own text. Each part stays on the item as the
model gave it (a part that is not a list is not kept); the item's
`"parts_found"` names the entries whose words code found, and of a `"can_show"`
whose measure and `"shows"` are of its form, and only those are paid; the
outcome's `"parts_not_found"` says of each other entry why, and for words where
code looked: the task statement, and the output of the command the item's
`"seen_in"` names when it names one. Nothing of this refuses the item. An item
already sussed out is fixed, but a later sussing go that names it again adds
the entries it does not hold yet, recorded under `"parts_added"` with their
`"parts_found"`; one that adds nothing is listed under `"not_noted"` with
why. Each item that does not pass is listed under `"not_noted"` with why; the
others are taken under `"noted"`, fixed once sussed out, and a sussing go that
takes none did nothing. An item whose words from the statement are found is
taken on those even when a `"seen_in"` beside them does not hold: that
`"seen_in"` is left out of the item and `"seen_in_left_out"` says so and why (a
real root gave the statement's words and, beside them, the text of the command
it had typed, and the whole item was refused). An item that gives only a
`"seen_in"` that does not hold is refused. To a `"seen_in"` that holds, code
adds what that go's own record already knows: `"command"`, the command carried
out there, and `"file"` and `"chars"`, the file that keeps its whole output and
its size (an absolute path, as `"saved_in"` is, which a command run in the
working folder reads); the model gives only `"go"` and `"text"`. The root's
words say the go best named is one whose command printed the item's own
account of how it is used (a listing, a help text), since that command and its
file then go with the item. Code works out `"tried"`, the goes
whose carried-out command held the mark and exited 0, and `"uses"`. A design may
name `"built_around"` items that spend nothing (an item that spends a limit is
refused there, since every use of it is the root's to make); code hands them to
the designing Episode under `"given"` as `"situation"`, each `{"name", "kind",
"what", "how", "mark"}` and, for an item whose `"seen_in"` holds a command,
`"seen_in": {"command", "file", "chars"}` with `"text"` when it is at most 500
characters (never the root's go, which is not the child's), and its
`"can_show"`, `"covers"` and `"leaves_out"` when it holds them, with `"time":
{"allowed", "elapsed"}`, and hands the same `"situation"` to every run of the
Episode built, whose folder must accept it. So a tool whose statement gives
only a placeholder call, and whose own listing printed its real arguments,
reaches the Episode built around it with that listing's command and file, to be
read rather than guessed. For example, a statement that offers a search tool and a file of cases:
sussing out the tool with the statement's words, using it once, and asking for
an Episode built around it.

A truth can tell about a measure directly (the scorer returns the error
that is the measure) or indirectly, by testing something of the run's on cases it had not
seen: the error the scorer returns for a submission, beside the error the run's
own hold-out test forecast for it, tells how far that hold-out test can be
trusted, and so about every measure the run can test only that way, such as the
error of what is handed in at the end on files the judge keeps. The root's words
ask it to name every measure a truth tells about, either way. Every reader of
which measures a truth tells about (the sheets, so the credit, the summary, the
view and the report) goes through `credit.told_about`, which reads a single name
as a list of one, so a record made before a truth could name several reads as
it did.

**Task scores.** A measurement reaches a measure only as a task score, a row, and
every row carries one of three ways of learning:

- `"observed"`: the task's own truth returned it, as the scorer returns the error
  of a submitted tokenizer. What a truth returns is often a file or a long
  listing, and the number that bears on a measure is printed by a later command
  that reads it: a submission's scores come back in a file, a later command
  reads the file and prints their mean, and that mean, entered with the truth's
  name, is observed. So is a score a later command works out by comparing what
  a truth returned for new cases with what the run's model wrote down for them
  before asking: a test of the model on cases it had not seen, the nearest the
  run has to a judge's hidden cases, where a score over hold-out parts of data
  the run already had is calculated and can differ widely from it (the sheet's
  `gap`). A number worked out from anything but what a truth
  returned (a model of the run's own scored on a hold-out part of data it has)
  is calculated, and entering it as observed makes the sheet say the task
  returned what it did not;
- `"calculated"`: worked out from what the run has, as a model scored on a
  hold-out part of data the run has;
- `"simulated"`: produced by running a model the run built of what the task
  would return, as a program that imitates the scorer.

A task score comes from a built Episode's report, read by `read_from_child`
through `report_reading.read_report` (above): in row form `{"measure", "value",
"go", "shown_by": {"command", "line"}}`, as one measurement
(`single_measurement`); or as the filled sheet of the test that measured it,
`{"measure", "sheet", "go", "shown_by"}`, where `line` may be a list of the
lines that hold every measurement the sheet was filled from. The root takes the
row from the report and checks what the report itself holds: that the line
holds the number worked out and not written in the command's own text. It reads
no go of the child for it. The
child measured, so the child graded: the root never fills a sheet from a
child's numbers. A library test's sheet is taken when the lines under its `shown_by` hold
every measurement it was filled from, worked out and printed, and it is what
the library's grader gives for them (the grader is called only to compare); a sheet of a
grader the built Episode's folder holds, for a kind of result no library test
covers, is taken when the lines under its `shown_by` hold every number it was filled
from and it holds
every part of its form (`test`, `measured`, `value`, `certainty` from 0 to 1,
`certainty_how`, `assumptions`), and its row is marked `"graded_by"` that
Episode's own grader. One measurement given twice, alone and as the sheet it is
part of, is counted once. Any other is listed as written with what would count.
It is simulated when the row says `"way": "simulated"`, calculated otherwise; a
child never asks a truth. Beside the rows, what the root takes holds what the
report found, could not settle and needs, as it came: the runner has already
checked that every asked piece stands in found or in not_settled.

Credit is not a step the root has to remember: task scores register by
themselves, and the root chooses only whom it trusts. A built Episode's rows
count only for the measures the root connected it to (`connect`, at any go of
the run, so connecting counts the rows its earlier runs brought too; every
later run's count with no further step). Until then `internal_summary` keeps
them apart, under `"not_connected"`, and they move no credit. The view shows,
under `"episodes"`, the measures each built Episode is connected to and, for
each other measure it brought rows for, each score it would register with its
run, and how each of its runs ended (its own stop, or failed with the words
why), worked out by code, for the root to judge whether to
connect it. When a connected Episode's run fails, or its report holds no traced
score for a connected measure, it registers nothing for that measure, and its
`"last_run"` says so and why under `"registered_nothing"`.

The root's own commands register by themselves too. A `carry_out` that names
`"measures"` registers, on its own go, for each measure named, the number of the
last line the command printed that holds a JSON object `{"measure": <its
name>, "value": <a number>}` (other keys ignored), as one measurement, through
`task.entered`, the very check an enter's entry goes through: the number worked
out and printed by the command, not written in its own text. Each requirement
named stands `not_looked` on it, as on an entry that says nothing of it. A
measure named that registers nothing (no such line, a value that is no
number, or a number only written) is listed in the go's outcome under
`"not_registered"` with why. Only the measures named are read: printing a built
Episode's report, which holds row forms, registers nothing of it. Or a task score comes from an `enter`, which
stays for a test of several measurements and for `"meets"`: when an enter's row
is of the same go and measure as a row a `carry_out` registered, it stands in
that row's place, one measurement counted once. Each entry names a measure, a
statistical test (`single_measurement` when left out) and that test's
measurements. A measurement counts when `printed_in` finds the carried-out
command printed it worked out, not written in its own text. When every
measurement of an entry counts, the test's grader fills its sheet and the entry
becomes a row holding that sheet; any other entry is listed under `"written"`
with one sentence for each measurement that does not count, ending with what
would (for example, "the command of go 19 did not print 2; carry out a command
that works it out and prints it, then enter from that go"). An entry may also hold `"meets"`, which says, for the
subject, for each condition and for each `handed_in` entry by its name, either
`{"go", "text"}`, the go of a carried-out command and words copied exactly from
what it printed, or one of the words `nothing_there` (looked, and it is not
met), `not_looked` or `could_not_look`. Code looks for the words in that go's
output and not in its command's text; where they are found the requirement is
shown met, with the go, the words, the command and the file that keeps its
output (`"shown_by"`). A requirement the entry leaves out is `not_looked`,
written by code, and words that are not found show nothing; neither refuses the
entry. From the second time in a row that the subject or a condition is not
shown, the reason said for it ends with what the trouble might mean: the
evidence may not meet it, or it may have been named or read wrongly, and then
no line will show it. It points to the outlet: before the task was read again,
`read_requirements`; after, by what code finds, either that every reading
holds this requirement, so it is the evidence that does not meet it, or which
readings do not hold it, to choose between with `take_reading`. The count starts
again once the requirement is shown. The model's own `"meets"` is kept beside what code read of it, under
`"meets_said"`. The way of an enter
is calculated or simulated as it names. When the step asked a truth it is
observed, whatever the model said. An enter may also name `"truth"`: a truth
whose returned results the step's command read. Code checks what it can, that
the truth was named at the start and that a step that asked it with exit code 0
was carried out at or before the entered step; the way is then observed, the
rows hold that truth's name, and the enter spends nothing. Observed for a step
that asked none with no truth named, or a truth not named at the start or not
asked by then, is an answer that could not be used: a go that did nothing, whose
`why` says what would be taken, so the estimator leaves it out rather than
reading it as an enter that gained nothing. A carried-out step spends what its
`"spends"` names, or 1 of its truth's limit, and only when its exit code is 0.

**Credit: `root/credit.py`.** One total, the root's overall progress, of three
kinds of credit, each scored on its own principle, and what the Episodes it
built are worth, for no order of choices; the kinds are a breakdown of the
total, there so the root can weigh one choice against another. Sussing credit
pays for what the root has sussed out of its situation: an item weighs 0.5
once sussed out and 0.5 more once a command has used it, and each part whose
words code found weighs 0.25 more (`"part"`, read from `"parts_found"`): of an
item, its `"can_show"` for each measure, its `"covers"` and its `"leaves_out"`;
the subject, once, each condition, each `handed_in` entry, and the judge. The situation's share is `1 - 1/sqrt(1 + held)`, and its
sheet says what one more part adds (`"a_part_adds"`), and under
`"subject_and_conditions"` the weight and number of those parts. With one
measure of weight 1 named (scale 3) and nothing else, a subject and two
conditions bring the credit from 0 to 0.092; an item sussed out beside them
brings it to 0.122, and that item's `"can_show"` for the measure to 0.134. Nothing else of the credit
reads these parts: what is a result and what is required is the built
Episode's own business. Task credit pays for the task scores its measures
hold. Forecast credit pays for a task score worked out ahead of the truth, by
how accurate it is expected to be and, once a trial has returned the truth, by
how accurate it was. What the Episodes built are worth is made as the
situation's part is. A revision stands on the line of the Episode it revised,
and a line counts its best design share (`designed_share`, read from the shares
its design's report gives for each level of its tests, 0 for a design that
failed). The design's tests set the most a line can be worth, 0.5 times that
share (`"designed"`), and the line earns it as its runs bring back what was
asked: it weighs `designed * best design share * (design_alone + (1 -
design_alone) * brought)`, `design_alone` 0.2, where `brought` is the share of
the pieces asked of the line's Episodes (every piece a report held under
`found` or `not_settled`) that a run brought back under `found` as the found
thing itself, neither an outcome word (`report_reading.outcome_of`) nor empty.
A failed run brought nothing and asked nothing; a piece counts once on a line,
by its name, whichever run or revision brought it; and a line keeps the best
`brought` it has stood at, so a later run that asks a new piece and does not
find it lowers nothing. The root looks nothing up to confirm a found piece. So
an Episode never run weighs a fifth of what its design says it can be worth, one
whose runs brought back every piece asked weighs all of it, a design of the same
Episode again adds only what it improved, and nothing in this part falls. Its
share is `1 - 1/sqrt(1 + held)`, and its sheet (`episodes_sheet`) says what the
design of a new Episode at full share adds on the go it comes back
(`"a_full_design_adds"`) and what runs of the Episodes built would add by
bringing back every piece asked of them not brought back yet
(`"pieces_found_add"`), the two a design is weighed against a run by. With `c` what
the measures hold over their `most` (0 while none is named), `s` the situation's
share and `e` that of the Episodes built, the credit is `scale * ((1 + c) * (1
+ s) ** 0.25 * (1 + e) ** 0.25 - 1) / (2 ** 1.5 - 1)`, `scale` being `most`, or 1
while no measure is named: no part erases another, together they earn more than
each alone, and the credit is `most` only with all full. With one measure of
weight 1 named and one item sussed out and used, no part of either counted,
the credit is 0.109; a first
design at full share adds 0.02 on the go it comes back, runs of it that bring
back every piece asked add 0.055 more, and a revision of it at no better share
adds nothing. The summary's `"held"` is the
credit and `"measures_held"` the measures' part. Each measure has a sheet with a
column for each way of learning. The observed column counts only for a measure a
truth names (the sheet's `told_by` lists those truths); for any other measure an
observed row counts as calculated. The sheet shows `stands_at`, the latest value
of the task scores that move the measure, beside the measure's `without_work` and
`target`, so a value entered in another unit than the measure's own (a share for a
measure that is a count) shows where it is read. A task score is a row's way,
test, value and certainty, and the same again adds nothing. A task score weighs
its certainty times the share of it that counts for what it shows of the
requirements named, the subject, each condition and each `handed_in` entry. A row
the run worked out itself (calculated or simulated) by an enter counts by the
share of those requirements its `"meets"` shows met (`credit.shown_share`),
each requirement not shown met counting the setting `nothing_shown_counts` (a
quarter), so a row with nothing shown counts for a quarter of what one with all
shown does. A row entered as
observed, which a truth of the task returned, counts whole, and so does a row that
holds no reading of requirements (none was named, or a built Episode reported
it). The sheet's `"requirements"` part says, for each requirement named, what
shows it met in the latest row that shows it (the go and the words), else the
word the latest row gave, with `"rows_showing_it"`, how many rows show it met of
how many hold a reading of it. The sheet's `"established"` part says how far the
measure stands toward its target, from 0 to 1: the highest, over the rows that
move it, of the row's progress (how far its value has moved from `without_work`
toward `target`) times the row's weight in its column; it holds that row's
`score`, `progress`, `weight`, `certainty`, `requirements_shown` (the share
shown met) and `not_shown` (the requirements it does not show met), `test`,
`way` and `go`, and is 0 with no score while no row moves the measure. The stop
rule reads it (below). Each statistical
test states how certain its sheet is in its own way (`TESTS` names each test's
interpretation beside its grader, read for the measure's way from
`"without_work"` to `"target"`): scores over splits and a count out of a number
tried from their own range, never below one measurement; one measurement states
0.5. A task score weighs its certainty; the scoring sheet combines certainties
and never reads a test's range.

On a measure a truth names, a calculated or simulated task score is a forecast of
what the truth will return. Until the truth has returned a value for that measure
from a go later than the forecast's, it weighs its certainty, its expected
accuracy. Once an observed task score of that measure exists from a later go, it
weighs its accuracy in place of its certainty, `credit.accuracy`: `1 -
|forecast - returned| / |target - without_work|`, never below 0 nor above 1,
compared with the first observed task score brought after it, the trial it was
a forecast for. A forecast brought after the latest truth has none yet and
keeps its certainty; on a measure no truth names nothing changes. The sheet lists
each forecast compared under `"forecasts"`, with its value, way, the truth, what
it returned, the gap (returned less forecast) and the accuracy, so the root sees
how its forecasts have done. A forecast of 0.372 on a measure running from 1.1
down to 0.3, with a later truth of 0.344, weighs 1 - 0.028 / 0.8 = 0.965; one of
0.877 on a measure from 0 to 0.52 with a later truth of 0.278 weighs 0. So the
credit can fall at the go a truth shows a confident forecast wrong: a
`scores_over_splits` forecast of 0.877, certainty 0.99, on that measure, answered
by a truth of 0.0, brings the credit from 0.060 to 0.038. The yield estimator
registers that go with its change in credit below 0, and reads the change in
how far each measure is established as it is, whether above or below 0 (below).

A column's `knowing` is `1 - 1/sqrt(1 + held)`, `held` being the sum of its
task scores' weights. The columns combine as an offset product, `(product of (1
+ K * knowing) - 1) / ((1 + K) ** columns - 1)` with K = 1, so an empty column
erases nothing and task scores in several columns earn more than the same in
one. `moving` is how far observed task scores have shown the measure toward its
target when a truth names it, otherwise calculated ones; simulated ones never
move a measure. The `gap` is the latest observed value less the latest calculated
one (else simulated). How far `moving` counts is the sheet's `counts`: what the
task itself returned counts in full (`counts` is 1 for a measure a truth names,
moved only by observed task scores); what the run worked out itself counts as
far as the measure is known (`counts` is `knowing` for any other measure), so that
one number of the run's own cannot mark a measure reached. `moving_counted` is
`moving * counts`. What the measures hold is the sum over measures of `weight * (2 *
knowing + moving_counted)`, at most three times the sum of the weights, for
measures fully known and fully moved. Each column also holds `pieces`, `held`,
`knowing`, `latest` and `a_new_piece_adds`: what the credit would gain from one
more different single measurement in that column, where the measure and the
situation stand unchanged (`weight * (2 + moving) * (knowing with that column's
held raised by 0.5 - knowing now)` for a measure no truth names, and `weight * 2 *
(...)` for one a truth names, times `per_held(s)`, the slope of the credit in
what the measures hold, worked out by the sheet code itself, so it is what the
credit pays), and null for a column left out. The situation's sheet says what
one more item and the first use of an item would add. It leaves out any further
moving the task score shows, which depends on its value, so before its first
observation of the task's own truth the root still sees what the sheet would pay
for filling that empty column.

For example, with `error_on_heldout` and the scorer above: five hold-out splits
that scored 0.21, 0.18, 0.24, 0.20 and 0.23, entered through
`scores_over_splits` with each entry showing the subject met, give a calculated
task score, what the measures hold 0.08 and, with nothing sussed out, credit 0.044; a simulated 0.19 brings the credit
to 0.08; a submission the scorer returned 0.23 for brings what the measures hold
to 1.18 and the credit to 0.645, with moving (1.0 - 0.23) / 0.85 = 0.91,
counted in full since the scorer returned it, and a gap of 0.23 - 0.212 =
0.018 (the two earlier task scores, now forecasts its trial answered, weigh how
accurate they were, 0.98 and 0.95, in place of their certainties 0.93 and 0.5);
with one tool sussed out and used once beside
those, the credit is 0.797. Entering that 0.23 again adds nothing. Two hold-out
scores of a run's own model far above the target, on a measure no truth names,
make it known 0.11 and so count as moving it 0.11 of the way: the measures hold
0.35 of 3, where counting the whole move had given 1.22.

**Yield estimator and stop: `root/yield_estimator.py`.** The stop reads, for
each measure the root named, how far it is established toward its target: the
sheet's `"established"` (above), from 0 to 1. The record the root is shown holds
it after each go under `"established"`; the record the stop rule reads holds
whole outcomes, and it is worked out of them through
`internal_summary.established_by_go`. Every go is
registered. A go on which nothing could happen (its request refused before it
reached the model, a choice that could not be used, a view too long to send)
names no choice: it is a go that added nothing, counted as a zero with its
seconds.

Each measure has its own estimator, the library's completion estimator
(`episode_support/completion.py`, as the designing Episode binds it) on
that measure's established, from 0, with the target 1. Each registered go is an
observation of the signed change in established it made, a zero included, at the
real time it ended. That time is read from the `"seconds"` the runner hands with
each entry of the record: the run starts at 0, and each registered go's end
stands at the sum of the seconds of the registered goes through it, so a pause
of a run that was cut off and continued never counts and a child's run counts as
the time it took. The estimator reads time in the mean real time of one
observation over the history, never in the length of the first go. It forecasts
what the next go adds as a band, `"expected_next_gain"` and `"upper"`, limited by
what is left to the target and exactly 0 at the target. A forecast that is not
known (a record whose goes hold no seconds, a fit that cannot be made) is no
zero and never a stop.

A measure says stop when its band is known and its upper bound is at or below
`continuation_cost` (0.005): it is fulfilled, either because it stands at its
target (`"at_target"`, the forecast then exactly 0) or because it has stopped
moving for long enough that more is unlikely (`"stopped_moving"`). Otherwise it
is lacking. That a measure has stopped moving is read from the goes made, and
goes of one way of working say nothing of another: 36 searches by hand that
found nothing once stopped a root at nothing established, with no Episode ever
built. So short of its target a measure says stop only when no way of working
is left (`"ways_left"`): of work by hand, having an Episode built and running
one, each that is open and can be chosen is expected to add,
with one more go, no more than `stopped_paying_share` of the starting value
(below). A way never tried stands at the starting value, so a root is never
stopped short of its target with a way of working it can choose untried. A run
can be chosen once a design that did not fail is in the record. `uncertainty_alpha` (0.05) sets the certainty of the band, and the
`SETTINGS` are `continuation_cost`, `uncertainty_alpha`, `first_share`,
`first_share_goes` and `stopped_paying_share` (all three below), each to be tuned. `continuation_cost` sets how long the root goes on without
gain: with goes of equal length, about 35 from nothing established and 25 from
0.8.

The root is stopped when every measure it named says stop, and never before a
measure is named. It is also stopped once the time the task allows is known and used up.
No choice of the root's model stops it and nothing counts goes. `fit` gives
`"fitted"` when a measure is named and a go is registered, and its
`"expected_next_gain"` and `"upper"` are the largest over the measures whose band
is known, 0 when none is; `"measures"` holds each measure's line (established,
band, whether it is known and why not, what is left to the target, whether it
says stop and how it is fulfilled, and the way of the latest go that raised it).

Each way the root works by, `"observed"`, `"calculated"`, `"simulated"`,
`"child"`, `"situation"` and `"design"`, and its work by hand, the
commands it carries out and the entering of their task scores
(`"by_hand"`), has its own record, for steering only and never the stop. An enter
is an attempt of the way it names, a run an attempt of `"child"`, a design of
`"design"` (what the designing Episode earns is part of the credit, so those
goes add to it), and sussing out an item
and a carried-out command that was the first use of one (its outcome names it
under `"first_use_of"`) attempts of `"situation"`, which uses nothing up; other
registered goes are attempts of no way. The record of a way holds its goes, how
many added credit, what they added to the credit (credit after less before, a
zero and a fall included), what they added to each measure's established, and
what one more is expected to add, `"expected_gain"`. That is the accumulation
formula of the library (`episode_support/accumulation.py`) on the way's
own goes, with what was left to earn before each of them and what is left now,
starting from `first_share` (0.25) of what was left before its first go: a way
that keeps earning nothing loses what it is expected to add, and one that
earned lifts it. The starting value stands for `first_share_goes` (2.0) goes,
where the library's stands for one, so the root's estimator writes the formula
out: after n goes that added nothing a way stands at `first_share_goes /
(first_share_goes + n)` of where it started. A search by hand adds nothing
until it finds what it looks for, and a way that never gained is read as
stopped paying (below) after 50 goes. Time is real here as it is for the stop:
each go counts for the time it took, in goes by hand (its seconds over the mean
seconds of a go by hand; one where either is not known), so having an Episode
built for as long as thirty goes by hand take, with nothing added, counts as
thirty goes that added nothing. A way never tried is expected to add what that starting value
alone gives, `first_share` of what is left now, and is shown as not yet tried;
a way that is closed has no expectation and is shown closed, with why. Each way
also has the seconds one use takes, the goes leading up to it included.

A way has stopped paying when it is open, has had a go, its last go added
nothing, and what one more is expected to add is under `stopped_paying_share`
(0.05) of what the best other open way is expected to add. The numbers alone
moved no choice in replays of recorded goes, so the view then ends with two
plain lines made from them: how many of that way's goes in a row added nothing,
with "Do not carry out another command like those on this go.", and "Choose one
of:" with the ways still open. Nothing is closed or refused by code: the choice
stays the model's.

A way is scarce when it spends a limit of uses: observed, when a truth it asks
spends one. Uses left are the limit less what the carried-out steps spent. A free
way, and work by hand, is open unless the time left is known and less than one
use of it has taken. The scarce way is open while it has uses left and any time
is left, however long a use has taken.

A scarce use costs what waiting could still add. While no free way has an
expectation yet, that is taken at its most (what is left to earn, in the
share of the time allowed that is still to spare), so a run's first scarce uses
are its dearest and are not free for want of an expectation. The time to spare
is the time left less the time the remaining scarce uses need. Each open free
way is expected to earn, with each use, the share `q = expected_gain /
left_to_earn` of what is left, so the `n = time_to_spare / seconds_per_use` of
its uses that fit could add `left_to_earn * (1 - (1 - q) ** n)`, never more
than what is left. The best free way is the one that could add the most, and
one scarce use costs that divided by `uses_left`: never more than
`left_to_earn / uses_left`, more with more time to spare, less with more uses
left. With no time limit named, `n` is 1. No time to spare makes a scarce use
free, and then a free use costs the share of what a scarce use is expected to
add that its time would have gone to, a share never above the uses left. For
example, with 2.0 left to earn, 3 submissions left, 7200 seconds left and a
submission taking 600, the time to spare is 7200 - 3 * 600 = 5400 seconds; if
the best free way is expected to add 0.06 in 600 seconds, `q` is 0.03, 9 of its
uses fit and could add 2.0 * (1 - 0.97 ** 9) = 0.48, and one submission costs
0.48 / 3 = 0.16. With 1800 seconds left there is none to spare and a submission
costs nothing. Cost weighs the ways against each other and never enters the
stop.

`since_credit_rose(record)` gives the registered goes and the seconds since the
credit last rose.

**What the root is shown.** What its next choice needs and no more, however
much the model could take; the record keeps everything whole, and history is
positions: where each thing is kept and how long it is. Always whole: the task
statement; its measures, the subject, the conditions and what must be handed in,
limits with what is left, and truths; each measure's sheet in compact form (each
column's task scores, knowing, latest and what one more would add; the
measure's knowing, moving, counts, moving_counted, gap, where it stands beside
its target, each forecast its trial has answered, and, once a task score the run
worked out reads them, each requirement named with what shows it met or its
word; how far the measure is established, with the score, progress, weight,
certainty and requirements shown met and not shown it is made of; what the stop
reads for it in one line, `"stop_reads"`, what the next go is expected to add to
how far it is established and at most, against `continuation_cost`; and either
`"fulfilled"`, at its target or no longer moving, or `"lacking"`, with a list of
what it lacks, each a different thing to do next: a task score where none moves
it yet, a better score, more certainty for the score it has, evidence that it
meets a requirement not shown met, or the result shown handed in for a `handed_in`
entry not shown met; and, when the task names a time, the time left and how many
more uses of the way that last moved the measure fit in it, at that way's
seconds a use); the situation, each item with what it is, how
it is used and how many times it was, what it can show for each measure, covers and leaves out, and for one seen in what a command printed, `"seen_in"` with that go, its
command and the file keeping its whole output with its size; its `"credit"`, `"since_credit_rose"` and `"by_hand"` (above); each way with
its goes, how many added credit, what they added to the credit and to each
measure's established, the seconds they took, and, under `"one_more"`, what the
yield estimator expects of it (`"expected_gain"`), its cost, uses left and the
seconds a use has taken, with `"not_tried"` beside them for a way never tried,
whose expectation is its starting value alone; or `"cannot_yet"` with why and no
expectation for a way that cannot be chosen yet (running a built Episode before
one is built); or, for a way that is closed,
`"closed"` with why; and beside them
`"time_left"`;
`"episodes_sheet"`; and the last
go's outcome, each long text cut as every text is (a carried-out command's
output stands once, under `"carried_out"`). Of its own past work it is shown
no history of goes: a history cut to the latest few lets a step be made again
as soon as it drops out of view (in a recorded run of 82 goes the root, shown
its latest three commands whole and every older go as one line, repeated
something done at 46 goes, 42 of them re-reading what had dropped out of view
or been cut). It is shown what it has tried (`task_tried.py`), worked out by
code from the outcomes on every go: under `"tried"`, one line for each distinct
thing, the latest tried last, a repeat raising a count and adding no line, with
how many times and at which goes, what came of the latest try, and what its
goes added to the credit; under `"kinds"`, one line for each kind of step with
its goes and what they added, so a kind of effort that has stopped adding is
seen at a glance. A carried-out command is keyed by what code can tell from it,
with the working folder as it stands (`RECOGNISERS`): a command that only reads,
by the files and folders it names that exist, so one file read with sed, then
cat, then grep is one thing, and a kept output of an earlier go by that go; a
command that runs a script file, by the script; one that only writes files, by
those files; any other by its own text, spacing ignored. A file a command wrote
stays with the list: its line says its size on disk and the go that last wrote
it. An output of at most `INLINE_PRINTED` (400) characters stands in its line,
so what a quick question of the machine found is never out of view; a longer
one is named by its size and the file that keeps it. Under `"carried_out"`
stands what the commands printed, each whole, while those outputs together fit
`PRINTED_SHOWN` (24,000 characters, and at most four of `"shown_text_chars"`):
the latest output of each distinct command, so that a file read in parts keeps
every part read (a view that kept only the latest part left the root reading
its script again at 15 of 16 replayed asks, and none of 16 once the parts
stayed). An output that no longer fits beside the newer ones gives way whole,
never cut shorter; only the latest command's, always shown, is cut when it
alone does not fit, where the cut says how many characters it leaves out, which
file holds the whole output and that a command over that file, such as
`grep -n` or `sed -n '120,180p'`, prints any part of it. An entry's `"from_go"`
may name any go on which a command was carried out, shown or not. Then one line
each: a
task score (measure, value, range, test, certainty, way, go, and how many of the
requirements named it shows met), and a built Episode
(what it was built around, its needs by name, how many times it ran or
that it never ran, the measures it is connected to (`"connected"`) and, for
each other measure it brought task scores for, each score it would register
with its run (`"not_connected"`), with how each of its runs ended
(`"runs_ended"`), its design as the designing Episode reported it (the share
of each level of its tests, and `"ready"` with what showed it or `"not_ready"`
with the parts that fail and how); and its latest run, every asked piece whole and as it came (the found thing or the
word for how it came out), what it says it needs, the task scores it brought and
`"credit_added"`, the credit that run added to the root's, and under
`"registered_nothing"` each connected measure it registered nothing for, with
why; how that run ended,
`"last_run_ended"`, with `"by"` (its own stop), `"seconds"` and
`"after_last_gain"`, the share of those seconds after its credit last rose, and
nothing more; under `"as_it_stands"`, every run of its folder since the go that
designed it (a folder never changes under its name, so all of them ran the same
folder): the credit each of their goes added (`"added_each_time"`) and, of those
that added nothing, how many, at which goes and every line their reports said
(each asked piece not settled with why, each need with why, or how it failed),
each line once with how many of them said it, most said first, never cut; when
some added nothing, `"send_back"`, a design choice holding its name in
`"revise"` and all of that in `"went_wrong"`, which the root completes with a
new name, what to settle, the needs and what is known if it chooses to have it
revised; and `"worth"`, its design's share). What the yield
estimator expects is its own `fit` on the record the stop rule read, with this
go added as begun (`as_of_now`).

Every output of the root's own commands is kept whole as a file
(`task_saved.py`), in the run's state folder, `<state_dir>/saved`, which the
view names once under `"saved_in"`: the output of the command of go n as
`go_<n>_output.txt`, its place and size in that go's outcome under `"saved"`.
A built Episode's report is not kept there: its asked pieces are shown whole in
the view. The state folder lies under the directory
the run's record is kept in, which every benchmark wall binds at its own path,
writable, beside the working folder the commands run in, so a command there
reads these files by the path the view gives. A root that wants an older output
reads its file with a command.

**Keeping the view within what the model can take.** Behind that, when even
the compact view is longer than `"whole_view_chars"`, it is shown shorter,
oldest first within each kind (`task_shorter.py`): the outputs of the things
tried longest ago are no longer shown, each whole, all but the latest
command's, which stays if only by its first and last lines; the latest reports
of built Episodes come down to one line; and the oldest lines of what was tried
and of task scores are gathered into one line each. Every shortened
place says so and how the whole is had again, and a `SHOWN SHORTER` part lists
what was cut. When the service still refuses an ask as too long, that go does
nothing (the estimator counts it as a go that added nothing), and the next view is brought
under half of what was sent; the size is kept in the outcomes, so a continued
run does the same.

**Leaving out what the service refused to carry.** A firewall in front of the
model service may answer HTTP 403 with a block page of its own when a
request's text reads to it like an attack on a web site, and ordinary code can
(a line that compared a count, defaulting to 0, to 0 and added to a score was
refused). `ask_model` raises `RefusedByFirewall`, a `RequestRefused`, for a 403
whose reply is a page and not the service's own JSON error; the service's own
403 is still `ModelUnavailable` and stops the run. A request that passed and
the next that is refused differ by what the go between added, so when the
root's or the designing Episode's own ask is refused this way the go does
nothing (a go that added nothing), says why under `"refused"`, and lists under
`"left_out_goes"` the go before it; each refusal in a row leaves out one go
further back, and with none left the Episode's run fails, a child's parent
getting `"failed"` with the reason and never the refused text. From then on
what those goes added (command text and output, file text, what a read or
search returned, what checks saw and graders quoted, a report) is replaced
in the view by one line saying it is not shown, that what the go did is whole
in the record, and how to have it again; what code works out (measures, limits,
truths, sheets, credit, what the yield estimator expects, checks passed, graders' counts) stays. The
summary gathers every outcome's `"left_out_goes"`, so a continued run shows the
same view. Nothing is reworded or re-encoded to get past the refusal.

Its report offers `measures`, `held`, `situation`, `limits`, `truths`,
`elapsed`, `ways`, `episodes_built`, `carried_out`, `held_back`, `cut_off` and
`unsettled`.

## The designing Episode: `root/design_child/`

The root's own child, which writes and checks one Episode folder. Its message
gives `settle`, `needs` (the root's list of needs, each `{"name", "what", "for"}`
and `"measure"` for a task score for one of its measures), `known`, `directory`
and `name`, and may
give
`revise`, `went_wrong`, `measures` (the measures the root counts, by name and
meaning), `subject` (the words of the task statement naming the particular
thing every result is about), `conditions` (each condition on what counts,
`{"name", "quoted_from_task"}`), `situation` (what the Episode is to be built around, each `{"name",
"kind": "tool" | "data" | "other", "what", "how", "mark"}`, and `"seen_in":
{"command", "file", "chars", "text"}` for an item the root saw in what a command
printed, and `"can_show"`, `"covers"` and `"leaves_out"` when the item holds
them, which its `read_from_parent` keeps), `time`
(`{"allowed": seconds or null, "elapsed": seconds}`) and `pass_in` (what the
root would give the Episode under `"given"` when it runs it, with real values;
the real go of each version, every try and the scripted goes are sent them,
beside what code adds, and what code adds wins on a name both hold). Its `TOOLS` bind
`ask_model`, the four file tools, `look_up_examples`, every check,
`passes_on_what_matters`, `tests_after_change`, `grade_all`, the clock as
`"now"`, and `save_version`, `attach_evidence` and `tie_real_runs` from
`version_tree`. It is a parent too:
its `msg_to_child` and `read_from_child` serve its real goes and tries. Every go's outcome, whatever it did, holds
`"started"` and `"ended"`, the clock's readings when the go began and when its
step had finished; the model is not shown them.

**A go.** The model chooses, with `ANSWER_FORM`, one step. Its form requires
`choice` of every answer and, in the `anyOf` branch each choice falls
in, the pieces that choice's check requires (`REQUIRED_PIECES`: a write's
`file` and `text`, a patch's `file`, `old` and `new`, a read's `file`, a
search's `pattern`, a lookup's `about`, a check's six made-up inputs, a
replay's `settings`, a try's `bound` and `why`); and code carries it out with the
file tools, or, for a try, commissions a real run; it runs no command
itself. Any answer may also hold `"open"`, the part of the folder the next go
shows in full, and `"version"`, the number of the version to work from
(below); a name that is no part, or a number that is no version, refuses
nothing, and the next view says so in one line:

- `write`: one whole file of the folder (`"file"`, a path inside it, and
  `"text"`); a path outside the folder is an answer that cannot be used.
- `patch`: in one file of the folder, the exact text `"old"` replaced by
  `"new"`; when `"old"` is not there nothing changes and the error is shown on
  the next go.
- `copy`: one file of the library (`"file"`, its path inside
  `function_library/`, such as `yield_estimators/stop_rules.py` or
  `episodes/<name>/credit.py`) copied into the folder
  with the library modules it imports, as Tools says (`"to"` puts it
  elsewhere in the folder); a file the folder already holds is kept. It changes
  the folder as a write does and is recorded as one (`"did": "write"`, with
  `"copied_from"`), so its tests, checks and graders follow, and the list of
  what was tried names it as a copy. A copy in `support/` that is still the
  library's as copied is shown as one line, and once changed stands whole with
  the tools' part.
- `read`: a file or part of one (`"first_line"`, `"lines"`): of the folder, of
  the working folder (`"where": "working_folder"`), of the example Episodes
  (`"where": "examples"`, read-only), or by an absolute path, as the file an
  item of the situation was seen in.
- `search`: the lines that hold `"pattern"`, in the folder, the working folder
  or the examples (`"where": "examples"`, read-only), in files whose names fit
  `"name"`. No file holds the prebuilt tests, so a pattern that holds the name
  of one is answered with what that test does, one short paragraph a test
  (`task_search.py`): recorded runs showed a designing Episode search its
  working folder for a failing test's name about ninety times across twelve
  runs, finding nothing each time.
- `lookup`: one call of `look_up_examples(about)`
  (`episode_support/example_lookup.py`), which ranks the registered example
  Episodes by the words of `"about"` found in each one's card, words in its
  name, title or subject before words in what it is for, and returns every card
  that matches, the most alike first, each with why it came back and its files, to be
  read or searched with `"where": "examples"`. The first comes with the text of
  its own files besides (`"texts"`; not those of an Episode folder nested in it),
  each line with its number as a read gives it, and they are shown from then on
  as the example files read are (below). In every designing run of a benchmark
  round and in six live runs a lookup was followed by one read a go of the
  files of the example most alike, six to nine goes that earned nothing before
  the first write; one run was ended by its stop rule with nothing written. It
  asks no model. Examples are the library's, in
  `function_library/episodes/<name>/`, each with a card in
  `function_library/episodes/index.json`; an example that is another's child lies inside
  its parent's folder. None is registered at present.
- `check`: the model makes up inputs (`asked`, `given`, `outcomes`,
  `more_established`, `unrelated_pairs` and `records`, and, each of which may be
  left out, `better_pairs`, `improving`, `commands`, `answers`,
  `grader_measurements` and `filled_pairs`, pairs of summaries the second of
  which fills one more need), and code tries the folder with the checks on them.
  Code keeps these inputs and uses them again after every later change.
- `try`: a real run of the version it works from, the Episode's own choice,
  with a failsafe bound the choice itself sets from what it is checking, so
  that a folder that would run on forever cannot hold up the design:
  `"bound"`, `{"goes": n}` (1 to see one go), `{"seconds": s}` (its estimate
  of how long the goes it wants to see should take) or both, and `"why"`, what
  it is checking that sets it. The bound is no constant of code's; a try
  without one, or with one that is not a whole number of goes from 1 or a
  number of seconds above 0, is an answer that cannot be used, refused in
  words that say the try sets its own failsafe bound in goes or seconds from
  what it is checking (`TRY_BOUND_WORDS`). The folder is copied into
  `children.folder` under its name, its files are put in a place of their own
  in the folder's store for the reading of the run (`versions.UNDER_TRY`),
  with the bound beside them, and the go returns a commission of it carrying
  that bound; the outcome says `"source": "try"`, with `"bound"` and `"why"`.
  The runner ends the run between goes once the bound is reached, unless the
  folder's own stop rule ends it first, and the designing Episode is shown the
  run with which of the two ended it and the bound it set, so it can examine
  the log. The run is sent the message the root's code will send a run of it
  (`msg_to_child`, through `run_message`, the function the check
  `needs_come_back` builds its message with, and the pieces of `pass_in`). A
  folder that does not load is not run: the go says so under `"not_tried"` and
  does nothing. A try is an action for the yield estimator.
- `replay`: the folder's stop rule walked again under other `"settings"`
  (values for keys of its `SETTINGS`, put over those it runs under), through
  its own `fit` and `should_stop`, over every recorded real run of the versions
  that share the code of the version it works from: its tries, its real goes
  and the root's runs of the folder (`task_replay.py`, with `settings_replay`).
  Each run is said in one line: how it really ended, where its last gain was,
  and where these settings would have ended it, with the share of what it
  earned that this keeps and of its time that saves; one line sums the runs
  up. A replay cannot show what goes that were never made would have earned,
  so a run that earned nothing shows nothing, and settings that would stop a
  run later than its own rule did are said not to stop it within the record.
  The step changes nothing and adds no credit; its evidence goes onto the
  version it worked on. Settings worth keeping are written to the folder's
  settings file with a write, which is saved as a version like any change.

A write's or patch's outcome keeps what its file tool answered under `"tested"`,
beside `"error"`. After every write or patch that changed the folder the
prebuilt tests that change triggers are made (`tests_after_change`, called
through `tools`, with the folder, the run message above, the files the go
changed and the results kept from the time before; the first time nothing is
kept and every test is made), and the go's outcome holds what came back under
`"tests"`. Then the code checks run:
`folder_loads`, `binds_library_tools`, `a_go_can_adjust`, `needs_come_back`
(with the made-up `commands` and `answers` of the latest check go, none before
it) and, when the message named what it is built around, `built_around_used`
always, and the others on the latest made-up inputs once a check go has given
some, `passes_on_what_matters` among them once it gave `commands`. A read, a
search or a lookup changes nothing and is not checked again; what it returned is in its
outcome and stays shown, for the latest try of each distinct thing, while all of
them together fit `RETURNED_SHOWN` (30,000 characters; past it the ones tried
longest ago are no longer shown, whole and never cut); a read of an example's
file is not among them, since every one stays shown (below). A search returns the
lines it found with their count, and says so when it holds lines back. So the designing Episode's next go is shown,
need by need, which need did not come back and why, from the very message and
reader the root will use. Then the folder is graded as it stands, with the
sheets of the time before (`grade_all`, called through `tools`, so every ask is
recorded), so an element nothing of which changed keeps its sheet. A check go is
followed by grading too. So every go changes or confirms the credit at once, and
the folder handed back has been checked and graded as it stands.

**Versions.** Every change is a version of the folder in its tree
(`version_tree.py`, above), kept in `.versions/<name>/` beside it
(`task_versions.py`, `versions.py`). A step that needs the folder on disk (a
change and its tests, a read or a search of it, a check, a try) works on the
version the answer named under `"version"`, or else on the version worked
from, which code checks out first. After the step, a change that changed the
folder is saved as a version made from the version it built on
(`save_version`), and what the go learned of it (its tests, checks and sheets)
is added to that version's evidence (`attach_evidence`); what a real run of it
showed is added when the run has ended. Then the best-judged version is checked
out again, so between goes the folder on disk holds the best version, which is
what its parent is handed. A version's score is the one the credit gives,
worked out from that version's own evidence alone: a real share is never
carried over from another version, and a version never run counts 0 there.
Versions stand in four tiers, whatever their scores: a version that is ready
(as the report decides it, below); then one that had a real run that did not
fail; then one never run; last one whose every real run failed. A version whose
run failed outright was once handed on over a version that ran. Within a tier
the higher score comes first, and of equal scores the version made last. Once
the design has made a check, a version checked on older made-up inputs, or
before any, ranks below the versions checked on the latest. The model is shown
the versions under VERSIONS OF THE FOLDER, one line a version (what it was made
from, what changed, how many tests fail, what its real runs did, its score,
and which is ready, best and worked from), what was tried from the version it
works from, and a line when its last change scored lower than where it
started. A revision continues the tree of the folder it revises
(`continue_from`); on the first go of a design whose folder holds files no
version holds, those are saved first as the version the design began from, and
the runs of the folder its record holds that no designing Episode commissioned
(the root's runs of it) are tied to the versions they ran (`tie_real_runs`).

**The real go of each version.** The scripted tests play the folder with
made-up tool output; only a real go shows what its model really answers and
what its command really prints. So when a change has been saved as a version
that is whole, of which a scripted go could be made, and that has no real go of
its own yet (`real_go_due.py`), the go that saved it also commissions the real
go of it (`task_real_go.py`, `real_go_request.py`), and its outcome says
`"source": "real_go"`. The real go is a whole run of the folder with no bound:
its commission carries neither `"seconds"` nor `"goes"`, so it runs until the
folder's own stop rule ends it, and how long it runs is set by that rule's
parameters. The designing Episode chooses nothing for it. It is
sent the same message as a try, and its reading is kept on that version, with
the run as it happened (`real_go_shown.py`): for a run of one go, what its
model was shown, by the size of each piece (instructions, text), and answered,
or the words its own check refused the answer with; each command that ran,
how it ended and, by its measure, what it printed (all of it when it failed or
was cut off); what the go added to the summary; and the report it would send had
it ended there. Every call's whole is in the run's `record.jsonl`, and the
text names where, by go and call, so the designing Episode reads the part it
wants with its file tools. A longer run is shown one line a go, with how it
ended and its report; a run of one go says how it ended in its first line too. Which
run each was is kept with its evidence (`"source"`), and the model sees the
latest real go and the latest try of the version it works from under REAL GO OF
THE VERSION YOU WORK FROM. A version
that already has a real go of its own is never due another, so going back to an
earlier version costs nothing. A real run that failed is never handed to
`read_from_child`, so its failure reaches the store at the next go
(`failures_kept`).

**What a try keeps.** When the run has ended, `read_from_child` keeps what
`tests_of_real_run` read of it, with how many goes it made, the seconds they
took, how it ended and the bound it was given (read from its goes and that
bound: its own stop rule ended it when its last go has `"stop": true`;
otherwise the bound did, `"goes_given"` when it made the goes given, else
`"time_given"`), and never the goes themselves. The reading is made
there because what `read_from_child` returns is what the record keeps of the
try: a finished go is never made again, so a continued run takes the reading
from the recorded outcome; a go cut off after its child's run ended is made
again with that run taken as the record holds it, and `read_from_child` reads
those same goes and report again, with no model, clock or command, from the
files of the version the run ran, put in a place of their own in the folder's
store since the folder itself is left at the best-judged version: the same
reading, and the run is not made again. That version is named by the identity
of those files, and what the run showed is added to its evidence. The same way
serves the real go of each version. A run that failed is kept as its failure,
with no real share.

**Credit.** The scoring sheet's credit (`credit.scoring`, worked out in the
summary, so a try moves it too): the latest element sheets, with the code
checks as one more column, the share of this design's checks passed
(`checks_of`, and `own_grader_behaves` when it was made), the share
`passes_on_what_matters` measured as a measured column once a check go gave
`commands` (left out before, never counted as nothing), and four measured
columns `"static"`, `"scripted"`, `"real"` and `"criteria"`, each the share the
tests give that level: static and scripted from the tests after the latest
change, real from the latest real run of that very version; criteria is how far the folder carries what its request hands over (the
subject, the conditions, what must come back, what it is built around) and
whether its report tells apart what its parent must choose between. A level
with no share (its tests not yet made, or no real run) counts as 0.0, not left
out, so a folder never tried does not read as finished. A check not yet made
counts as not passed. A test is worth what it tells about later success, so the
weights (`episode_graders.SETTINGS["weights"]`, settings to be tuned) are 0.5
for each element the graders read text for, 1 for the code checks,
`passes_on_what_matters` and static, 2 for scripted and 4 for real. The criteria column's
weight is worked out so that it is a fixed fraction of the whole when every
column is there (`criteria_fraction` in `episode_graders.SETTINGS`, one third,
to be tuned), and no other column makes up for it. With every column full the
most is 2 ** 18.75 - 1, about 440,871; a folder whose elements and
checks are all full but which was never tested or tried has 2 ** 4.5 - 1,
about 21.6. Each version is scored so from its own evidence, and the design's
credit is the score of its best-judged version (above).

**Yield estimator.** Designing a folder is a job with a finite target, so the
estimator is the library's completion estimator
(`episode_support/completion.py`, `CompletionYieldEstimator`). Progress is
`p = log(1 + credit) / log(1 + most)`, `most` the scoring sheet's with every
column full, the levels and criteria included, so each column adds its own part; it
runs from 0 to 1, and 1 is the target. Every action (a write, a patch, a check,
a read, a search, a lookup, a try or a replay) is observed with the signed rise of progress it made, a fall
included, at its real time: the seconds from the start of the record's first go
to the end of the action, so a quick read weighs as the short time it took.
Time is read in the mean span of an action (`MEAN_SPAN`: the time from the
start to the latest action, divided by the actions so far), not in the span of
the first: a design that opened with a read of one second and then made writes
of a minute each was read as hours without gain, and was stopped on the go of
its last gain. A
go that did nothing is observed as a go that added nothing, with its time, so
a design whose every answer is unusable is fitted and stopped by its estimator
like any other. The estimator
forecasts the next action's gain as a band, limited by the progress left and
exactly zero at the target; the design stops when the band is known and its
upper bound is at or below `continuation_cost` (0.02), at the certainty
`uncertainty_alpha` (0.05) sets. A band that is not known (a record with no
times, a fit that cannot be made) is no zero and stops nothing; only reaching
the target ends such a design. For example, twelve writes a minute apart that
each add 1/30 of the way expect 0.031 with upper 0.128 and go on; if the writes
after them, at the same pace, add nothing, the rule ends the design at the
eighteenth of them; thirty such gaining writes reach the target and stop there.

**What its model is shown.** Nobody else reads the folder for it, and it keeps
nothing between goes but its summary, so every go it is given what that go
needs (`task_parts.py`). A request that held every file whole, every grader's
question and every section of the words was, at go 30 of a real run, about
170,000 characters, most of it about parts the go was not working on. So the
folder is shown as a checklist of its parts: one line for its files as a whole
(how many of the eight every Episode needs are written, and of the two for
children when one is, and which parts have something to address), then one
line a part, with its marker first, then its state worked out by code (written,
loads, where a file does not parse, questions met, tests with something against
it, how many of its tests are not made on the folder as it stands). What a
part's line holds back is what the tests and graders say against it, never its
files: every file of the folder written stands whole on every go (below). The
marker is worked out by code from what the line knows and says no more:
`TO WRITE` when a file of the part is not written; `3 TO ADDRESS` when the
part, open, lists that many things against it (a sentence a test said of one
of its files, a grader's question answered against it, a file that does not
load; for the folder as a whole also a check not passed and a real run that
failed); `NOT ALL SHOWN` when nothing shown is against it but what some tests
or graders said is left out after a refusal; `NOT ALL TESTED` when nothing is
against it but some prebuilt test that reads its files (`folder_tests.TESTS`),
or a grader with a question on it, is not made on the folder as it stands (a
real test counts only from a real run with no change since); `DONE` when
every one is made and nothing is against it. The children's part with nothing
written is `NOT WRITTEN, ONLY WITH CHILDREN`, and the folder as a whole before
any check `NOT CHECKED YET`; a test that waits for the runs of children is one
of a part only while the folder holds a message to or from children. A part's
line once ran to several clauses that all had to be read to tell what was
left to do; with the marker first, the state of every part is taken in at a
glance, and a clause the marker says (not judged yet, no test made yet, no
check made yet, nothing against it) is left out. A line once also said, for a
part not open, what its files define (the names of its functions and constants,
the keys it reads, sets and returns); with every file whole on screen that said
nothing the text does not, and it was dropped. One part is open in full: its files whole,
each line with its number, the graders' questions answered against it with the
lines quoted and why (those answered its way only as a count), every sentence the
tests say of its files with, under a sentence of a test that failed, the lines
of what it saw, the example's file like it when one was read or a lookup
brought it, and, with the
stop rule, the library's entry about its ready stop rules while the folder has
no stop rule or one of its own (`library_entries.relevant_to_design`). The
folder as a whole is a part too: its checks with what they saw, what was
measured, its tests with the share of each level and those not made, the
graders' sheets and the scoring sheet, and the made-up inputs of the latest
check. The message puts the long material first and what the next choice turns
on last: the example files, the folder's other files, the part open, the versions
and the real go, what its reads returned, what it has tried, an answer refused,
what was asked, and the checklist (`task_parts.view`). Laid out so, three live
runs on real design requests had the folder whole at go 13 against 17 with the
checklist and what was asked first, credit at go 25 of about 66,000 against
7,200, and half as many reads and searches. The part open is the one the latest
answer named under `"open"`; without one, the part its step wrote, patched or read, the folder as a whole after a
check or a try, and after a search, a lookup or a read of the working folder
the part that was open. Code imposes no order and refuses no part. The words
are split the same way: each section goes with every go, with the parts it is
about, or under the condition it applies to (the measures a parent counts;
children, when the folder holds a message to or from them), and nothing is
reworded. The words hold what an Episode is, the question, what the Episode is
to be built around and the time when the message gave them (with that the
child's task reaches them through the library's run_command and that the root
hands the child the same list under `"given"` → `"situation"`), the contract of
a folder from `PARTS`, what each check sees, the library tools described from
their own signatures and the first paragraph of their docstrings, and each
element with its questions. Under WHAT ITS
PARENT NEEDS BACK, NEED BY NEED it is shown each need with its measure when it
has one, that the root hands the same list under `"given"` → `"needs"` in every
run's message and asks for every need by name, that the folder offers one piece
per need and its report holds each in found or says under not_settled why not
(a need for a measure being a row in its piece), and that the Episode's credit
follows its needs.
It is shown the measures its parent counts, the subject and the conditions on
what counts, each with that the root hands the same under `"given"` (as
`"measures"`, `"subject"` and `"conditions"`) in every run's message; where the
root holds no subject or no conditions yet, it is told that the root hands them
in every run once it holds any, so the folder accepts them as optional; and each
item with what it can show, covers and leaves out. Its words put to it, for the
Episode it builds, the questions of what a result is: what exactly comes back
as a result; which particular thing each result is about; what in a source
would show that it is that thing and not a similar one; what conditions the
request puts on what counts; and which of the things that come back are
results and which are there only to identify the thing or give context. A
statement read from a source is a candidate until its quote and its conditions
are shown; only then does the Episode's credit count it.
Its words hold no file of an example Episode and name none: what the library
holds for a part (each registered example's file like it with its card's
words, each file kept by a type that serves the part with what the file says
of itself) is read from the library when that part is shown, and the library's
shared functions are listed and described from the library's own files, so an
entry added to the library, changed or taken out changes what is shown and
nothing in GPAL. What a designer is taught about a function or an example
Episode is the library's too, kept as lessons in a fixed place of its folders
(`function_library/<type>/lessons/<module>/<name>/<topic>.py`,
`function_library/episodes/lessons/<folder>/<topic>.py`;
`episode_support/lesson_lookup.py` says the format). With a part open, every
lesson that bears on it is listed, and those pertinent to what is being
designed (their own words hold words of the request, or the folder holds a copy
of their function's file) stand whole; a `lookup` brings back every lesson that
holds words of its request, each whole, with the examples. They show, by smaller examples held as text that are tried
as they stand, a child that grades its own measurements with a
library test and reports the sheet as `{"measure", "sheet", "go"}`, and a grader
of a folder's own for a kind of result no library test covers. Of each check it
is shown whether it passed and why, and what one that did not pass saw when that
is short. Below the part open come the versions and the real go of the
version it works from (above); what its reads, searches, lookups and replays
returned, the latest try of each (above), and of a file read in parts each part
read, once: a part whose lines an earlier part holds adds no second copy; then,
under WHAT YOU HAVE TRIED, a list worked out from its outcomes on every
go, never a history cut to its last goes: one line for each distinct thing tried
(a file written or patched, a file read, whatever lines of it were asked for, a
search by its place, pattern and name filter, a lookup by the examples it
returned, the checks, the tries, the answers that could not be used), with how
many times and what came of the latest (the credit its goes added and the
tests newly met or still failing; a read found, with its lines, or not found;
a search's lines; a lookup, how many files of its first example it brought
whole), the latest tried last, so a read that failed stays there as
failed and a repeat raises a count and adds no line; then one line for each
kind of step with its goes and what they added. Every file of the folder written is shown on every go, whichever
part is open, whole as it stands in the version worked from, each line with its
number: those of the part open with it, the others under THE OTHER FILES OF THE
FOLDER, before the part open (`task_parts.folder_files_kept`); so a read of one
is not shown a second time among what the reads returned. When only the part
open showed its file, a read of another file opened that one's part and took
the first off the screen: three live designing runs, each with every example's
file kept on screen, wrote two to four of eight files and then read two files of
their own folder in turn (one 35 times) until their stop rule ended them. Asked
again live at a recorded go of one, five asks of five read the file not shown;
with the folder's other written file shown too, four of five wrote or fixed a
file. Every
example Episode's file read, and every file a lookup brought, is shown on every
go, whichever part is open, each as its latest read or lookup left it, whole,
with its lines' numbers, a file brought and then read once: the one like the
part open with that part, the others under THE EXAMPLE FILES YOU HAVE READ (A
LOOKUP BROUGHT, or A LOOKUP BROUGHT OR YOU HAVE READ, as they came; THE OTHER
EXAMPLE FILES ... when the part open shows one), the one brought latest last,
right after the folder it writes, before the folder's other files
(`task_parts.examples_kept`). A part's line says of the example's file like it
whether it was read or a lookup brought it. In a round of real runs an example's file was
shown only while the part it is like was open, and a read of an example's file
opens that part, so a read of the example's `task.py` took its `goal.py` off
the screen: 85 designing runs wrote no whole folder, 958 of their 1,600 goes
read again a file already read in the run, and one read each of two files six
times in 19 goes and was stopped with nothing written. Asked again live at a
recorded go of that run, the view as sent and the view with a marker on every
line each had five asks of five read an example's file again; with every
example's file it had read kept on screen, four of five wrote `goal.py`. A
test or check whose message names a line of a file says that line's words with
it (`file_tools.line_said`): in a real run a designing Episode told only
"TypeError at task.py line 160", shown its file without numbers and nothing
of the lines it then read, read around that line 26 times; replayed with the
line quoted and its reads shown, none of eight asks read it again and four
patched that line. Its
words tell how a designed Episode's go is one step: it may ask its model for the
next step with `ask_model` and carry one step out with `run_command` or a file
tool, keeping a whole output in a file and, in its summary, where that file is
and the lines the next choice needs; and that its stop rule is the few lines
of `yield_estimator.py` that bind one of the library's ready rules, which reads
the credits and the seconds of every go, so its task writes nothing for it but
`"nothing_done"` on a go that did nothing.

**Its report** holds `episode`, `ready` and `levels`, and nothing else. `episode`
is the name of the folder; `levels` the share of each level of the prebuilt
tests, from 0 to 1 (null for one never made): static, scripted, real and
criteria. Code decides `ready`, never the model
(`messages/final_to_parent.py`). It is found, with what showed it, when a real
go of the folder as it stands was made and no heavy test (worth 2 or more) of
any level made or kept has a share under 1. Otherwise it is not settled, with
at most three parts that fail and how, heaviest first, each the test's own
sentence with its file; with `not_looked` first when no real go of the folder as
it stands was made or it was changed after its last real go, `could_not_look`
when its real run failed or when the last `folder_loads` check of the version
handed on did not pass (then with that check's own words: which file is missing
or what raised, kept with the version's evidence in `versions.py`), and
`nothing_there` when no file of it was written.
Every check's result, every grader's sheet and the scoring sheet stay with this
Episode, as does the trial itself with what was made up and what it produced.
The root keeps the report under that Episode's `"design"` as facts to weigh,
not a verdict.

## Running a tree and reading its record

A tree of Episodes is launched with one command, whatever the Episodes and
whatever the problem:

    python -m episode_runtime --episodes FOLDER --problem FILE --work DIR --out DIR --model-url URL --model NAME

`--episodes` is the root's folder, read where it stands and never copied;
`--problem` the file holding the problem's statement, which the root gets as
`task` under `given`; `--work` the working folder every Episode acts in; `--out`
the `record_dir` below, which also gets `result.json` once the root has
reported. The same command given again takes up a run that was cut off. Another
problem on the same `--out` is refused, and so is the same one while its run is
going on. `--help` lists the rest (`episode_runtime/launch.py`).

Inside, it calls `episode_runtime/folder_runner.py`, which runs a root folder
and every child it commissions:

    from episode_runtime.folder_runner import run_tree, continue_tree

    result = await run_tree(root_folder, message, record_dir=..., supplies={...})
    result = await continue_tree(root_folder, record_dir=..., supplies={...})

Both return what `run_episode` returns for the root. Under `record_dir` the run
writes:

- `record.jsonl`: every event, one JSON line each, written as it happens.
- `log.txt`: the same events, one readable line each, cut at 400 characters (the
  record keeps them whole).
- `work/`: where the run keeps what it writes. Folders that Episodes build
  during the run are written under it, in `children.folder`; the working folder
  where every Episode acts is the run's `"terminal"` supply.

`run_tree` will not write over a `record_dir` that already holds a record; it
raises `FileExistsError`.

**Reading a record.** Each line carries `event`, `episode` (the path of folder
names from the root) and `run` (an id). The events are `message` (or `continued`
when a run is resumed), `message_refused`, `tool_call` and `tool_return`,
`commission`, `failed`, `taken`, `go`, `credit`, `fit`, `stop` and `report`.
Filtering on `episode` pulls out one Episode's goes, credit, fits and stop
decisions. Filtering on `run` separates two runs of the same child. A child's run
starts with a `message` event that names the run and go that commissioned it
(`parent_run`, `parent_go`) and ends with one `report`, or, when it failed, with
a `failed` event holding the words the parent received. Between them come its
`tool_call` and `tool_return` (`go`, `call`, `tool`, and `arguments`, or
`returned` or `raised`, with `rejected` beside `raised` when it carries a
refused answer), `go`, `credit`, `fit` and `stop` events. A parent's
`commission` event shows what a go commissioned, and each `taken` event what it
took from one child's report. Children run at once have their events
interleaved, each under its own `run`.

**Continuing.** `continue_tree` reads the record back and carries on. It never
makes a finished go again, in the root or in any child.

- A go that had begun but has no recorded outcome is made again, and it answers
  from the record: each time the go makes a call equal to a recorded call that
  came back with a return and has not been used yet (same tool, same recorded
  arguments), it is answered with that return, in the order recorded when
  several are equal, and the tool is not called again. Any other call is made
  live and changes nothing about later matching, whatever the go did before it;
  a call that raised is made live again. However often and wherever a run
  is cut, a call that once came back is never made twice. A call answered from
  the record is recorded again with `"replayed": true`.
- The go's summary carries, under `"interrupted"`, the calls of earlier
  attempts that never came back with a return: those with nothing back, `{"tool",
  "library", "arguments"}`, and those that raised an error that stopped the run
  (a failure of what the run is supplied), the same with `"raised"`: the words. A
  call that raised and did not stop the run (the Episode's own `ValueError` or
  `TypeError`) is not listed. An Episode that carries out a step that cannot be
  undone can see it may already have been taken. The key is absent when there is
  none.
- When a parent's go is made again, the child runs it had commissioned are found
  by their messages. One that had reported is not run again and its report is
  taken as the record holds it. One the record shows as failed stays failed: it
  is not resumed, and the parent's go receives the same words. One that had not
  ended is resumed where it was.
- A changed Episode is a new Episode with a fresh record. A run records, in its
  first event, `"folder"`, the `content_hash` of its own folder. An unfinished
  child run whose folder's files have changed since is not resumed: the
  commission starts a new run. When the root's own folder has changed,
  `continue_tree` refuses with `EpisodeFolderError`, in words that say to start a
  new run directory.
- A last line cut short when the process ended is dropped. A line that is not
  JSON anywhere else is refused with `EpisodeFolderError` naming the line.

New events go into the same record and the first of them is `continued`. A
record whose root had already reported gives back that report and nothing runs.
It raises `FileNotFoundError` when there is no record, and `EpisodeFolderError`
when the record holds no root run.

**Following a run, and words sent to it.** The runner offers, beside
`run_tree` and `continue_tree`:

- `recorded_runs(record)`: the runs a record holds, read as continuing reads
  them, without changing it.
- `RecordTail(record).read()`: the events written since the last read, whole
  lines only, each event once; a line still being written is handed at a
  later read.
- `event_line(event)`: the readable line `log.txt` holds for an event.
- `send_to_run(record_dir, episode, said, by=...)`: a further message to the
  latest run of `episode` that has neither reported nor failed, written to the
  record as a `message` event holding `"said"` (the words as given), `"by"` and
  `"after_go"`, where a run's opening message holds `"message"`. Reading a
  record back skips these, so they change neither continuing nor what
  `recorded_runs` returns. `ParentMessages(record).to(run)` hands the ones
  for a run. No run takes them at its goes yet ("One message in, one report
  out").
- `supplying(supplies)`: a run's supplies for a block outside any run, so the
  checks, tests and graders a human asks for between runs are supplied as a
  run supplies them.

## One example, walked through

A parent Episode settles the square root of a number. Its folder holds one child
Episode folder, `child/`, which settles it by bisection. The child accepts a
`number` and offers `root`. Both folders are in
`tests/episode_runtime/episode_folder_example/parent/`.

The root is started on -4:

    message = {"settle": "the square root of -4", "for": "shown here",
               "asked": ["root"], "given": {"number": -4}}
    result = await run_tree(parent_folder, message, record_dir=DIR, supplies={})

1. The message is checked against the parent's `ACCEPTS`, `REQUIRED` (`number`)
   and `OFFERS` (`root`), and a `message` event is written.
2. Parent go 1: nothing has been taken yet, so the go returns
   `{"commission": [{"child": "child", "request": {"number": -4}}]}`. In that same
   go the system makes the child's message with `msg_to_child`, which asks for
   `root`, and runs the child to its own stop.
3. The child works alone. Each of its goes finds that -4 is negative and returns
   `nothing_done`. Credit stays at 0, `fit` becomes fitted with an expected next
   gain of 0, and `should_stop` returns `True`. The child reports once:
   `{"found": {}, "not_settled": {"root": "-4 is negative"}, "needs": [{"what":
   "a non-negative number", "why": "the root of a negative number is not real"}]}`.
   That instance is dead.
4. `read_from_child` reads the report. The go's outcome is
   `{"commissioned": [{"child": "child", "request": {"number": -4}, "taken":
   ...}]}`. Credit goes from 0 to 0.5, because finding out that the child cannot
   take the number counts. The parent's estimator still expects a gain, so it
   does not stop.
5. Parent go 2: the summary shows the need. The child cannot be asked or
   continued, so the go commissions a new run:
   `{"commission": [{"child": "child", "request": {"number": 4}}]}`. The child
   starts from its message, with an empty record and no memory of the first run,
   and halves the
   interval until its own estimator expects less than its `enough` setting from
   one more go. It reports `root` found.
6. Parent go 2 ends with credit 1. The room left is 0, so the expected next gain
   is 0 and the parent stops. Its report is
   `{"found": {"root": 2.0002...}, "not_settled": {}, "needs": []}`.

Had the child's `final_to_parent` written a report with a stray part, its run
would have failed in step 3 or 5 and the parent's outcome for that go would hold
`{"child": "child", "request": ..., "failed": "The run of parent/child failed in
messages/final_to_parent.py: ..."}`. The parent would go on, and its next go
would commission what it chose.

In `DIR/record.jsonl`, filtering on `episode` = `parent/child` shows both runs,
and filtering on `run` separates the first (stopped after reporting a need) from
the second (the one that found the root). `DIR/log.txt` reads the same in one
line per event.
