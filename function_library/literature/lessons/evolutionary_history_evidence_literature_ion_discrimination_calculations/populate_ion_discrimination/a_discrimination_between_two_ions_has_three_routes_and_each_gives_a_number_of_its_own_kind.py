LESSON = {'topic': 'A discrimination between two ions has three routes, and each gives a number of its own kind that '
          'is never turned into another: a ratio of two saved activities, a ratio the source itself reports, '
          'and a division of two reported limits',
 'use_when': 'working out how strongly a transporter or channel prefers one ion or substrate over another '
             'from published results, where the evidence may be two measured activities of one construct, '
             'one printed selectivity or permeability ratio, or only two printed rates or detection limits, '
             'and each must keep the meaning the source gave it',
 'files': ('task.py', 'credit.py'),
 'says': 'Point: populate_ion_discrimination(extraction) takes what the reader produced and returns one '
         'sheet of ten cells, of which only those of the chosen route are filled; the others stay in the '
         'sheet empty with the reason route_not_applicable. It judges nothing: no reliability probability, '
         "no inversion of a flux equation, no target transfer, no credit, no grade; the sheet's grade and "
         'credit are null. The three routes are built differently because the three kinds of evidence mean '
         'different things, and the sheet says which it is.\n'
         'Route compiled_activity_pair. Two activities already saved by the compiled-assay calculator (each '
         'a corrected activity in per minute), one for the preferred ion and one for the alternative. The '
         'sheet copies them (preferred_activity, alternative_activity) and makes activity_ratio = preferred '
         '/ alternative, log_activity_ratio = ln of it, and for each of the two a first-order variance and a '
         'standard uncertainty from a supplied covariance of the two activities (see the lesson on when the '
         'ratio is made). A ratio with a negative activity is kept but marked '
         'signed_activity_estimator_ratio and estimator_comparison_only. The origin of the ratio, log and '
         'variance cells is derived, graph_derived or synthetic by where the two activities came from.\n'
         'Route reported_ratio. One printed ratio (a permeability ratio, a transport selectivity ratio or a '
         'summary ratio across assays). Only reported_selectivity is filled, with the number as printed: a '
         'point is populated; a printed limit is bounded, with the limit in threshold, value empty and the '
         "relation kept. It is accepted only if the source quantity's stated meaning is one of those ratios; "
         'a quantity of another meaning, such as a rate, leaves it empty (different_physical_quantities), '
         'and an unknown or conflicting meaning leaves it empty with source_quantity_meaning_unknown. '
         'Nothing is calculated, so the sheet marks it as reported and calculated not being separate '
         'experiments.\n'
         'Route reported_threshold_pair. Two printed numbers, points or limits, one for each ion. Each fills '
         'its own activity cell as printed (a point as populated, a limit as bounded with its reported '
         'domain). Their quotient is nominal_threshold_ratio, both brought to per second by an exact scale, '
         'status conditional_arithmetic, with the limitations '
         'nominal_threshold_arithmetic_not_physical_bound, denominator_positive_condition and '
         'paper_summary_not_construct_specific. Beside it nominal_domain holds the values the quotient can '
         "take if the denominator is positive: the numerator's lower end over the denominator's upper end "
         "(zero when the denominator has no upper end), up to the numerator's upper end over the "
         "denominator's lower end (unbounded above when the numerator is, or when the denominator's lower "
         'end is zero or absent, as for a denominator printed only as an upper limit). It is set arithmetic '
         'on a stated branch, never a confidence interval; zero_denominator_case says whether zero lies '
         "inside the denominator's reported domain. The limit is kept as a limit through the division, as "
         'the printed-limit lesson teaches; here the exact domain is taken only on the positive branch and '
         "is empty if the limits cannot fit it (the numerator's lower end is absent or negative, or the "
         "denominator's lower end is negative or its upper end is not above zero).\n"
         "Why they are separate: the sheet's four kinds of number (the estimator's arithmetic, the domain "
         'the source reported, the nominal arithmetic on printed thresholds, and a physical bound the source '
         'supports) answer different questions; a printed threshold is neither an observed rate nor a bound '
         'on the true rate, and dividing two such thresholds is arithmetic on printed values only. Each cell '
         'therefore carries its own domain field (the sheet-schema lesson) and none is converted to '
         'another.\n'
         'Where it is read: the grader of a transport experiment takes five of the ten cells as a measured '
         'effect: the two activities as transport rates, activity_ratio and reported_selectivity as a '
         'transport-rate ratio, and log_activity_ratio as its log. The variance cells, the standard '
         'uncertainties and nominal_threshold_ratio are not among them.\n'
         'Fixed numbers: the square root of a variance is taken at eighty decimal digits, which only keeps '
         'the arithmetic accurate; all other arithmetic is exact on fractions of the printed numbers, a '
         'result that cannot be shown as a finite float is empty with numerical_model_range, and the scale '
         'of one over sixty from minutes to seconds is a definition. No decision of an Episode turns on any '
         'of them.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_ion_discrimination_inputs.py',
              'read_ion_discrimination_inputs: how the extraction of each route is made, and the closed '
              'lists of reasons and limitations a cell may name (ion_discrimination_sheet_schema)'),
             ('literature/evolutionary_history_evidence_literature_ion_discrimination_numbers.py',
              'read_ion_number: how a printed limit or approximation is read so that this calculator can '
              'keep it'),
             ('literature/evolutionary_history_evidence_literature_assay_grading_inputs.py',
              "EFFECT_ROUTES: the five cells a transport experiment's grader takes as a measured effect"),
             ('literature/experimental_activity_evidence_literature_ion_discrimination_calculations.py',
              'the same code for the other kind of evidence')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_ion_discrimination_calculations/populate_ion_discrimination/a_ratio_of_two_activities_is_made_only_when_what_makes_it_a_discrimination_is_stated.py',
               'the route of two saved activities: what has to be stated before the ratio and its variance '
               'are made'),
              ('literature/lessons/evolutionary_history_evidence_literature_ion_discrimination_inputs/ion_discrimination_sheet_schema/a_cell_keeps_apart_the_domain_the_source_reported_the_arithmetic_made_and_a_physical_bound_the_source_supports.py',
               'the four kinds of range a cell of this sheet may carry, each under its own name'),
              ('literature/lessons/evolutionary_history_evidence_literature_ion_discrimination_inputs/ion_discrimination_population_schema/the_form_asks_for_the_route_and_for_every_relation_that_makes_two_rates_comparable.py',
               'the form where the route is chosen and each number is given as a place in a quoted passage'),
              ('literature/lessons/experimental_activity_evidence_literature_rate_domains/native_domain_trace/a_printed_limit_stays_a_limit_through_the_arithmetic.py',
               'the same rule for a printed limit in the rate family, where the interval is the box of all '
               'combinations'),
              ('literature/lessons/evolutionary_history_evidence_literature_assay_grading_inputs/read_assay_grading_inputs/a_held_cell_or_printed_number_enters_the_common_sheet_as_one_operand_routed_by_its_quantity_keeping_its_limits_origin_and_measurements.py',
               "how the grader takes the five cells it routes as a measured effect, keeping each one's "
               'limit, origin and measurements'))}
