LESSON = {'topic': 'A calculated sheet carries, beside its numbers, the assumptions it actually made, how its inputs '
          'depend on one another, and a fixed list of what it cannot establish, so that a later judge reads '
          'each number with its standing and does not infer it',
 'use_when': 'handing derived numbers to a judge that must not read agreement, a variance or a corrected '
             'value as more than it is: wherever a calculation rests on a model that was declared or '
             'stipulated, on estimates that may share a physical source, or on an uncertainty that was '
             'estimated and not known',
 'files': ('task.py', 'messages/final_to_parent.py'),
 'says': 'Point: besides its cells, the sheet populate_measurement_comparison returns holds three lists: '
         'dependence and assumptions, which code builds from the inputs and the cells, and remaining limits, '
         'which is fixed.\n'
         'dependence. Roles that share one physical estimate (the same physical owner key, or the same owner '
         'key where there is no physical one) are listed together with the relation shared_primitive. Beside '
         'that, one entry names the compared roles (left and right, those that were selected) with the '
         'sampling relation the selection stated, if it is one of repeated representation, shared physical '
         'estimate, paired observations supported or independent preparations supported; any other stated '
         'value (independence not established, unknown, conflicting) is recorded as sampling_unknown. '
         'Nothing is inferred to be independent: an estimate that was not shown independent is not recorded '
         'as independent.\n'
         'assumptions. Each is added by a condition on what was selected or on the cells, not by whether a '
         'particular requested cell was populated: the common unbiased quantity model when one was selected; '
         "the fixed reaction conversion when either side's conversion is of that kind; the linear mixture on "
         'the selected estimate scale when the optical model declares that applicability supported; the two '
         'stipulations of the interference scenario when each is a stipulated sensitivity; first order '
         'covariance propagation when any variance cell of the optical correction is available; estimated '
         'weights treated as plug-in when the covariance of the two compared estimates was estimated and not '
         "known. One assumption is always there: no reference distribution is assumed; every cell's sampling "
         'distribution reads not_assumed, and the sheet offers no threshold or p value. The assumptions are '
         "those of the whole calculation; a returned row keeps only those its own component's premises "
         'allow.\n'
         'remaining limits. A fixed list of eight, the same in every sheet whatever the inputs, written as '
         'these names: standalone_components_not_selected_integration, '
         'same_estimate_ratio_log_difference_are_dependent, agreement_does_not_detect_shared_bias, '
         'source_positive_matched_covariance_case_still_open, general_A105_adequacy_unfinished, '
         'no_target_transfer_or_W05, corrected_quantity_not_automatically_substituted_into_common_pair and '
         "unknown_systematics_not_set_to_zero. The sheet's annotation credit is always null.\n"
         'What a receiver gets from this: the standing of a number is data beside it. It can see that a '
         'combined estimate rests on an estimated covariance used as if known, that two inputs are one '
         'physical estimate, and that the difference, ratio and log ratio are one fact in three forms. The '
         'list of limits is fixed and not computed, so no choice of inputs empties it.\n'
         'Fixed numbers: the list of eight is content, and no decision of an Episode turns on it. The '
         "calculator's own arithmetic has two precision settings, both inside automatic code: a square root "
         'that is not exact is worked to 80 digits, and a log ratio whose ratio lies within one half of 1 is '
         'computed with log1p (otherwise as the log of the numerator minus the log of the denominator). No '
         'decision of an Episode turns on either.',
 'seen_in': (('literature/experimental_activity_evidence_literature_measurement_comparison_storage.py',
              "_assumptions keeps for a returned row only the assumptions its component's premises allow; "
              'the row also keeps the dependence of its own roles'),
             ('literature/evolutionary_history_evidence_literature_measurement_comparison_calculations.py',
              'the other copy of the calculator, the same statements')),
 'leads_to': [('literature/lessons/experimental_activity_evidence_literature_measurement_comparison_calculations/populate_measurement_comparison/the_path_of_a_comparison_from_a_models_selection_to_a_cell_a_judge_reads.py',
               "the whole path this sheet is one step of, from the model's selection of the two estimates to "
               'the saved cells a judge reads'),
              ('literature/lessons/evolutionary_history_evidence_literature_measurement_comparison_calculations/populate_measurement_comparison/a_difference_is_standardized_and_combined_only_from_a_supplied_joint_covariance.py',
               'the variance, standardized difference and combined cells themselves, worked out only from a '
               'supplied joint covariance, whose standing the covariance status and the plug-in assumption '
               'here describe'),
              ('literature/lessons/literature_perturbation_calculations/populate_source_restoration/the_calculator_of_a_family_fills_cells_and_judges_nothing.py',
               "what every family's calculator shares: a cell with its formula, origin and reason for being "
               'empty, and no threshold, grade or credit')]}
