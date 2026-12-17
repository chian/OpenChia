"""Continuation: the one task, ``verified_source_leads``, accumulates (old ``YieldController``): one credit unit per
verified source, without limit. Its ``AccumulationYieldController`` (nano-graphrag's EstimatorController port,
``STRATEGY_CONTROL`` below, ``items=None``) has no cost: after the control's ``window_size`` units attempted and
``subsample_size`` observed it fits
nano-graphrag's yield model; a unit is flat when the upper bound of the expected next marginal (hypervolume) credit is
at or below gamma, the adaptive gamma = max(one-result resolution, 0.1 x median of recent productive credits); it stops
after the control's ``streak_length`` flat units in a row. With ``items=None`` no item count stops it."""
from function_library.yield_estimators.yield_control import (
    ADAPTIVE_CONTROL,
    AccumulationControl,
    AccumulationYieldController,
)

# The strategy's own tuning of the adaptive control. The owner, 2026-11-30, for the initial testing: "change the windows
# to the shortest for now". Streak 1, window 2, subsample 2: the strategy makes two units before the first fit and stops
# after the first flat forecast. In the root run ``runs/root_dna_20261129_b`` every strategy on a claim that earned
# nothing made 11 units (about 5 searches, 30 to 70 minutes) under ``ADAPTIVE_CONTROL`` (streak 4, window 8, subsample
# 4); replayed on those recorded histories (a direct check) the new settings stop each after its 2nd unit.
STRATEGY_CONTROL = AccumulationControl(ADAPTIVE_CONTROL.threshold, ADAPTIVE_CONTROL.gamma, ADAPTIVE_CONTROL.rho,
                                       streak_length=1, window_size=2, subsample_size=2, alpha=ADAPTIVE_CONTROL.alpha)


def yield_controller(initial_credit, settings, parent_input):
    return AccumulationYieldController('strategy', initial_credit, STRATEGY_CONTROL, items=None)
