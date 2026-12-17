LESSON = {'topic': "How strongly two reported means differ, from each arm's printed SD and count alone: a signed "
          'profile log likelihood ratio with a separate unknown variance for each arm, and a bounded index '
          'beside it',
 'use_when': 'two independent groups each report a mean, a sample SD and a count, no covariance between them '
             'is given, and a single signed number is wanted for how clearly the means differ and which is '
             "larger, worked out exactly and refused when the groups' independence or the normal model was "
             'not declared',
 'files': ('task.py',),
 'says': 'The last two cells of populate_rate_contrast, signed_profile_log_ratio and source_signed_index, '
         'are one computation, _profile. Each arm is taken as normal with its own unknown mean and its own '
         'unknown variance. The cell is the log of how much better the data are explained when each arm '
         "keeps its own mean than when both share the best single mean, with each arm's variance fitted "
         'freely in both cases, signed by which arm is larger: positive when the reference rate is the '
         "larger, negative when the test rate is, zero when the means are equal. Each arm's variance is the "
         'sample SD squared times (n - 1) / n, and the loss at a common mean mu is the sum over the two arms '
         'of n / 2 times log(1 + (mean - mu)^2 / variance). The best common mean lies between the two '
         'observed means, so the function evaluates both ends and every real stationary point of the cubic '
         'that condition makes, and keeps the smallest loss; the saved diagnostics list every candidate mean '
         'and its loss. source_signed_index is tanh(that number / 2), which equals (LR - 1) / (LR + 1) for '
         'the likelihood ratio LR = exp(number): the same evidence on a scale bounded by -1 and 1, marked '
         "'proposed' and, in the sheet's model block, not an annotation probability.\n"
         'When it is made. Both cells are empty, each with its reason, unless: the pair is usable (the cells '
         'above this one are not empty for a pair reason); observation_model is independent_normal_groups; '
         "dependence is 'independent'; each arm's reported spread is a sample SD (an arm that reports an SEM "
         'still gets its SE cell but gets no profile: profile_requires_sample_sd); each count is given and '
         'at least two; and each SD is positive (positive_sd_required). No empirical variance or zero spread '
         'is repaired with a small constant: a spread that cannot be used empties the cell. Both cells list '
         'independent_normal_groups and independent_groups in conditional_on.\n'
         'Choosing it. This reads only what each arm printed, and it needs the two groups to be independent '
         'and normal, which the request must say. It is not the likelihood of the binding model, which takes '
         'the log of the two estimates and a supplied covariance between them and measures the lean of one '
         'direction under a known variance; that one is for estimates whose covariance is supplied, this one '
         'for arms that each give their own SD and count and are declared independent.\n'
         'Why it stays in range. The means are centred and scaled by the larger of their gap and the two SDs '
         'before the cubic is formed, and its coefficients are scaled by the larger count, so that huge '
         'counts or rates of very different size do not overflow; a result or candidate that is not finite '
         'empties the cell with numerical_model_range.\n'
         'Fixed numbers: the 2 in tanh(x / 2) is part of the identity above; a root counts as real when its '
         'imaginary part is under 1e-9 of its size, which only keeps the exact search for the minimum from '
         'dropping a real stationary point to rounding. No decision of an Episode turns on either.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_rate_storage.py',
              'COMPONENTS and rate_cells_schema list both cells, and conditional_on may hold only '
              'independent_normal_groups and independent_groups, the two assumptions this needs'),),
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_binding_models/populate_binding_model/a_likelihood_ratio_only_under_a_declared_model_and_a_supplied_covariance.py',
               'the likelihood of the other design: the log of two estimates with a supplied covariance, '
               'which measures the lean of one direction under a known variance'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_calculations/populate_rate_contrast/a_rate_contrast_of_two_arms_keeps_every_assumption_it_was_not_given_as_an_explained_empty_cell.py',
               'the sheet these two cells belong to, and what empties them'))}
