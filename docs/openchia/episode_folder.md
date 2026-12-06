# Episode folders

An Episode is a bounded attempt to settle one question when nobody knows in
advance how to settle it. It has to try something, look at what came back, and
adjust. If nothing needs repeating and adjusting, the work is a procedure, not
an Episode.

This document covers what an Episode is, the folder that holds it, what a go is
(including how a parent commissions children), what crosses an Episode's edge,
what a parent receives when a child's run fails, what a run supplies, the tools,
the checks of a folder, and how to run a tree, read its record and continue it.
It ends with one example walked through.

## What an Episode is, and why it is not supervised

The common picture of a parent with something under it is a parent that starts
the thing, holds a handle to it, watches it, limits what it may touch and can
stop it. An Episode is not that, and nothing of that picture is in the code.

An Episode is one question with its own measure of progress and its own stop.
Nobody supervises it: its credit and its yield estimator do. It is designed, not
trusted or distrusted. What it can do is what its own files bind from the
library, and what it knows is its goal and what its parent's message tells it.
That is all the control there is.

The parts of an Episode:

- **Goal: what is being settled.** It fixes a direction, so any piece of work can
  be judged as toward it or away from it.
- **Task: how this Episode works on the goal.** This is the part that repeats,
  and its form belongs to the Episode. One go at a hands-on task is a sitting of
  work, not one command: look, write, run, read what came out, fix, and come back
  with something that bears on the question.
- **Credit: what counts as closer.** The Episode's own measure, in the terms of
  its own question, of how much is now established that was not before. Finding
  out that an approach fails counts.
- **Yield estimator and stop: when another go is not worth it.** The estimator
  fits a formula to how credit has been coming in and judges what one more go
  would likely add. The Episode ends itself on its own evidence, never because a
  model said "done" and never because a counter ran out.
- **Messages: what crosses its edge.** Downward, what the parent needs settled
  and what it will do with what comes back. Upward, what was found, what could
  not be settled and what was missing. To itself, only what its next choice
  needs.

Every Episode owns its parts and can be tuned on its own. Episodes share only
reusable library tools, each bound by name. An Episode is found by its folder,
and its children are folders. The same shape holds at every depth.

## One message in, one report out

A child is sent one message when it is commissioned. It works until its own stop
rule ends it, and then it sends one report, once, at its end. It can never ask
its parent anything: there is no channel for a question. After the report that
instance is dead.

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
carries pieces from the receiver's `ACCEPTS`.

A report is exactly

    {"found": {piece: value}, "not_settled": {piece: why}, "needs": [{"what": str, "why": str}]}

Every asked piece is in `found` or in `not_settled`, and every piece reported is
one the Episode offers.

## The folder

Every Episode, whether fixed in advance or written during a run, is a folder
holding these files. The list of files and the names each must define is
`PARTS` in `method_loop/episode_folder.py`, and nowhere else.

| File | Defines | What it supplies |
|---|---|---|
| `goal.py` | `GOAL: str`, `RESULT: str` | What is being settled, and the form of what the Episode comes back with. |
| `task.py` | `async def go(summary, tools, children) -> dict` | One go at the task; it returns the go's outcome (see below). |
| `credit.py` | `MEANING: str`, `def credit(summary) -> float` | How much is established as the Episode stands, as a finite number. `MEANING` says in words what the number measures. |
| `yield_estimator.py` | `FORMULA: str`, `SETTINGS: dict`, `def fit(record, settings) -> dict`, `def should_stop(fit_result, settings) -> bool` | When another go is not worth it. |
| `messages/read_from_parent.py` | `ACCEPTS: dict`, `REQUIRED: tuple`, `def read_from_parent(message) -> dict` | The pieces a message may give (piece to meaning), which are required, and what the Episode takes from a message. |
| `messages/internal_summary.py` | `def internal_summary(given, outcomes) -> dict` | Where the Episode stands, worked out from what it was given and the outcomes of its goes in order. It holds only what the next choice needs. |
| `messages/final_to_parent.py` | `OFFERS: dict`, `def final_to_parent(summary, asked) -> report` | The pieces it can report (piece to meaning), and the report it builds for the pieces asked. |
| `messages/msg_to_child.py` | `def msg_to_child(child, summary, request) -> message` | Only when the Episode has or builds children. It makes the message sent down to a child, named by `child`. |
| `messages/read_from_child.py` | `def read_from_child(child, report, summary, goes) -> dict` | Only when the Episode has or builds children. It decides what to take from a child's report. `goes` is what `children.goes(name)` gives (see below), for code that traces a number back to a command that printed it. |
| `episode.py` | `TOOLS: dict` | Binds, by name, the library tools this Episode's task uses (name to function). |

