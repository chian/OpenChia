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
What came of the whole tuning, for your parent's next choice (run that Episode \
again, leave it as it was, or have it designed again): what changed in its \
settings and what that does to the run replayed, or one word, nothing_there, \
when no setting tried did better, however many were tried, or why the run could \
not be read or replayed; and of the Episode only what would change that choice \
(it earned nothing, it is broken, no setting can mend its stop rule, what it \
needs), each with what shows it. Every try and every test run stay with you.\
"""
