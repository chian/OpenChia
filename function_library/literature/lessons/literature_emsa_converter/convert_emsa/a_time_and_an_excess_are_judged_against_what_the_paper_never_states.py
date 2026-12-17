LESSON = {'topic': 'Judging an incubation time against a range of plausible association rates, and a competitor '
          'against the protein it must outnumber, when the paper does not state the rate or the protein '
          'amount the check really turns on',
 'use_when': 'judging a check whose true scale is a quantity the paper seldom reports (how fast the binding '
             'settles, how much of the partner is in the reaction), where a fixed cut-off in the reported '
             'number would mislabel good experiments, and where some answers have no continuum and so no '
             'degree',
 'files': ('task.py', 'credit.py'),
 'seen_in': (('literature/literature_emsa_converter.py',
              '_judge_equilibrium, _equilibration_min and the constants FAST_ASSOCIATION_RATE_PER_M_PER_S, '
              'SLOW_ASSOCIATION_RATE_PER_M_PER_S, EQUILIBRATION_HALF_LIVES; _judge_specific_competition and '
              'MIN_COMPETITOR_EXCESS, MIN_COMPETITOR_OVER_PROTEIN'),
             ('literature/literature_emsa_grader.py',
              '_equilibrium and _specific_competition: what the grader records (incubation_min, '
              'specific_competitor_excess, competition_protein_nM, probe_nM) and the refs it records them '
              'with'),
             ('literature/literature_emsa_criteria.py',
              'the rules in words of equilibrium and specific_competition'),
             ('literature/literature_fp_converter.py',
              'the same incubation curve between a fast and a slow rate, with rates of its own and a floor '
              'of 5 minutes that this kind does not have')),
 'leads_to': [('literature/lessons/literature_emsa_converter/convert_emsa/the_values_that_judge_a_gel_shift_titration_are_read_against_the_constant_the_paper_reports.py',
               'the judgements of the same titration that are read against the constant the paper does '
               'report'),
              ('literature/lessons/literature_sec_converter/convert_sec/a_complex_seen_as_its_own_shifted_species_is_judged_against_the_partners_alone_and_the_papers_own_apparatus.py',
               'where these checks sit in the gel shift converter, and what is judged when no constant is '
               'reported'),
              ('literature/lessons/literature_populated_grader/literature_populated_grader/the_judge_of_a_kind_makes_researched_values_gradual.py',
               'why a researched value is a ramp, and when a step is kept instead')],
 'says': 'Two checks of a gel shift turn on something the paper does not report. For both, the grader '
         'decides only what the paper itself answers: a stated yes or no on equilibrium or on competition '
         'decides by itself, and only when the fact is unknown (equilibrium) or the competition is stated to '
         'have failed and a fold excess is given, does it record the numbers and hand them over with a '
         'reason ending _recorded_for_the_sheet. The converter then judges them.\n'
         'Incubation. How long the binding had to settle is judged against how long a binder of this KD '
         'needs, which is set by the KD, not by lab habit: the approach to equilibrium of the lane at the KD '
         'has a rate 2 x kon x KD, and 5 half-lives (97 percent of the way) are wanted. A paper does not '
         'state kon, so the converter takes a range of plausible rates for a protein finding its site on a '
         'nucleic acid, 1e8 down to 1e6 per molar per second, which gives two times: T_FAST, the shortest '
         'any usual binder needs, and T_SLOW, where the incubation covers the half-lives for every plausible '
         'rate. An incubation at or below T_FAST is conflicting (even the fastest binder has not settled); '
         'above it the degree is the share of the plausible rates, on a log scale, for which the incubation '
         'is long enough, ln(t / T_FAST) / ln(T_SLOW / T_FAST), full from T_SLOW on. For a 20 nM KD the '
         'times are 0.87 s and 87 s; for 5 pM, 58 minutes and 96 hours; for 10 uM, 0.0017 s and 0.17 s. '
         'There is no absolute floor: a fixed 15 minutes was lab habit, not physics (mixing and settling '
         'take seconds), and it marked a 20 nM binder incubated for 10 minutes as wrong. With no KD there is '
         'no scale for a time, so the answer is unknown. The incubation temperature is in the record but '
         'this judgement does not use it (over the 4 to 37 C used it moves the rates by a small factor, much '
         'smaller than the assumed range of kon), and no rate constant or time course is collected (a paper '
         'almost never reports one; a time course is the fact equilibrium_reached). A stated yes on '
         'equilibrium is not tested against the time.\n'
         'Competition. A shift that survives an excess of the unlabelled specific probe counts against '
         'specificity only if the competitor was enough to compete. The converter judges it as a molar '
         'competitor over the protein it must outnumber when the protein concentration of the competition '
         'reactions and the probe concentration are both stated: fold excess x probe / protein. Competitor '
         'of the same affinity shares the protein with the labelled probe in proportion to their amounts, so '
         'at 5 times the protein, with the protein saturating the probe, about 1 / (1 + 5) = 17 percent of '
         'the shift is left, and a shift that survives then is evidence against specificity (conflicting); '
         'below 5 it is what a competitor too small to compete leaves (unknown). When the protein '
         'concentration is not stated the fixed fold excess is used: below 50 times the labelled probe '
         'unknown, from 50 on conflicting (the usual competition is 50 to 200 fold). The fixed fold is only '
         "the fallback, because the competitor must outnumber the protein's sites, which is a molar "
         'quantity, not a fold of the probe, and it misleads when the protein is in large excess over the '
         'competitor.\n'
         'Competition keeps a step, not a ramp: unknown below the limit, conflicting above, no degree on '
         'either, because a conflicting verdict carries none and so no gentler shape exists on that side; '
         'the unknown below the limit is also what keeps a poorly designed control from counting as a '
         'failure. The incubation, which has a continuum of plausible rates, has a ramp.\n'
         'All the numbers here (the two rates, 5 half-lives, 5 times the protein, 50 fold) are settings '
         'inside scoring code, tuned for the method and trading how strict it is; none takes a choice from '
         'an Episode. The conversions from nanomolar to molar and minutes to seconds are exact.'}
