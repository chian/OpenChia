LESSON = {'topic': 'A presence score for a corrected rate, its half squared signal to noise, given only when the '
          'variance is known and a nonnegative normal observation model is declared, with a bounded index '
          'beside it marked proposed',
 'use_when': 'putting how clearly a measured activity stands above zero on a log likelihood ratio scale, '
             'while refusing to give it when the noise is estimated or the observation model is not stated',
 'files': ('task.py', 'credit.py'),
 'says': 'Two cells need a model, not just arithmetic. source_profile_log_ratio = max(0, a)^2 / (2 * '
         'effect_variance) = z^2 / 2 with z = max(0, a) / sqrt(variance): under a normal observation of a '
         'nonnegative activity it is the log likelihood ratio of the best-fitting activity against none, so '
         'it is zero when the corrected activity is zero or negative and grows with the square of the '
         'activity over its variance. A large activity measured noisily scores little. source_presence_index '
         '= tanh(score / 2) re-expresses the same number on a bounded scale and is the only cell whose '
         "origin is 'proposed': it is a proposed bounded transformation, not a probability that the function "
         'exists and not credit for any target. The z is formed first, then squared, so a large activity '
         'does not overflow in a^2.\n'
         'The preconditions, each with its own reason when unmet: the variance must exist (the reasons of '
         "the uncertainty cells carry over); the variance status must be exactly 'known' (an 'estimated' "
         'covariance is kept as estimated and is never promoted to a known sampling model, reason '
         "known_variance_required); and the observation model must be 'known_normal_nonnegative_presence' "
         '(otherwise observation_model_unspecified). Both cells list first_order_covariance_propagation, '
         'known_variance and known_normal_nonnegative_presence as the conditions they rest on, so a reader '
         'sees the assumption with the number. A score that underflows to zero while the activity is '
         'positive is numerical_model_range, not zero.\n'
         'Why: the model is a conditional assumption, not a conclusion of the arithmetic; the calculator '
         'takes it as an input rather than choosing it, so what a number rests on is stated beside it, and '
         'where it is not stated the descriptive cells stay and these two stay empty with the reason. The '
         "same reasoning, with a likelihood of a difference between two arms, is the binding model's.\n"
         'Fixed numbers: the 2 in the half square and in tanh(score / 2) are the identity tanh(L / 2) = (LR '
         '- 1) / (LR + 1) for L = log LR; no decision of an Episode is taken by them.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_assay_storage.py',
              'the callers that blank both cells when the assayed molecule or the endpoint is unresolved: '
              'the model is not applicable until the scope is known'),
             ('literature/evolutionary_history_evidence_literature_compiled_assay_calculations.py',
              'blanks both cells with source_scientific_scope_unresolved when the molecule is unknown or the '
              'scope unresolved')),
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_binding_models/populate_binding_model/a_likelihood_ratio_only_under_a_declared_model_and_a_supplied_covariance.py',
               'the same construction of a signed log likelihood ratio and its tanh index for the difference '
               'between two arms'),
              ('literature/lessons/evolutionary_history_evidence_literature_activity_calculations/populate_corrected_activity/a_rate_is_corrected_by_one_formula_and_each_correction_applies_only_when_the_stated_meanings_make_it_apply.py',
               'the whole corrected-rate calculation this score is one cell of, and the stores that decide '
               'when its cells are filled or emptied'))}
