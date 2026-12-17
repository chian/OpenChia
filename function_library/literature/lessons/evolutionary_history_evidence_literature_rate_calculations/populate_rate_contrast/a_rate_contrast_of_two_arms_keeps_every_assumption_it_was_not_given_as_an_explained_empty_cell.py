LESSON = {'topic': 'A contrast of two reported rates (reference arm against test arm): the point comparison needs no '
          'assumption, each statement of uncertainty is made only under an assumption the request declared, '
          'and what is not declared stays an empty cell with its reason',
 'use_when': 'comparing the rate of a measured endpoint in two arms of one experiment (a control and a '
             'changed preparation) from a table or from quoted operands, giving the drop, the retained '
             'fraction and how sure the difference is, without assuming that groups are independent or that '
             'spreads are normal',
 'files': ('task.py',),
 'says': 'populate_rate_contrast(extraction, reference_arm=, test_arm=, reference_condition=, '
         'test_condition=, dependence=, observation_model=) takes an extraction the reader already made and '
         'validated, picks one row for each named arm, and returns a sheet of ten cells: reference_rate and '
         'test_rate (each moved to the base unit of its dimension by the unit table: nmol to umol, per_s to '
         'per_min), rate_difference (reference minus test), retained_fraction (test over reference), '
         'fractional_decrease (one minus that), reference_mean_se, test_mean_se, difference_se, '
         'signed_profile_log_ratio and source_signed_index. Every cell holds its value, unit, status, '
         'formula, the source rows it was made from, its origin, why it is empty, and conditional_on. The '
         'sheet says what it is not: it is the rate of the endpoint that was measured on the preparation '
         'that was measured (oxygen consumption does not become product formation), and its annotation '
         'credit and its product-rate fields are null.\n'
         'What needs nothing and what needs an assumption. The first five cells are arithmetic on two '
         'printed values and are filled whatever the request assumes. The two standard errors, and the '
         'difference_se made from them, are statements about how sure the numbers are, and are filled only '
         'as far as the request declared. A reported SEM is kept as printed (moved to the base unit) with no '
         'model, and is never turned back into a spread. A reported SD becomes an SE (SD over the square '
         'root of the count) only when observation_model is independent_normal_groups, the count is given '
         'and at least two, and the SD is positive; the cell then lists independent_normal_groups in '
         'conditional_on. difference_se (the square root of the two squares added) is filled only when '
         "dependence is 'independent', and then lists independent_groups too. With dependence left 'unknown' "
         'the cell is empty with dependence_unknown, never filled as if independent. The model is a choice '
         'made by the request and not read from a count, an error-bar label or a sampling-basis word: a '
         'count of repeats does not show that the repeats were independent preparations.\n'
         'How the two rows are found, and what refuses. An arm with no row empties the cells that need it '
         '(missing_reference_arm, missing_test_arm); an arm that has more than one distinct row empties them '
         '(ambiguous_..._arm) rather than averaging, and a row whose status is unavailable, censored or '
         'conflicting empties them with that status as the reason. A row that is the same source row under '
         'both arms, or two different rows that carry one source identity, gives '
         'conflicting_source_identity: relabelling one row as the other arm cannot make an independent '
         'comparison, even when the two values happen to be equal. These are empty cells, not errors, so the '
         'cells that do not need the missing part stay filled. What does raise: the same arm named twice, a '
         'blank selection, a row of a selected arm under another condition than the one selected, and (from '
         'a table) arms with another endpoint or normalization or with rate units of another dimension; from '
         'quoted operands the last three come back as a reason on the pair instead (the endpoint or '
         "normalization relationship the source states is not 'same', incompatible_rate_dimensions, or one "
         'observation reused for both arms). A reference rate of zero gives zero_reference_rate for the two '
         'fractions; a value that underflows to zero or is not finite gives numerical_model_range or '
         'nonfinite_calculation.\n'
         'Use it when each arm is one reported rate with its own spread. Where each arm reports several '
         'observations to be summarised first, the replicate and observation families of the same group have '
         'calculators of their own for that; this one does not average.\n'
         "A printed limit ('< 0.1') on one arm: from a table the arm's cells stay empty "
         "(censored_measurement); from quoted operands the arm's own rate cell keeps the limit as threshold "
         'and bound, and the contrast cells get a bound only from the interval arithmetic of the native '
         'domain step, which this function runs at its end only when native_bound_version is passed '
         '(populate_native passes it); the cell arithmetic above infers none from a limit.\n'
         "Fixed numbers: none takes a decision. The unit multipliers are the units' definitions; the count "
         'of at least two is what a sample SD needs; the cells are values to be judged later, not judged '
         'here.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_rate_storage.py',
              'populate calls this calculator on a table read by read_rate_table; populate_native calls it '
              'on quoted operands, with the dependence and model the selection declared, which must be the '
              'ones passed here'),
             ('literature/evolutionary_history_evidence_literature_rate_reader.py',
              'the table reader whose output this takes: it filters nothing, averages no repeated arm and '
              'infers no independence'),
             ('literature/evolutionary_history_evidence_literature_rate_native_inputs.py',
              'native_pair_reason: the pair-level reasons (endpoint or normalization not the same, one '
              'observation reused)'),
             ('literature/evolutionary_history_evidence_literature_rate_replicate_calculations.py',
              'the contrast for arms that report several observations, summarised with explicit '
              'sampling-unit denominators')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_rate_calculations/populate_rate_contrast/the_evidence_that_two_rates_differ_is_a_profile_over_two_unknown_variances.py',
               'how the last two cells, the profile log ratio and its index, are worked out and what they '
               'need'),
              ('literature/lessons/experimental_activity_evidence_literature_rate_calculations/populate_rate_contrast/the_same_contrast_from_a_table_or_from_quoted_operands_differs_in_who_declares_the_model_and_in_how_limits_travel.py',
               'how the table route and the quoted route into this calculator differ in who declares the '
               'model and in how a printed limit travels'),
              ('literature/lessons/experimental_activity_evidence_literature_rate_domains/native_domain_trace/a_printed_limit_stays_a_limit_through_the_arithmetic.py',
               'how a printed limit on an arm gives the contrast an interval instead of an empty cell'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_replicate_calculations/summarize_rate_replicates/estimates_from_what_a_reader_kept_count_in_the_unit_the_design_names_and_use_only_a_whole_set.py',
               'the calculators for arms that report several observations, which count in the unit the '
               'design names before any contrast is made'),
              ('literature/lessons/literature_perturbation_calculations/populate_source_summary_restoration/how_precise_a_reported_mean_is_from_its_spread_and_count.py',
               'how precision is taken from a printed spread and count, and what a spread and a count never '
               'supply'))}
