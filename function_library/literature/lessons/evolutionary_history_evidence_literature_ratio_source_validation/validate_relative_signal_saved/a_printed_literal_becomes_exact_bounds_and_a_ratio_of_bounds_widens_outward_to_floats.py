LESSON = {'topic': 'How a printed literal (a ratio, a percentage, a limit, a pair of signals) becomes exact bounds, a '
          'ratio of bounds and a float interval that always contains the exact one',
 'use_when': 'turning a number printed with a comparator or a percent sign, or two printed signals, into '
             'values a later step can judge when a limit must stay a range, a denominator must be shown to '
             'be positive, and rounding to floats must never make a reported value look narrower than it is',
 'files': ('task.py',),
 'says': 'The arithmetic of this family lives in the validation module, and the reader, the calculator and '
         'the saved check all call the same functions.\n'
         'Parse. A literal is an optional comparator (<, <=, >, >= or the single signs), a signed decimal '
         'with an optional exponent; for a percentage the numerator must end in a percent sign. It becomes '
         'an exact fraction (kept as text numerator and denominator) and a float. Text that is not a number '
         "('ND', 'n.d.') is 'unsupported_expression' and supplies no limit; a negative signal is refused "
         "('negative_reported_signal_unsupported'); 'less than 0' is unsupported; an exponent too large to "
         "expand, or a nonzero value the float cannot hold, is 'numerical_model_range'.\n"
         "Bounds. A point is the closed interval of that value; 'less than' and 'at most' give the interval "
         "from 0 up to the value (open or closed at the value); 'more than' and 'at least' give the interval "
         "from the value upward without end. A percentage's numerator is divided by 100. A limit therefore "
         'stays a range, a ratio of it has no point value and only a domain, and the domain is a domain of '
         'reported values and not a sampling confidence interval.\n'
         'Pair. A ratio of two printed signals needs a supported common scale (a different scale gives '
         "'signal_scales_differ', anything unresolved gives 'signal_scale_unresolved') and a denominator "
         'shown to be positive: its lowest value must be above zero, or zero but not included '
         "('positive_denominator_not_established'). The quotient is then taken between the bounds, endpoint "
         'by endpoint, with the open or closed ends carried through; a point over a point is an exact '
         "fraction. Dividing 3 by 'more than 2' gives the open interval from 0 to 1.5.\n"
         'Floats. Every exact bound is rounded outward to the next float on its own side (the lower bound '
         'down, the upper bound up), so a point that is not exactly a float becomes a thin interval, and the '
         'float interval always contains the exact one. The difference from the reference (ratio less 1) and '
         'the natural log are carried the same way, a log bound widened one float step outward; the log is '
         'the positive branch only, so a domain that reaches zero has no lower log bound and one wholly at '
         'or below zero has none. The log of an exact fraction is taken with decimal arithmetic of more '
         'digits than the fraction has, so that a ratio very near 1 is not turned into exactly 0 by a '
         'float.\n'
         "Fixed numbers: the 50 extra digits of the log's precision, the single step of outward rounding and "
         'the 4300-digit default of the exponent guard exist only to keep the arithmetic exact and '
         'containing; no decision of an Episode turns on any of them.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_ratio_source_calculations.py',
              "_component_facts takes each cell's value, candidates and domains from _transform and "
              '_domain_transform'),
             ('literature/evolutionary_history_evidence_literature_ratio_source_inputs.py',
              '_reading_key and read_relative_signal_source_inputs call _operand and _ratio_reading when a '
              'reading is made')),
 'leads_to': [('literature/lessons/experimental_activity_evidence_literature_rate_domains/native_domain_trace/a_printed_limit_stays_a_limit_through_the_arithmetic.py',
               'The same principle in the family of rates: a printed limit stays a limit through interval '
               'arithmetic.'),
              ('literature/lessons/evolutionary_history_evidence_literature_ratio_calculations/populate_relative_signal/a_printed_relative_signal_is_a_ratio_only_as_an_exact_point_and_its_readings_give_one_value_only_when_all_agree.py',
               'The cells these bounds feed: when a ratio, a difference and a log get a value, and when they '
               'stay empty with every candidate kept.'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_domains/apply_native_domains/an_exact_interval_is_handed_on_as_floats_that_can_only_be_wider_and_a_cell_takes_only_what_its_slots_can_hold.py',
               'How the rate family hands an exact interval on as floats and fits it into cells that hold '
               'one value or one threshold.'),
              ('literature/lessons/experimental_activity_evidence_literature_kinetic_validation/validate_saved_kinetic/how_far_the_check_of_a_saved_sheet_derives_again_associations_only_or_every_value_rebuilt_from_saved_text.py',
               'How the check of a saved sheet uses this same arithmetic to derive every reading and cell '
               'again, so building and checking cannot disagree.'),
              ('literature/lessons/experimental_activity_evidence_literature_ratio_source_storage/LiteratureRatioSourceRepository/a_printed_signal_goes_from_the_episodes_nomination_to_the_cell_a_grader_takes_through_five_pieces_that_each_take_only_what_the_last_saved.py',
               'The whole path this arithmetic is shared along: the reader parses with it, and the '
               'calculator and the saved check call the same facts, so building and checking cannot '
               'disagree.')]}