A folder's own files may import each other relatively (`from .credit import
credit`). They import nothing of another Episode. A file that is not in `PARTS`
is simply a module of that Episode.

### The yield estimator

`fit(record, settings)` receives one entry per go:

    {"go": int, "credit_before": float, "credit_after": float, "outcome": dict}

It returns a dict with `"fitted"` (a bool), `"expected_next_gain"` and `"upper"`,
and may add more. Once fitted, the last two are finite numbers; before that they
may be `None`. `FORMULA` says in words which formula is fitted, and `SETTINGS`
holds the parameters that can be tuned; the Episode's own `SETTINGS` go to both
functions. `should_stop(fit_result, settings)` is not consulted until `fit` has
returned `fitted: True`, and its `True` is the only thing that ends an Episode.

An estimator fits a formula to how credit has been coming in. It never counts
goes.

## What a go is

`go(summary, tools, children)` returns one dict, the go's outcome. A go is
either the Episode's own work with its bound tools, or the commissioning of
children. It is never both mixed by a task that holds a running child, because
there is no running child for a task to hold.

**Own work.** The go uses its tools (`await tools["sitting"](text, ["file"])`)
and returns what came of it. `"nothing_done": True` in the outcome says the go
did nothing; it does not end the Episode.

**Commissioning.** The go returns a dict with the key `"commission"`:

    {"commission": [{"child": "child", "request": {...}}, ...]}

There may be one entry or several; several are run at once. The system then does
the rest, as part of that same go. For each entry it makes the message with
`msg_to_child(child, summary, request)`, checks it against what the child
accepts, runs the child Episode to its own stop, checks its report, and reads it
with `read_from_child(child, report, summary, goes)`. The child's whole run is
one go of its parent. Nothing is left running when the go ends, and the task
holds no handle to anything, so there is nothing to wait for, cancel or stop.

The go's recorded outcome is the returned dict without `"commission"`, plus

    "commissioned": [{"child", "request", "taken": <what read_from_child took>}
                     or {"child", "request", "failed": <plain words>}]

in the order of the commission.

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

  A call that raised has `"raised": "Type: words"` in place of `"returned"`.
  `n` and `k` count from 1, as the record does; goes, calls, commands and runs
  are all counted from 1. `library` says where the tool comes from: `module.qualname`
  only when looking that name up (the module in `sys.modules`, then the qualified
  name inside it) gives back the very same object as the bound function (after
  taking a `functools.partial`'s `func`); otherwise `None`
  (`method_loop.episode_folder_run.library_name`, by which the folder checks
  below tell where a tool comes from too). A function written in
  the folder is the folder's own whatever name it is given, by `functools.wraps`
  or by setting `__module__` and `__qualname__`.

It has no way to run, start, wait for, stop or reach a child.

**After the go.** Credit is read on the summary that now includes the go, the
record entry is appended, the estimator is fitted and, once fitted, the stop rule
is applied. This happens after the whole go, commissioned children included.

## When a child's run fails

A child whose run fails by its own doing is over, and what came of that run is
that it failed. That is: its folder does not load; the message it was sent does
not fit what it accepts (`MessageRefused`); the report it sent does not fit what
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
accepts and a report against what was asked and offered, and delivers both
unchanged. It records, as events, every message, go, tool call (once when it is
made and once when it returns, so an interrupted go shows what it had already
done), commission, child failure, credit, fit, stop decision and report.

The code that finds, loads and runs a folder lives in `method_loop` and
`episode_runtime`. It adds modules beside OpenChia's method loop and runs on it: each go is a `Leaf`
of an ordinary method-loop `Episode`, and the Episode folder's own `fit` and
`should_stop` are its controller.

### Loading: `method_loop/episode_folder.py`

- `PARTS` is the list of files and the names each defines.
- `problems(path)` returns plain sentences, each naming the file and what is
  wrong: a missing file, a name it does not define, a name of the wrong kind, a
  file that fails to import, a `REQUIRED` piece that `ACCEPTS` does not list, or
  a function that does not take the arguments the contract gives it. When
  `TOOLS` is not a dict of name to function, the sentence names each entry that
  is not a function and what it is; for a module it says so and that the function
  is imported from inside it, for example: TOOLS["sitting"] is the module
  gpal.episodic_workflow.episode_support.sitting, not a function; import the
  function from it: from gpal.episodic_workflow.episode_support.sitting import
  sitting. `problems` releases what it loaded.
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

### Messages: `method_loop/episode_folder_messages.py`

`message_problems(folder, message)` checks a message against the receiver's
`ACCEPTS`, `REQUIRED` and, for `asked`, its `OFFERS`. `report_problems(folder,
asked, report)` checks a report against what was asked and offered. Both return a
list of sentences; an empty list means the message or report is well formed.
`MessageRefused` and `ReportRefused` are what a run raises for a message or
report that is not.

### Running: `method_loop/episode_folder_run.py`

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

- `"model_transport"` and `"model"`: how the model is reached, and the connection
  a sitting's agent loop uses.
- `"terminal"`: the run's one working folder and backend, `{"backend", "cwd",
  ...}`. Every Episode that acts on files or runs commands does so there.
- `"state_dir"`: where the run keeps its state.
- `"settings"`: the run's settings.

`supplied(name)` copies dicts, lists, tuples, sets and bytearrays at every level
and hands out, as it is, only a value that is not plain data, so nothing plain is shared between
Episodes, whatever sits beside it. Nothing is supplied per Episode: a child is not given
a narrower set than its parent or a wider one, and what it can do is what its own
`TOOLS` bind.

## Tools

Tools are library functions that an Episode binds in `TOOLS`. A go calls every
tool the same way, `await tools["name"](...)`, whether the function bound under
that name is a plain one or an async one. They return JSON dicts and reach the
run's supplies through `supplied(name)`.

The tools below are GPAL's reusable ones. They live in GPAL's support folder,
`gpal/episodic_workflow/episode_support/`, one file each; code that only one
Episode uses stays in that Episode's own folder.

**The sitting: `sitting.py`.** One go at a hands-on task is a sitting. It runs
the repository's own agent loop with the repository's tool sets that the task
names (`["file", "terminal"]` or `["file"]`), acting in the run's working folder.

    out = await sitting(text, toolsets)
    # {"account", "calls", "commands": [{"command", "exit_code", "output"}], "failure"}

`account` is the model's final message. `calls` are every tool call in order with
its arguments and result. `commands` are the terminal calls among them. `failure`
is `None` when the sitting finished, and otherwise says in plain words why it did
not. A sitting keeps nothing for the next one: build on earlier work through what
is left in the working folder. It writes only inside the run's `"state_dir"`, whoever
calls it: it loads the agent loop's modules only inside the call, and when
`HERMES_HOME` is unset it first sets it to a folder under `state_dir`. When a
sitting ends, what it started through the terminal's own background option has
ended too; the model is told so: wait for it, because what is still running when
you finish is stopped. A process the command detaches itself (`screen`, `tmux`, a
program that forks away) is not ended for you, and the model is told not to start
one, because nothing of a sitting's should outlive it.

**The single command: `terminal_command.py`.** `run_command(command)` runs one
exact command in the working folder and returns `{"command", "exit_code", "output"}`.
Like the sitting, it loads the agent loop's modules only inside the call and,
when `HERMES_HOME` is unset, first sets it to a folder under `state_dir`.

**Asking the model: `model_asking.py`.** `await
ask_model(role, instructions, text, admit, form)` asks the run's model once and
returns the admitted value, or raises `Rejection(code, where, detail, rejected)`
that carries what the model gave. There is no asking again inside it.

`form` is the JSON schema of one answer, as a dict. It holds the keys every
reply has, in the order a reply opens with them. For a choice among "look",
"write" and "end":

    {"type": "object",
     "properties": {"choice": {"type": "string", "enum": ["look", "write", "end"]},
                    "why": {"type": "string"}},
     "required": ["choice", "why"]}

It goes to the model service with the question. It need not spell out the further
pieces of each choice or forbid further keys: `admit(value)` still decides what
is admitted. As `form`, `None` or anything else that is not a dict or other
mapping raises `TypeError`. A form is written as an object at its top, which
every Responses service takes, where some refuse a list there: an answer that is
a list goes under one key, as the root Episode's question to the task statement
does with `{"judged_on": [...]}`.

A form the service cannot take makes it refuse the request (HTTP 400): a live
service did so for `"type": "objekt"`, for an `"enum"` that is not a list and
for a `"pattern"` that is not a pattern. So does a text longer than the model
reads. `ask_model` then raises `RequestRefused` with what the service said. It
is a `ValueError`, so it is the asking Episode's own doing: that Episode's run
fails, its parent is told why in its outcome, and the rest of the run goes on.
`ModelUnavailable`, when the model cannot be reached, is a failure of what the
run is supplied and stops the whole run.

An object in a form that does not say whether it may hold further keys is sent
saying that it may, which is what JSON Schema means by saying nothing. A live
service read the silence as "no further keys": sent the form above, two models
ended every reply after `"why"`, without the command or the claims the choice
needed, and with `"additionalProperties": true` every reply was whole.

The form is sent because asking only for "a JSON object" does not say which
object. Asked that way, a model that opens every reply with a sentence about what
it will do next made that sentence the object,
`{"name": "status", "text": "Existing output verified ..."}`, and its reply ended
there with no choice in it. Asked the same recorded questions with the form, two
models gave 46 answers and every one could be used.

A task that meets a rejection turns it into a go that did nothing:

    {"nothing_done": True, "rejected": {"gave": ..., "why": ...}}

so the next go shows the model what was refused and why, and the Episode's own
estimator sees the go.

**The printed-number check: `printed_numbers.py`.** A number counts only where a
library terminal tool printed it: `TERMINAL_TOOLS` names `run_command` and the
sitting. What an Episode's own function returned is not a command of the run,
whatever the tool is called. A number that also stands in that command's own text
was written there, so its being printed shows nothing.

- `commands_of(go_entry)` gives the commands that go ran through those tools, in
  order, each `{"command", "exit_code", "output"}`. It never raises.
- `printed_by(value, goes, go, command=None)` answers for one go (counted from
  1). With a `command`, the k-th of `commands_of` that go, it answers for that
  command. With none, it looks through the commands that go ran and takes the
  last one that printed the number and whose own text does not hold it. It gives
  `{"printed": True, "line", "command_number", "command", "exit_code"}` or
  `{"printed": False, "why": ...}`, `command_number` counted from 1 in both; the
  `why` says how many commands the go ran and that none printed the number, or
  that one printed it only in its own text. It never raises. A report names only
  the go where it says a number was printed; the parent's `read_from_child`
  checks it this way and code finds the command.
- `where_printed(value, commands)` gives every output line of a plain list of
  commands that shows `value`, and whether that command's own text holds the
  number too.
- `traced(value, goes)` gives the first spot in `goes` where a command printed
  `value` and its own text does not hold it.
- `numbers_in(value)` lists every number inside a JSON value, with its path.
- `row_forms(value)` finds, anywhere inside a report or any JSON value, every
  object written in row form: a dict holding the keys `"claim"`, `"value"` and
  `"go"`; `"command"` may be given and need not be. Each comes back as
  `{"claim", "value", "go", "command", "at"}`, `command` as given or `None`, `at`
  being its path of keys and indexes, in the order found. It never raises. A parent's `read_from_child` finds the row forms of a
  report with it and judges each itself: `printed_by`, a claim it has named,
  a whole number from 1 for the go.

A number matches at the precision it was written: 0.5 is shown by "0.5" and
"0.50", not by "0.51". The terminal cuts long output and puts a notice in it; a
number inside that notice is not printed, and when the output was cut and the
number is not found, `why` says so.

What an Episode expects from a step is not a row. It is written as a plain number
in the report (`{"expected_accuracy": 0.71}`) and listed as written; row form is
only for a value a command of the run printed.

## The checks of a folder: `episode_folder_checks.py`

The checks are in GPAL's support folder too (`gpal/episodic_workflow/episode_support/`).

The checks give whoever builds or revises an Episode folder facts about it. Each
returns `{"passed": bool, "tried": ..., "seen": ..., "reason": str}`. A check
never runs a gate, changes a folder or stops anything. If the Episode's own code
raises while being tried, that is reported in `seen` rather than crashing the
check. There are ten: `folder_loads`, `binds_library_tools`, `a_go_can_adjust`,
`a_go_can_be_made`, `runs_its_own_chain`, `credit_responds`,
`estimator_behaviour`, `asked_is_offered`, `report_is_a_report` and
`reports_rows`, the last made only when the parent's claims are known.

- `folder_loads(path)` loads the folder as a run would. If it fails, `reason`
  holds the loader's sentences.
- `binds_library_tools(path)` passes when every function in `TOOLS` is the very
  object the library holds under its name (not a function written in the folder
  and given the library's name) and every tool the task names as
  `tools["name"]` is bound. `seen` holds where each tool comes from, the names
  used but not bound, and `reach_a_model`, the bound names that are the sitting
  or `ask_model`. `reason` says that a function written in the folder does not act
  through the run's terminal and nothing it returns is a command of the run, so
  no number from it can become a row.
- `a_go_can_adjust(path)` passes when `TOOLS` binds at least one library tool that
  reaches a model, the sitting or `ask_model` (a function written in the folder
  that wraps or is named like one of them is the folder's own and does not count). `seen` holds
  `reach_a_model`, the bound names that do, and `tools`, every bound name. An
  Episode tries something, looks at what came back and adjusts. When not passed,
  `reason` says that every go is fixed code, so nothing in it can look at what
  came back and adjust, and that a go which is a sitting, or which asks the model
  what to do next, can; a finished program held as text in `task.py` and run step
  by step is a script and not an Episode.
- `a_go_can_be_made(path, message, outcomes)` makes one go of the folder's task
  on the summary a first go is given (`read_from_parent(message)`, then
  `internal_summary(given, [])`) and one on the summary after the made-up
  outcomes. Nothing real runs: no model, no terminal, no child. A bound library
  `sitting`, `run_command` or `ask_model` is not called; its stand-in binds the
  call's arguments to the real function's own signature, so a call the real tool
  could not take is seen as the real tool would refuse it, and gives back what
  the real one gives in form (`ask_model`'s raises `Rejection`, as a refused
  answer does). `ask_model`'s takes the real one's five arguments, so a call
  that gives no `form` does not fit; nor does one whose `form` is not a dict,
  or other mapping, that JSON can carry, and `reason` then says what a form is,
  with an example.
  Any other bound library function is called for real, since it only works
  things out.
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
  `python3 -c "import csv; rows = 0; try: ..."` cannot be read: Python said
  SyntaxError: invalid syntax, at line 1 of the program, where it reached
  'try: ...', and it takes try only at the start of a line, never after a
  semicolon. An Episode that measured with such a command made 40 goes at zero
  credit. The stand-ins count their calls; after 200, the check's
  own walk length, the next call ends that go: the check is not passed, `seen`
  holds `kept_calling`, how many calls were made and of which tools, and `reason`
  says the go kept calling its tools without returning, and that a go which waits
  for something only another Episode could change waits for ever, because nobody
  answers a running Episode. This is the walk's length, not a limit on any
  Episode. A function that is not the library's is not called; its
  stand-in gives back `{}` and is noted. `children` is one that has run no child.
  `seen` holds, for each summary, the calls made (`{"tool", "fits", "why"}`, and
  on a call of `run_command` `"reads"`) and either `"returned"`, the keys of the
  dict `go` returned, or `"raised"`, with the folder's file and line. It passes
  when in both every call fits, every command reads, `go` returned a dict, and
  `go` neither raised nor was ended by the walk. A call that does not fit is
  recorded even when the task catches the error itself, and `reason` says it in
  plain words, for example: task.py calls sitting with 1 argument; sitting takes
  text and toolsets.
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
  folder's own `SETTINGS`: where credit is still coming in the stop rule must not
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
    earns anything, a number for its designer to weigh (one rule that passed
    ended such an Episode only at go 40). Which go it is changes nothing about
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
- `reports_rows(path, summaries, asked, claims)` builds the folder's report from
  each made-up summary, as `report_is_a_report` does, and finds the row forms in
  each with `row_forms`. `claims` is the list of claim names the parent counts.
  It passes when at least one report holds a row form whose `"claim"` is one of
  them, whose `"value"` is a number and whose `"go"` is a whole number from 1;
  when `"command"` is given it must be a whole number from 1 too. `seen` holds
  the row forms found for each summary. When it does not pass, `reason` says that
  a parent that counts rows counts none of the numbers in this report, because
  none is written as `{"claim", "value", "go"}` for one of its claims
  (it names them), and that a plain number such as `{"undamaged_rows": 240}` is
  only written.

## Running a tree and reading its record

`episode_runtime/folder_runner.py` runs a root folder and every child it
commissions:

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
`returned` or `raised`), `go`, `credit`, `fit` and `stop` events. A parent's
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

## One example, walked through

A parent Episode settles the square root of a number. Its folder holds one child
Episode folder, `child/`, which settles it by bisection. The child accepts a
`number` and offers `root`.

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
