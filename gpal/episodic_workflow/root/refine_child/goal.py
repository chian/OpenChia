"""What refine_child settles, and the form of what it comes back with."""

from __future__ import annotations

GOAL = """\
Settle what the numbers in one built Episode's stop rule should be: the SETTINGS of \
its yield_estimator.py, which were written before that Episode had made a go. Its \
next run in this task should end soon after its credit stops coming and not \
before, weighed as your parent asks between the credit a run keeps and the time \
it saves. Work closer means a replay of its recorded run under the settings you \
took scores higher than under the settings it began from, without ending the run \
while its credit was still coming. You change its settings and nothing else of \
it, not its formula, its words or its code. When no setting can make its rule \
stop in the right place, the formula itself needs a revision: you report that, \
with the replay as the reason, and do not attempt it.\
"""

RESULT = """\
The settings the record's run ran under and the settings now, what changed, and \
the path of the settings file written; the replay under each (where each stops, \
what it keeps and saves, the last go that gained, the score before and now); how \
many test runs were made and how each ended; and, only when there is something \
relevant, that the Episode is broken, that it earned nothing in the time given, \
or what it needs, each with its evidence. When nothing was taken, why, with the \
closest try.\
"""
