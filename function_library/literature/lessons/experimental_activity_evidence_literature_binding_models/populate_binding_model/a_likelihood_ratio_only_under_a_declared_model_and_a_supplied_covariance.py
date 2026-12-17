LESSON = {'topic': "How strongly two reported estimates support 'the test exceeds the reference': a signed log "
          'likelihood ratio computed only under a declared observation model and a supplied covariance, with '
          'a bounded index beside it, both one contribution',
 'use_when': 'scoring how strongly a pair of reported measurements supports a direction (one value larger '
             'than another) on a scale where evidence from different kinds of measurement can be added, '
             'while refusing to invent the noise model or the covariance the scale needs',
 'files': ('task.py', 'credit.py'),
 'seen_in': (('literature/experimental_activity_evidence_literature_binding_calculations.py',
              'the descriptive sheet this one is built on: its log contrast, its selected rows and their '
              'physical identity'),
             ('literature/experimental_activity_evidence_literature_binding_model_inputs.py',
              "read_binding_model: the supplied model is read from the source's bytes and checked against "
              'the two measurement keys before it reaches this function'),
             ('literature/experimental_activity_evidence_literature_kinetic_calculations.py',
              'the same signed profile ratio and tanh(score/2) index for a pair of kinetic parameters'),
             ('literature/experimental_activity_evidence_literature_rate_calculations.py',
              'signed_profile_log_ratio and source_signed_index for a pair of rates, with its own profile'),
             ('literature/experimental_activity_evidence_literature_activity_calculations.py',
              'source_presence_index from source_profile_log_ratio by the same tanh(score/2), the score '
              'being one-sided (activity against none)')),
 'says': 'populate_binding_model(binding_sheet, model=None) is the model layer of the binding family: a '
         'second sheet built on a saved descriptive one. It first rebuilds the binding sheet from that '
         "sheet's own saved extraction and refuses it unless the rebuilt sheet is identical "
         '(binding_sheet_recalculation_mismatch), then takes the log contrast e = ln(test) - ln(reference) '
         'from it. Its cells are the contrast, the variance of the contrast, its standard deviation, the '
         'source profile log ratio and the signed index; each says its formula, its origin (derived; the '
         'index is proposed), what it is conditional on, and, when empty, why.\n'
         'The likelihood. Take e as normal around the true log contrast, with variance V = Crr + Ctt - 2 Crt '
         "known from a supplied 2x2 covariance of the two log estimates. The profile log likelihood of 'test "
         ">= reference' minus that of 'test <= reference' is L = e|e| / (2V): its sign is the direction the "
         'data lean, and its size grows with e squared over V, so the same difference counts for less where '
         'its variance is larger. The index tanh(L/2) equals (LR - 1) / (LR + 1) for the likelihood ratio LR '
         '= exp(L): a bounded re-expression of the same number. The ratio, the log ratio, the likelihood and '
         'the index of one comparison are one contribution, never four.\n'
         'A supplied model is checked first, before anything else and whatever the contrast holds: the '
         'covariance must be symmetric, finite and positive definite, and must belong to the two named '
         "measurements (binding_model_operand_keys), and the model's fields must be those of the declared "
         'version, parameter kind and natural-log basis; otherwise populate_binding_model raises '
         'ExperimentalContractError naming the code and field and makes no sheet.\n'
         'Its prerequisites, each with its own reason when unmet, checked in this order. The descriptive '
         'contrast must exist: an unreported or conflicting operand leaves the conditional cells empty with '
         'that reason. With no model the contrast alone is filled (binding_sampling_model_not_supplied); a '
         'model whose variance status is unknown leaves the variance and everything after it empty '
         '(covariance_status_unknown). The variance and its square root are filled from a supplied '
         'covariance whether its status is known or estimated. The log ratio and the index need the '
         'covariance known and not merely estimated (known_log_covariance_required).\n'
         "A printed limit. When one arm is a limit ('> 10 uM'), the contrast stays a limit (status "
         'reported_limit, relation kept) and the likelihood is that of a threshold-censored normal, with the '
         'unknown true value fitted by one global maximisation that is unique because its derivative is '
         'strictly decreasing, so no window is put on it. This is done only when the source states that the '
         'limit is a threshold on the noisy estimate (censoring model threshold_of_log_estimate); with the '
         'mechanism unreported the cells stay empty (binding_censoring_mechanism_unreported). Two limits are '
         'not supported (two_censored_observations_unsupported); the variance is still filled when a model '
         "is supplied. The fitted boundary values are kept in the sheet's diagnostics, with the likelihood "
         'case (two_points, one_threshold_censored, two_censored, none).\n'
         'Why it is built so: a reported fit spread or a count of experiments never stands in for this '
         'covariance. A fit spread on an averaged curve, an unlabelled error bar, a minimum replicate count '
         'or a claim of purified protein do not give the sampling covariance of the two log estimates, and a '
         'covariance on the concentration scale is not a log covariance. Where the model is not there, the '
         'descriptive cells stay useful and the conditional cells stay empty with their reasons, rather than '
         'a likelihood resting on an assumed noise.\n'
         "Fixed numbers: the 2200-digit decimal precision, the doubling of the bracket, the root finder's "
         'tolerances and its 2048-step guard only make the profile and the positive-definiteness test exact '
         'and finite; an index that would round to exactly 1, -1 or a false 0 is refused as '
         'numerical_model_range, which refuses a number and not a decision. The 2 in tanh(L/2) is part of '
         'the identity above. None takes a decision from an Episode.',
 'leads_to': [('literature/lessons/experimental_activity_evidence_literature_binding_models/binding_model_operand_keys/a_covariance_belongs_to_named_physical_measurements.py',
               'How the covariance is tied to the two measurements before this function uses it.'),
              ('literature/lessons/evolutionary_history_evidence_literature_aggregation_storage/direct_target_application/a_total_counts_for_a_proposed_annotation_only_as_a_bounded_signed_index_and_only_through_direct_current_links.py',
               'The same tanh of half the log ratio applied to the total across experiments, to give one '
               'signed index for a proposed annotation.'),
              ('literature/lessons/experimental_activity_evidence_literature_binding_calculations/populate_binding_contrast/a_saved_sheet_can_be_rebuilt_from_its_own_extraction_so_the_layer_above_recalculates_it.py',
               'The descriptive sheet this layer rebuilds before it adds anything, and why it can be made '
               'again exactly.'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_calculations/populate_rate_contrast/the_evidence_that_two_rates_differ_is_a_profile_over_two_unknown_variances.py',
               'The signed profile for two rate arms that each print an SD and a count and are declared '
               'independent, where no covariance is supplied.'),
              ('literature/lessons/evolutionary_history_evidence_literature_kinetic_model_storage/LiteratureKineticModelRepository/a_model_layer_adds_the_cells_that_need_a_supplied_noise_model_as_a_second_sheet_over_a_saved_one.py',
               'How the model cells are made by a separate call and saved as a second sheet over the saved '
               'descriptive sheet, what the request may name, and what a parent receives when no model is '
               'supplied.')]}
