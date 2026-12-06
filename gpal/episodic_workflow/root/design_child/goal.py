"""What design_child settles, and the form of what it comes back with."""

from __future__ import annotations

GOAL = """\
Settle whether one Episode folder, written or changed at the directory your parent \
gave, is a sound design for the question your parent gave you. A sound design \
loads, and its parts fit each other and the question: its goal says what is \
being settled and in which direction work counts as closer; its task says how \
the Episode will work on its question, and its goes do that work (for hands-on \
work, one go is one sitting that looks, writes and runs the program, reads what \
came out and fixes it, in the run's working folder, with the library tools its \
episode.py binds, each called as that tool takes it); and when it commissions children, \
that a go returns the commission and the system runs each child to its own \
end inside that same go; its credit \
measures how much is now established about that question and not whether a step \
was taken; its yield estimator fits a formula to how credit has been coming and \
stops the Episode by that evidence alone, also when it never earns anything; and \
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
back and adjusts, and when its TOOLS bind neither sitting nor ask_model, the \
check a_go_can_adjust says so.

You are shown the checks the folder passes. They are facts for you to weigh, not \
a verdict: a folder can pass every check and still not suit its question, and a \
check that fails can point at something worth keeping. The more of the folder's \
parts that are established as sound, the closer you are. Finding out that a \
design cannot work counts as much as finding one that can.\
"""

RESULT = """\
The folder, by its name, written at the directory your parent gave you, together \
with what each check saw when the folder was last checked, as it stands: for each \
check, whether it passed, what was seen, and the reason. Where a piece your parent \
asked for could not be settled, say which and why. What a further design would \
need, for example a revision told which checks failed, is said with why.\
"""
