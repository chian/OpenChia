"""When another go is not worth it: the ready rule for a quality whose most is declared, here 1, which a run never
reaches (credit is 1 - 0.5^(W / 2) and nears 1 as aspects and papers are added).

The credit only climbs: aspects and their papers' words are only added, and words once found for a paper stay found
whatever a later search prints, so the fit sees no loss to win back. A paper the parent already holds on an aspect it
passed as known, and an entry that says its paper has nothing on the aspect, add nothing, like a search that came to
nothing. continuation_cost 0.02 is set on that scale, by what one more finding adds where the credit stands. At 0.8 a new
aspect found in one paper adds 0.032 and a second paper's words on an aspect held add 0.017; at 0.9 (about seven
aspects held in every paper, or thirteen each in one) a new aspect in one paper adds 0.016. So a go is worth making
while the next search may still bring a new aspect into a table that has not many yet, and the run ends once the
upper bound of what the next go is expected to add falls below what a new aspect would add with the aspects well
covered. A search that came to nothing, or failed, is a go like any other and adds 0: it narrows the band a little,
so a run whose searches keep coming to nothing ends by this rule. Worked out with goes of the same length: nothing
gained, the run ends after 16 goes; a listing and three searches that bring it to 0.75, then nothing, after 20;
a new aspect in one paper at every go, after 47, near 0.98. The certainty band is the rule's own (alpha 0.05)."""


from .support.stop_rules import bounded_quality

RULE = bounded_quality(most=1.0, continuation_cost=0.02)
SETTINGS, should_stop = RULE.SETTINGS, RULE.should_stop
FORMULA = RULE.FORMULA + (" Every go counts as one go, because the task names no time limit: the record is handed "
                          "to the fit with each go's seconds taken out.")


def fit(record, settings):
    # The task names no time limit, so a go that took long is no sign that nothing more will come: each go counts
    # as one.
    return RULE.fit([{key: value for key, value in entry.items() if key != "seconds"} for entry in record], settings)
