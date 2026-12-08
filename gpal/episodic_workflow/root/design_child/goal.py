"""What design_child settles, and the form of what it comes back with."""

from __future__ import annotations

GOAL = """\
Settle whether one Episode folder, written or changed at the directory your parent \
gave, is a sound design for the question your parent gave you. A sound design \
loads, and its parts fit each other and the question: its goal says what is \
being settled and in which direction work counts as closer; its task says how \
the Episode will work on its question, and its goes do that work (for hands-on \
work, one go is one step its model chooses from what came back: run a command, \
read, write or change a file, in the run's working folder, with the library \
tools its episode.py binds, each called as that tool takes it); and when it commissions children, \
that a go returns the commission and the system runs each child to its own \
end inside that same go; its credit \
measures how much is now established about that question and not whether a step \
was taken; its yield estimator fits a formula to how credit has been coming and \
stops the Episode by that record alone, also when it never earns anything; and \
its messages take what its parent needs settled in the one message that \
commissions it, and give back, in the one report it sends at its end, what was \
found (a number for one of its parent's claims in row form, {"claim", "value", \
"go"}, which is all its parent counts), what could not be settled and why, \
and what it needs, so that its parent can choose what to commission next. It \
never asks its parent anything, and a step that cannot be undone it does not \
take: it reports that step, prepared and ready, for the root to take.

You design how the Episode works; you do not settle its question yourself. A \
task.py that holds the answer, for example a finished program pasted in as text \
or a fixed list of steps, is not an Episode: nothing in it looks at what came \
back and adjusts, and when no go of it calls the library's ask_model, the \
check a_go_can_adjust says so.

You are shown, after every change, what the prebuilt tests found by file, what \
the code checks saw of the folder and how the graders answered the questions \
asked of it, and, after a try, what a short real run of the folder did: each element of a proper \
Episode is asked basic questions, each answered yes or no by code where code \
can and by that element's grader on lines code finds quoted, each a principle \
(yes is good) or a violation (yes is bad). The checks are facts for you to \
weigh, not a verdict, and they are one column of the credit, not the whole of \
it: a folder can pass every check on made-up inputs and still not suit its \
question. The more principles followed and the fewer violations found, the \
closer you are; and what the folder does in a real run tells most of all. An \
answer against the folder, a check that fails or a test that finds a fault \
earns nothing by itself; it says what the next change should be.\
"""

RESULT = """\
The folder, by its name, written at the directory your parent gave you, together \
with each check of the folder as it stands, whether it passed and why, in words \
that hold nothing made up for a check; each element's sheet from its grader, \
with every question asked and its answer; the scoring sheet that combines \
them; what the tests found, with the share of each level and what the latest real \
run of the folder showed; and whether the folder has never been run. Where a piece your parent asked for could not be settled, \
say which and why. What a further design would need, for example a revision \
told which checks failed and which questions were answered against the folder, is said with why.\
"""
