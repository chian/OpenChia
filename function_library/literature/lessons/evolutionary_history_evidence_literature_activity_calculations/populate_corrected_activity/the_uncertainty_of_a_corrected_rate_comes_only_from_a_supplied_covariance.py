LESSON = {'topic': 'The uncertainty of a corrected rate comes only from a supplied covariance of the measured '
          'operands, propagated to first order and added to a separate residual, and an unknown or '
          'impossible covariance is refused, never repaired',
 'use_when': 'giving a derived quantity (a ratio or product of several measurements that may be correlated) '
             'a variance, a standard uncertainty and a precision from what a paper reports, without assuming '
             'the measurements are independent and without smoothing an impossible covariance into a '
             'possible one',
 'files': ('task.py',),
 'says': 'Beside the corrected activity a, populate_corrected_activity fills three cells of uncertainty: '
         'effect_variance = J C J-transpose + distinct_residual_variance, effect_standard_uncertainty = its '
         'square root, and effect_precision = 1 / effect_variance. J is the gradient of the correction with '
         'respect to the six operands (q, g, k, E, u, v), C is the supplied 6 x 6 covariance of those '
         'operands, and the distinct residual variance is a variance of the corrected activity itself that '
         'the six operands do not carry (per minute squared). The gradient is exact for the formula; the '
         'propagation is first order, so every one of these cells is marked conditional on '
         'first_order_covariance_propagation. A known covariance of the operands does not prove the '
         'corrected activity is exactly normal, and the cells do not claim it.\n'
         'Each missing piece leaves the cells empty with its own reason, in this order: the corrected '
         'activity itself unavailable, then primitive_covariance_not_supplied, then '
         'distinct_residual_variance_not_supplied. A missing covariance is never replaced by independence (a '
         'diagonal): the cross terms between operands carry signs and can raise or lower the variance, so an '
         'invented zero would give a number that looks exact and is not. The sum is taken with exact '
         'floating summation so those signed cross terms are not lost to rounding. A variance of zero gives '
         'no precision (positive_effect_variance_required); a negative propagated variance is reported as '
         'invalid_propagated_variance and never clipped to zero.\n'
         'What it refuses, loudly, with an error naming the field: a covariance that is not 6 x 6, not '
         'exactly symmetric, with a negative diagonal, or not positive semidefinite. An indefinite '
         'covariance is refused even when the one direction needed would have a positive quadratic form, and '
         'no jitter or repair is ever applied. The check scales the matrix by its largest entry before the '
         'eigenvalue decomposition so it cannot overflow, and accepts an eigenvalue down to -(64 * machine '
         'epsilon * 6) of that scale: an exactly rank-deficient covariance has rounding residue in its '
         'eigenvalues, and the tolerance admits only that residue and never changes the matrix. That '
         'tolerance passes because it removes no judgment from an Episode; it only keeps a valid covariance '
         "from being refused for the arithmetic of the check. The variance status ('known', 'estimated' or "
         "'unknown') does not gate these cells here; it gates the likelihood cells (see the lesson on the "
         'presence score), and the compiled-assay wrapper drops a covariance whose status is unknown before '
         'calling.\n'
         'Fixed numbers: the 64 * epsilon * 6 tolerance described above; nothing else.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_compiled_assay_calculations.py',
              'where the covariance is read from its source, checked to agree where two operands are one '
              'shared measurement, and dropped when its status is unknown or a correction stage was '
              'bypassed, with its reasons'),
             ('literature/evolutionary_history_evidence_literature_assay_inputs.py',
              'where the covariance (from a named covariance source) and the distinct residual variance are '
              'read from the paper')),
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_binding_models/binding_model_operand_keys/a_covariance_belongs_to_named_physical_measurements.py',
               'why a covariance is accepted only for the very measurements it names, and why distinct names '
               'never prove the measurements independent'),
              ('literature/lessons/evolutionary_history_evidence_literature_activity_calculations/populate_corrected_activity/a_presence_score_is_given_only_under_a_declared_model_and_stays_a_proposed_index.py',
               'the two cells that turn this variance into a score of how clearly the activity stands above '
               'zero, and why they also need the variance declared known and an observation model'),
              ('literature/lessons/evolutionary_history_evidence_literature_activity_calculations/populate_corrected_activity/a_rate_is_corrected_by_one_formula_and_each_correction_applies_only_when_the_stated_meanings_make_it_apply.py',
               'the whole corrected-rate calculation this uncertainty belongs to, and why the compiled sheet '
               'drops a covariance once a correction is run at its neutral value'))}
