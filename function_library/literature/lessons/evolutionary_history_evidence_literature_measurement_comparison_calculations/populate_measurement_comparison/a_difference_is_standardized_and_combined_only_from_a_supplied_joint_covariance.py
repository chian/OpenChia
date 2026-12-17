LESSON = {'topic': 'The variance of a difference between two reported estimates, its standardized form and the '
          'weighted combination of the two come only from a supplied joint covariance of those estimates, '
          'never from a printed spread, and each cell says whether that covariance was known or estimated',
 'use_when': 'putting a variance on the difference of two published estimates, or asking how far apart they '
             'are in units of their own uncertainty and what one best estimate of a shared quantity would '
             'be, where the two estimates may share error (the same preparation, instrument or fit) so that '
             'treating them as independent would be wrong, and where a reported standard deviation or '
             'standard error of each is not enough to say how they vary together',
 'files': ('task.py',),
 'says': 'Point: the cells difference_variance, difference_standard_uncertainty, standardized_difference, '
         'squared_standardized_difference, weight_left, weight_right, combined_estimate, combined_variance '
         'and combined_standard_uncertainty of populate_measurement_comparison are worked out in exact '
         'arithmetic from one thing: a joint covariance matrix of the two selected estimates, supplied as a '
         'document of its own. A printed SD or SEM of each estimate is kept by the reader as a reported '
         "spread whose stated meaning is 'not a joint estimator covariance', and these cells never use it, "
         'nor infer a covariance from an SD and a count of repeats. With no covariance the cells are empty '
         'with the reason covariance_not_supplied (or joint_covariance_incomplete when the blocks given do '
         'not cover every pair of the estimates, or not positive semidefinite when they together cannot be a '
         'covariance).\n'
         'The arithmetic. With c_left and c_right the conversion multipliers and C the covariance of the two '
         'estimates, the variance of the difference of the converted values is c_left^2 C_ll + c_right^2 '
         'C_rr - 2 c_left c_right C_lr. It needs only the conversions, the endpoint and the denominator to '
         'be established (the same rung as the descriptive protocol difference), not a common model: how '
         'uncertain the printed difference is does not depend on whether the two estimate one quantity. The '
         'standardized difference is D over the square root of that variance, signed by D, and its square is '
         'D^2 over the variance. The two weights are the generalized least squares weights, (V_R - C_LR) '
         'over (V_L + V_R - 2 C_LR) for the left and the mirror for the right, the combined estimate is the '
         'weighted sum, and the combined variance is (V_L V_R - C_LR^2) over the variance of the difference. '
         'These last seven are the claim that both estimate one common unbiased quantity, so they open only '
         'on the same premises as the common_* comparison cells, and in addition the selected common model '
         'must say what its variance means: its declared variance interpretation must be the joint '
         'covariance of the estimators, known or estimated, matching what the covariance document says '
         '(otherwise variance_meaning_mismatch). A common model that does not request a combination leaves '
         'the weights and the combined cells empty.\n'
         "Known and estimated are not interchangeable. Every one of these cells carries the covariance's "
         'status and its interpretation names it (known covariance standardization, or estimated covariance '
         'plug-in standardization; the same for the common estimate): an estimated covariance is used as if '
         'it were the true one, the sheet says so in its assumptions (estimated weights treated as plug-in), '
         "and its sampling distribution is always 'not assumed': no reference distribution, p value or "
         'threshold is produced. Checking a saved sheet refuses a cell whose variance status is estimated '
         'but whose interpretation says known covariance standardization.\n'
         'When the variance of the difference is zero. If the two values are also equal, the combined '
         'estimate is their shared value and the combined variance is the common variance (positive '
         'semidefiniteness forces both variances and the covariance to be equal), so these two cells are '
         'filled; the weights are unavailable because every allocation of unbiased weights is as good as '
         'another (nonunique_gls_weights), and the standardized difference is unavailable (a known '
         'covariance needs a positive discrepancy variance; an estimated one is a zero plug-in variance). If '
         'the values differ although the variance of the difference is zero, a known covariance makes the '
         'claim impossible (inconsistent_deterministic_constraint, on the standardized, weight and combined '
         'cells) and an estimated one leaves the combined estimate unidentified. The cells say which of '
         'these holds instead of dividing by zero.\n'
         'How the covariance reaches the sheet: the reader accepts a covariance document only for the exact '
         'measurements it names (the covariance lesson of the reader); the calculator takes the blocks that '
         'are available and cover any of the needed estimates, requires them together to give every pair of '
         'the needed estimates, requires the matrix over exactly those estimates to be positive '
         "semidefinite, and takes the status 'estimated' if any block is estimated. A block that conflicts "
         'with another over the same estimates was already made unavailable by the reader, and where no '
         'other block covers them a cell names covariance_overlap_conflict instead of choosing one.\n'
         'Fixed numbers: the square root of a value that is not an exact square is taken to 80 decimal '
         'digits, and the work before it stays in exact fractions so that nothing overflows before the final '
         'float; no tolerance is used to decide positive semidefiniteness or a zero variance (both are '
         'exact). No decision of an Episode turns on any of them.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_measurement_comparison_inputs.py',
              '_covariance reads a covariance document into a block and _mark_covariance_overlaps makes '
              'conflicting blocks unavailable; the calculator only takes what those two keep'),
             ('literature/evolutionary_history_evidence_literature_measurement_comparison_storage.py',
              'PROJECTION marks these nine components, and the two variance cells of the optical correction, '
              "as the ones that use a covariance, and a returned row names the covariance's source, status, "
              'origin and derivation but not its matrix')),
 'leads_to': [('literature/lessons/experimental_activity_evidence_literature_binding_models/binding_model_operand_keys/a_covariance_belongs_to_named_physical_measurements.py',
               'a covariance is accepted only for the exact measurements it describes: the rule these cells '
               'depend on'),
              ('literature/lessons/evolutionary_history_evidence_literature_measurement_comparison_inputs/read_measurement_comparison_inputs/a_covariance_document_is_read_exactly_and_kept_only_if_it_fits_the_estimates_it_names.py',
               'how the reader turns each covariance document into a block, and why a bad one is kept as an '
               'unavailable block with its reason'),
              ('literature/lessons/evolutionary_history_evidence_literature_measurement_comparison_calculations/populate_measurement_comparison/two_reports_of_one_quantity_are_put_on_one_scale_and_compared_in_steps_each_open_only_under_what_it_needs.py',
               'the ladder of steps whose common-quantity premises the weights and the combined cells also '
               'need'),
              ('literature/lessons/experimental_activity_evidence_literature_binding_models/populate_binding_model/a_likelihood_ratio_only_under_a_declared_model_and_a_supplied_covariance.py',
               'the same refusal to make a likelihood from a spread alone, where the quantity is a direction '
               'rather than a difference'),
              ('literature/lessons/literature_perturbation_calculations/populate_source_summary_restoration/how_precise_a_reported_mean_is_from_its_spread_and_count.py',
               'what a printed spread and a count can and cannot give, where no covariance is supplied'),
              ('literature/lessons/experimental_activity_evidence_literature_measurement_comparison_calculations/populate_measurement_comparison/the_path_of_a_comparison_from_a_models_selection_to_a_cell_a_judge_reads.py',
               "the whole path these cells are one step of, from the model's selection of the two estimates "
               'to the saved cell a judge reads')]}
