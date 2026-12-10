"""When this Episode has had enough goes: the library's ready stop rule for a job with a finite target.

The credit runs from 0 to 1 and 1 is the target, so what the next go is expected to add is limited by what is left and
is exactly zero at the target. The rule reads each go's credits and the seconds the runner records for it; a go whose
outcome says nothing_done is left out.
"""

from gpal.episodic_workflow.episode_support.stop_rules import finite_target

TARGET = 1.0
RULE = finite_target(target=TARGET)
FORMULA, SETTINGS, fit, should_stop = RULE.FORMULA, RULE.SETTINGS, RULE.fit, RULE.should_stop
