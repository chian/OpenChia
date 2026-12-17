LESSON = {'topic': 'The values that judge a gel shift titration: each is read against the KD the paper reports, on '
          'the scale its physics gives, and a short count only lowers the degree',
 'use_when': 'judging the quality of a titration whose constant is read from a binding curve (probe or '
             'ligand concentration against the constant, how far the concentrations reach on each side of '
             'it, how far the signal saturates, how many points, how many independent experiments), so that '
             "a value that is nearly right counts nearly fully and a value the paper's own numbers show to "
             'be useless counts as failing',
 'files': ('task.py', 'credit.py'),
 'seen_in': (('literature/literature_emsa_converter.py',
              'JUDGES and the _judge_* functions: probe_concentration, protein_range, saturation, '
              'titration_points, single_complex, fit_model, replicates; the constants beside them carry the '
              'reason of each value'),
             ('literature/literature_emsa_grader.py',
              'the quotients and counts it records for these judges: probe_over_kd, protein_low_over_kd, '
              'protein_high_over_kd, fraction_shifted_percent, plateau_percent, titration_point_count, '
              'shifted_species_count, replicate_count'),
             ('literature/literature_emsa_criteria.py',
              'the questions these judges answer, with their rules in words'),
             ('literature/literature_fp_converter.py',
              'the same probe-over-KD degree on the log of the bias, for a method that titrates a labelled '
              'tracer'),
             ('literature/literature_alpha_converter.py',
              'the same occupancy scale for the two ends of a series, with a high end at 10 times the '
              'constant instead of 5')),
 'leads_to': [('literature/lessons/literature_sec_converter/convert_sec/a_complex_seen_as_its_own_shifted_species_is_judged_against_the_partners_alone_and_the_papers_own_apparatus.py',
               'how the gel shift converter judges the shift itself against each partner alone, and drops '
               'every question about a constant when none is reported'),
              ('literature/lessons/literature_emsa_converter/convert_emsa/a_time_and_an_excess_are_judged_against_what_the_paper_never_states.py',
               'the two judgements of the same titration that turn on a quantity the paper seldom reports: '
               'the association rate and the protein a competitor must outnumber'),
              ('literature/lessons/literature_fp_converter/convert_fp/a_binding_constant_from_a_titration_in_solution_is_judged_by_the_same_regime_questions_against_the_papers_own_constant.py',
               "the same questions of regime, read against the paper's own constant, for seven methods that "
               'titrate in solution'),
              ('literature/lessons/literature_populated_grader/literature_populated_grader/the_judge_of_a_kind_makes_researched_values_gradual.py',
               'the pattern: why researched values are made gradual, and the questions asked of each')],
 'says': 'The judges of the probe, the protein range, the plateau, the lanes and the fit model run only on a '
         'record that reports an apparent KD (the species count and the replicates are judged with or '
         'without one), and every concentration is read as a multiple of that KD, never as an absolute '
         'number: what matters in a titration is where its points fall on the binding curve of this very '
         'complex. Each value is a named constant marked EXPERT_REVIEW with its reason beside it, a setting '
         'inside scoring code that trades how strictly the method is graded; no choice of an Episode turns '
         'on it. Each gives full agreement at the first value and none at the second with a ramp between, '
         'and is conflicting at or beyond the second, except for counts, which are never conflicting.\n'
         'Probe over the KD. Full at 1 or less, none at 10. A probe above the KD makes the titration '
         'stoichiometric: the protein concentration at which half the probe is shifted is the KD plus half '
         'the probe, so the apparent KD is too weak by 1 + r / 2 where r is the probe over the KD (about '
         '1.5-fold at 1, 6-fold at 10). KD errors are folds, so the ramp is linear in the log of that bias '
         '(3 gives 0.63, 5.5 gives 0.34). A KD from a quadratic fit, which solves for the depletion of the '
         'probe, is supported with no degree at all. The same quotient is judged a second time, under the '
         'fit model, for a one-site model with a stated probe, since tight binding needs a quadratic model. '
         'Any other stated model is supported there, and the span of the KD is its support since a model has '
         'no quote of its own.\n'
         'Protein range. The lowest protein concentration at most 0.25 times the KD for full (about a fifth '
         'of the probe shifted; the usual series starts near a tenth of the KD), none at 1 (half is already '
         'shifted in the first lane, so the lower arm of the curve was never sampled); the highest at least '
         '5 times for full (about 83 percent shifted, so the plateau is defined by data; the usual series '
         'reaches ten times), none at 1 (the top lane is only at the KD and the KD is an extrapolation). '
         'Between the ends the ramp is linear in the one-site occupancy x / (1 + x), the share of the '
         'binding curve covered (0.5 times the KD gives 0.56 at the low end; 2 times gives 0.50 and 3 times '
         '0.75 at the high end), so little is asked of a point that adds little to the curve. The weaker of '
         'the two ends counts, and either end conflicting makes the criterion conflicting.\n'
         'Shifted fraction at the top. Full at 80 percent, none at 50 (at 50 the highest concentration is '
         'only the KD), linear between. When the paper states the fitted plateau the fraction is read as a '
         'percent of that plateau, capped at 100, because part of a probe can be inactive and cap the shift '
         'below 100 percent; without it the reference is the whole probe. The 80 is about what 4 times the '
         'KD gives.\n'
         'Lanes of the titration. Six for full, and the degree is (n - p + 1) / (6 - p + 1) with p = 2, the '
         'two parameters of the one-site fit, n counted as p below it: 2 lanes or fewer 0.2, 3 0.4, 4 0.6, 5 '
         '0.8, 6 or more 1.0. With two lanes the curve passes through every point and tests nothing about '
         "the isotherm, but the KD is still a measured one (each lane's shifted fraction is normalised by "
         "that lane's own free probe), so the KD itself is one unit and each lane beyond the fit's "
         'parameters is one more independent check. A short series is weak evidence, not evidence against, '
         'so it is never conflicting.\n'
         'Shifted species. One is supported. More than one with an apparent KD is conflicting when the model '
         'fitted is one-site or quadratic (the KD is then not one constant), supported when it is a Hill, '
         'two-site or other model, unknown when no model is stated, and not_applicable when there is no KD. '
         'It is a categorical mismatch of a count against a model, so it has no degree.\n'
         'Replicates. Three independent experiments for full, otherwise sqrt(n / 3) capped at 1 (one gel '
         '0.58, two 0.82), never conflicting for a stated count; independence not stated as yes is unknown, '
         "and stated as no it is the grader's own conflict. A gel shift KD varies mainly between gels (probe "
         'labelling batch, gel temperature, dissociation during the run), and the standard error of a mean '
         'over n independent gels falls as 1 / sqrt(n), the same sd squared over n the converter uses for '
         'the variance; one gel still gives the KD. Lanes of one gel are not replicates.\n'
         'Exact factors (nanomolar and minute conversions, the percent of a whole) decide nothing. The '
         'choice of scale (linear, log of a fold, occupancy) is the point to copy to another method: put '
         'each value on the scale on which the thing it guards against actually grows.'}
