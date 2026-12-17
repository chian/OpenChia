"""Continuation: the one task, ``verified_source_leads``, accumulates (old ``YieldController``): one credit unit per
verified source, without limit. Its controller is ``AccumulationYieldController`` with ``items=None`` (no input list),
nano-graphrag's estimator controller, and it has no cost: after the first W units it fits nano-graphrag's yield model
and forecasts the next unit's added (hypervolume) credit; a unit is flat when the upper bound of that forecast is at or
below the adaptive gamma, max(one-result resolution, 0.1 x the median of the recent productive credits); it stops after
a streak of flat forecasts in a row.

The round's own tuning of the adaptive control (owner, 2026-11-22: the window and the streak are tuned parameters; tune
them to the cost:benefit seen in real runs): its own window, minimum observed units and streak
(``LITERATURE_CONTROL`` below). Same estimator and threshold as ``ADAPTIVE_CONTROL`` (11 units
at the least). From the four finished rounds of the real runs a105_head_popz_chpt_10, _14, _17 and _18: a unit is one search
strategy (about 9 minutes, about 27 model calls); the three rounds that earned made their last gain at their 1st, 4th and
5th strategy and then ran 6 to 10 more that earned nothing. Replayed on those recorded histories streak 3 with window 5
and subsample 4 keep all the credit the rounds earned and end them after 7 strategies instead of 11; the same replay
shows the gains of the strategy, the search and the page arriving as late as their 8th to 10th unit.
The owner, 2026-11-30, for the initial testing: "change the windows to the shortest for now". Streak 1, window 2,
subsample 2: the round makes two strategies before the first fit and stops after the first flat forecast. In the root
run ``runs/root_dna_20261129_b`` a round on a claim that earned nothing made 7 strategies in 4.4 hours under the
settings before; replayed on that recorded history (a direct check) the new settings stop it after its 2nd strategy,
at minute 56. The search and the page below keep ``ADAPTIVE_CONTROL``."""
from function_library.yield_estimators.yield_control import (
    ADAPTIVE_CONTROL,
    AccumulationControl,
    AccumulationYieldController,
)

LITERATURE_CONTROL = AccumulationControl(ADAPTIVE_CONTROL.threshold, ADAPTIVE_CONTROL.gamma, ADAPTIVE_CONTROL.rho,
                                         streak_length=1, window_size=2, subsample_size=2, alpha=ADAPTIVE_CONTROL.alpha)


def yield_controller(initial_credit, settings, parent_input):
    return AccumulationYieldController('literature', initial_credit, LITERATURE_CONTROL, items=None)
