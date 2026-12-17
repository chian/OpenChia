LESSON = {'topic': 'How a precision cell meets the experiment grader: its squared unit and its count are the forms a '
          'grader accepts for a variance and for degrees of freedom, its row says the variance is estimated, '
          'and the table of cells that may stand as the measured effect has no entry for this family',
 'use_when': 'naming the precision of a reported value (its variance of the mean or its degrees of freedom) '
             'as an operand of a grader that weighs how well a measured effect fits a prediction, and '
             'knowing what that grader will accept, refuse or mark',
 'files': ('task.py', 'credit.py'),
 'says': 'Point: summary_precision_cells_schema is the form a returned cell of this family is checked '
         "against when a grader is given it. The grader's reader lists this family's cells among the sheets "
         'whose components may be named as a quantity (namespace, sheet_ref and component), fetches exactly '
         'that one row, refuses the call unless exactly one row of that sheet and component comes back, and '
         "validates it against this form. Nothing else in this lesson is the grader judging: the grader's "
         'own checks are read here only for what they do with a cell of this family.\n'
         'What the grader reads of a cell. A cell counts as a point only if it is populated, has a value and '
         "no reason, and is not approximate; an approximate cell (the parameter was printed as 'about 20') "
         'reaches the grader as unavailable, with the reason '
         'approximate_component_requires_uncertainty_model, so the relative cells and the interval ends of '
         'an approximate parameter are not taken as points, while the variance of the mean, which carries no '
         "approximate mark, is. The quantity takes the cell's origin (reported, derived, proposed, "
         "synthetic), so the confidence level, whose origin is 'proposed', reaches the grader as proposed, "
         "and a row of a synthetic fixture makes the quantity synthetic. The spans listed in a row's "
         'dependency_locations become physical source-span keys of the quantity (an identity made from the '
         "span's artifact, start and end).\n"
         'Variance and degrees of freedom. The grader accepts a variance of an effect only in the squared '
         "form of the effect's unit, and non-negative; the squared names this calculator writes (uM_squared, "
         'per_min_squared, uM_inverse_squared_min_inverse_squared) are the ones it accepts for an effect in '
         'uM, per_min and uM^-1min^-1. Its degrees-of-freedom operand must have the unit count or '
         'dimensionless and be above zero, and the degrees-of-freedom cell of this family has the unit '
         "count. A prediction model that declares its variance known is refused when the variance cell's row "
         "carries a contribution whose variance meaning begins 'estimated_', which every row of this family "
         'does (estimated_random_mean_precision_not_known_population_variance); a Student-t model is marked '
         'as using the estimated mean variance as its squared scale and as not inferring the sampling model '
         'from a reported SD. The grader also asks, of any variance operand, whether it is the variance of '
         'this exact estimate, with its corrections and shared measurements; the answer comes from the '
         'interpretations given to the grader (variance_correspondence), not from this family.\n'
         'Not an effect route: the grader keeps a table (EFFECT_ROUTES) that says which assay type and '
         'quantity kind a cell of a family may stand for as the measured effect, and it carries the comment '
         'that variance, error bars and previous evidence scores are not measured effects. This family has '
         'no entry in it, and the check against the table is made only for a family that has an entry, so a '
         'cell of this family named as the effect meets no route check there. The cells are the precision of '
         "a value, not the value's contrast.\n"
         'Fixed numbers: none.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_assay_grading_inputs.py',
              "SOURCE_SCHEMAS lists this family's cell form; _component reads one row, its status, "
              'approximate mark, unit, origin and dependency_locations; EFFECT_ROUTES has an entry for the '
              'kinetic contrast cells and none for this family'),
             ('literature/evolutionary_history_evidence_literature_assay_grading.py',
              'the effect_variance and effect_degrees_of_freedom operands: their unit checks, and the '
              'conditions a Student-t model carries'),
             ('literature/evolutionary_history_evidence_literature_kinetic_summary_precision_calculations.py',
              'where the squared-unit names, the count unit, the proposed origin and the approximate mark of '
              'each cell are set')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_kinetic_summary_precision_storage/LiteratureKineticSummaryPrecisionRepository/a_returned_cell_cites_only_the_route_that_made_it_and_context_comes_back_in_windows_the_parent_chose.py',
               'what a returned row carries: the route that made the cell, its conditions and its spans'),
              ('literature/lessons/evolutionary_history_evidence_literature_assay_grading_inputs/read_assay_grading_inputs/a_held_cell_or_printed_number_enters_the_common_sheet_as_one_operand_routed_by_its_quantity_keeping_its_limits_origin_and_measurements.py',
               'how a held cell enters the grading sheet as an operand routed by its quantity, keeping its '
               'origin and measurements'),
              ('literature/lessons/evolutionary_history_evidence_literature_kinetic_summary_precision_calculations/populate_kinetic_summary_precision/the_precision_of_one_reported_mean_keeps_three_counts_apart_and_what_the_source_supports_beside_what_is_stipulated.py',
               'where the squared units, the count unit, the proposed origin and the approximate mark a '
               'grader reads are set'))}
