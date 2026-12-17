# Episode communication

Each parent asks for the information its next decision needs, and its child
returns exactly that: what it found, in the pieces asked, organized around the
decision the parent named. The parent then chooses its next step from findings
instead of reconstructing the child's work. The same rule holds at every depth.
The root has no parent to report to, but it still owns the messages it sends
its own children.

In an Episode folder this rule is carried by the files in `messages/`. The
forms, the checks and what the runner does with them are part of the folder
contract in [`episode_folder.md`](episode_folder.md) ("One message in, one
report out", "The folder", "Messages"); this page says what each file is for.

## One message down, one report up

A child is sent one message when it is commissioned:

    {"settle": str, "for": str, "asked": [piece names], "given": {piece: value}}

`settle` is what the parent needs settled, and `for` is what it will do with
what comes back. `for` is how the parent asks for the information its next
decision needs: it names the decision, so the child knows what kind of answer
moves it. `asked` names pieces from the child's `OFFERS`, and `given` carries
what the child requires and anything else the parent has learned that the
question needs.

The child works until its own stop rule ends it and sends one report, once:

    {"found": {piece: value}, "not_settled": {piece: why}, "needs": [{"what": str, "why": str}]}

Every asked piece is in `found` or `not_settled`. For each, the report says how
it came out: the thing found, or `nothing_there` when it was looked at and
holds nothing for what was asked; under `not_settled`, `not_looked` or
`could_not_look` with what the failure said
(`function_library/outcome_words/`). Every way tried that could not be done
goes under `needs` with its failure as the why, even when every piece was found.
These are kept apart because each calls for a different next choice by the
parent: work that came to nothing is a finding, not a gap.

A child cannot ask its parent anything; there is no channel for a question. A
report may say what could not be settled and what was missing, and the parent
answers only by what it commissions next.

## Who owns what

Each side owns its half, in its own folder:

| File | Side | What it decides |
|---|---|---|
| `messages/msg_to_child.py` | parent | The message for one child: what to settle, the decision it serves, the pieces asked, and what is given. Only what the child's question needs. |
| `messages/read_from_parent.py` | child | The pieces it knows by name (`ACCEPTS`), which are required (`REQUIRED`), and what it takes from a message. |
| `messages/internal_summary.py` | child | Where it stands, from what it was given and its goes in order; only what its next choice needs. |
| `messages/final_to_parent.py` | child | The pieces it can report (`OFFERS`), and the report it builds for the pieces asked. |
| `messages/read_from_child.py` | parent | What it takes from a child's report into its own summary. |

The runner checks a message against the receiver's `REQUIRED` and `OFFERS`,
and a report against what was asked and offered
(`episode_runtime/episode_folder_messages.py`), and delivers both unchanged. It
adds nothing to them and takes nothing out. When a parent receives too little
or too much, the fix is in that Episode's `messages/` files, never in the
runner.

Credit is separate from the report. A parent's `credit.py` reads its own
summary, after `read_from_child` has taken what it chose, and measures progress
on the parent's own question. A child's credit, fits and stop are the child's
measure of its own question, not findings for the parent's.

## What is not a second channel

The record (`record.jsonl`) holds every message, tool call, go, credit, fit,
stop decision and report. It is for continuing a run and for whoever reads it
afterwards. It is not a second way for a child to reach its parent's model: what
the parent's model is shown of a child is what its `read_from_child` took from
the report, in the pieces it asked for, never the child's raw record.
`children.goes(name)` and `children.last_run(name)` hand the parent's code the
child's last run go by go (outcome, calls, seconds, credit, fit, stop), for
code that traces a number back to the command that printed it or judges a
built Episode; what that code passes on is again the parent's own choice, made
in its own files.

Text that came from a command, a file or the web is data inside a finding. A
report that holds it does not make an instruction in it count for the parent:
the parent's own task and credit decide what it does next.

## The human in the parent's seat

In the `openchia` interface the human takes a parent's seat. Their words to
the designing Episode on a folder are its opening message, built by
`gpal.run.design_message` with the human's words under `given` as written.
Their words to an Episode that is already running are a further message from
its parent: `episode_runtime.folder_runner.send_to_run` records them in the run's
record, and once a run takes such messages (not yet built) they reach the
Episode at its next go through its own `read_from_parent`. Such a message
carries only what the human typed; nothing the interface generates is passed
off as the human's words. See [`openchia_interface.md`](openchia_interface.md).

## Sources

The rule above was distilled from the cases in
[`episode_message_passing_sources.md`](episode_message_passing_sources.md),
[`episode_message_patterns.md`](episode_message_patterns.md) and the
`message_edit_cases_*.md` pages beside it.
