LESSON = {'topic': 'A reported spread is read with its statistic, unit, count and what was repeated, kept beside the '
          'arm, and never turned into the variance of a contrast',
 'use_when': 'carrying the error bars, standard deviations, intervals and counts that a paper prints for a '
             'measurement, when a later step needs a variance and must not be handed one that the printed '
             'numbers do not establish',
 'files': ('task.py',),
 'says': 'finish_controlled_response_arm reads the uncertainty the Episode nominated for an arm as separate '
         'pieces, each a selection in the text, none a typed number: the statistic (sd, sem, ci, '
         'unspecified, unreported, unknown or conflicting), the magnitude or the interval, the confidence '
         "level, the count, how the spread's unit relates to the response's (the same, or its own explicit "
         'unit), what was repeated (biological preparations, technical measurements, unspecified) and what '
         'the estimate summarizes (a fit to an averaged curve, a spread between fitted parameters). Each '
         'piece keeps its own passage and its own status, and a piece that cannot be read is kept with a '
         'diagnostic instead of refused, except a span that cuts a number short or a selector that does not '
         'fit its passage, which refuse the call.\n'
         "Code then checks that the pieces fit together. A statistic of 'unreported' with any piece given, a "
         "statistic of 'ci' with a magnitude given, or an sd or sem with an interval or a confidence level, "
         "makes the statistic conflicting, and says so. A spread whose unit differs from the response's "
         'while it is said to be the same, whose printed unit disagrees with its stated unit, or whose unit '
         'relationship is stated as conflicting, loses its unit, and a spread without a supported unit has '
         'no numeric value (source_uncertainty_unit_unknown). A count is kept only if it is exact. What '
         'comes out is one canonical record per arm; it travels beside the arm and onto the raw cells that '
         'are returned for it, and it never enters the variance of any contrast. That variance comes only '
         'from a covariance the source supplies for the measurements concerned.\n'
         'Why: the instruction for this family says that a standard deviation and a count do not by '
         'themselves establish dependence or a noise model, and asks that what each interval or error bar '
         'means be established and that numerical precision not be invented. So the spread is kept with its '
         'meaning, for a reader to see, and not turned into the number that would make a contrast look '
         'precise.\n'
         'When the other design is right: where a spread, a count and what they stand for (independent '
         'units, the kind of mean) are established, a precision of one reported mean can be worked out from '
         'them as far as their stated meanings allow; that is a calculation of its own, not a step of this '
         'reader.\n'
         'Fixed numbers: none. A confidence level is kept as a fraction strictly between 0 and 1, read from '
         'a printed percentage; that is the range a level can have.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_controlled_response_storage.py',
              '_component_rows puts reported_uncertainty and its unit on each native raw row, beside the '
              'cell and not in it'),
             ('literature/evolutionary_history_evidence_literature_controlled_response_local_calculations.py',
              "carries the printed spread beside a reading's raw cell, and gives the pair's variance only "
              'from the covariance document')),
 'leads_to': [('literature/lessons/literature_perturbation_calculations/populate_source_summary_restoration/how_precise_a_reported_mean_is_from_its_spread_and_count.py',
               'the calculation that does use a spread and a count for how precise a mean is, and the '
               'meanings they must have first'),
              ('literature/lessons/evolutionary_history_evidence_literature_kinetic_summary_precision_calculations/populate_kinetic_summary_precision/the_precision_of_one_reported_mean_keeps_three_counts_apart_and_what_the_source_supports_beside_what_is_stipulated.py',
               'the family that works out the precision of one reported mean from its SD and count, keeping '
               'three counts apart and naming every assumption it uses'),
              ('literature/lessons/evolutionary_history_evidence_literature_controlled_response_owner_calculations/populate_controlled_response_owner/a_controlled_response_is_summed_over_the_physical_measurements_its_arms_are_and_one_pair_of_arms_is_the_same_sum_cut_to_two.py',
               'where the variance of a contrast does come from: a covariance document the source supplies, '
               "checked whole and projected onto the arms' measurements"),
              ('literature/lessons/evolutionary_history_evidence_literature_kinetic_inputs/read_kinetic_inputs/the_spread_printed_beside_a_value_is_read_in_parts_each_as_a_literal_and_the_parts_must_agree_before_anything_is_converted.py',
               'the reader of a spread in parts that this one takes its interval and confidence-level '
               'readers from, and the rule that the parts must agree with the statistic'),
              ('literature/lessons/evolutionary_history_evidence_literature_controlled_response_population/populate_controlled_response/every_reading_and_every_nominated_way_of_reading_the_experiment_is_worked_out_apart_and_a_cell_is_unaffected_only_when_all_agree.py',
               'the whole path this finish is one stage of: the form, the staged reading of each arm, which '
               'reading stands for the arm, and how the cells built on the arms are compared')]}
