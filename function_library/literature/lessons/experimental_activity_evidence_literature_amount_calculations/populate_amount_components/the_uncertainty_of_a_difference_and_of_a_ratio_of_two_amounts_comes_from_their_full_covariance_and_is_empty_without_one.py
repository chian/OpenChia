LESSON = {'topic': 'The uncertainty of a difference, a ratio and a reciprocal ratio of two measured amounts comes '
          'from their full covariance, to first order, and is left empty when no covariance was supplied',
 'use_when': 'giving the uncertainty of a difference or a ratio of two measured numbers from their full '
             'covariance, so that a missing covariance is neither taken as independent errors nor as zero, '
             'and so that the one who receives the figure knows how it was made',
 'files': ('task.py',),
 'says': 'Point: populate_amount_components gives, besides the amounts and their difference, ratio and '
         'reciprocal ratio, a variance and a standard uncertainty for each of those three, and it makes them '
         'by one rule: variance = g Σ gᵀ, where Σ is the full two-by-two covariance of the numerator and the '
         'denominator, in that order and in the canonical units, and g is the gradient of the quantity with '
         'respect to them. The three gradients are the exact derivatives: for the difference (1, -1); for '
         'the ratio n/d, (1/d, -ratio/d); for the reciprocal ratio d/n, (-reciprocal/n, 1/n). The sum is '
         'taken with math.fsum, and the standard uncertainty is its square root. With numerator 2 and '
         'denominator 8 mg/ml and entries 0.04, 0.01, 0.09, the difference has variance 0.04 - 2(0.01) + '
         '0.09 = 0.11 (mg/ml)^2, and the ratio 0.25 has variance about 0.000635.\n'
         'The covariance is whole and supplied, never assumed: an unknown covariance is never turned into an '
         'independent-observation model and never into zero. With none supplied, the six variance and '
         'standard uncertainty cells are empty with amount_covariance_unreported, while the amounts, the '
         'difference and the ratios are still filled. The covariance is accepted only as the reader brought '
         'it, already converted to the canonical units and owned by these two measurements (see the leads_to '
         'lessons).\n'
         'What the figure claims, and says it claims. The difference is linear in the two amounts, so its '
         'propagation is exact for the covariance given; the ratio and the reciprocal are not, so theirs is '
         'first order, a linearisation at the reported values. Each uncertainty cell carries in '
         'conditional_on which of linear_covariance_propagation or first_order_covariance_propagation made '
         "it, and the sheet carries the variance_status of the covariance ('known' or 'estimated'). Nothing "
         'here asserts normality or confidence bounds, and an estimated variance is not treated as known. '
         "The units follow: the difference's variance is in squared canonical units ((mg/ml)^2 or (uM)^2, "
         "written mg2/ml2 and uM2 when the store hands the cell up), the ratios' variance is dimensionless.\n"
         'What empties a cell, in the order the code tests: the pair itself cannot be compared (the cell '
         "takes the pair's reason); the value is not finite; no covariance was supplied; the propagated "
         'variance is not finite (numerical_model_range); the propagated variance is below zero '
         '(invalid_propagated_variance, never clipped to zero). The ratio is empty for a zero denominator '
         'and the reciprocal for a zero numerator, and a ratio that becomes zero from a nonzero numerator, '
         'or leaves the floating-point range, is empty with numerical_model_range. An empty uncertainty cell '
         'never empties the value beside it.\n'
         'What it never does: no threshold, no weight, no use of the uncertainty to decide whether the '
         'comparison is good. The variance cells are not routed to a grader as measured effects; only the '
         'amounts, the difference and the ratios are (see the pathway lesson of the amount family).\n'
         'A designer who wants the same for another derived quantity of two correlated measurements (a sum, '
         'a product, a log ratio) keeps the form: the exact gradient, the whole covariance, fsum, a refusal '
         'to clip, an empty cell with a reason where the covariance is missing, and a condition on the cell '
         'that says how it was made.\n'
         'Fixed numbers: none takes a decision of an Episode. The covariance is two by two because a '
         'comparison here is always of two ordered quantities; the gradients are derivatives, not settings. '
         'The check that lets a covariance reach the calculator (validate_amount_calculation_inputs) divides '
         'the matrix by its largest entry and accepts an eigenvalue down to -128 machine epsilons, so that '
         'rounding in a matrix that is positive semidefinite does not refuse it; it is a numerical tolerance '
         'inside checking code, and no choice of an Episode turns on it.',
 'shows': 'from function_library.literature.experimental_activity_evidence_literature_amount_calculations '
          'import populate_amount_components\n'
          'def amount(value, role, key):\n'
          "    return {'value': value, 'unit': 'mg/ml', 'status': 'observed', 'bound': 'none', "
          "'approximate': False, 'qualification': 'reported_point', 'amount_role': role, 'amount_kind': "
          "'measured', 'basis_status': 'supported', 'measurement_key': key, 'physical_observation_key': key "
          "+ 'p', 'origin': 'reported', 'unavailable_reason': None}\n"
          "inputs = {'quantities': {'numerator': amount(2.0, 'target_mass_estimate', 'm1'), 'denominator': "
          "amount(8.0, 'total_protein_mass_estimate', 'm2')}, 'comparison_kind': "
          "'stock_target_mass_estimate_over_total_mass_estimate', 'pair_relationship': 'supported', "
          "'stock_relationship': 'same', 'covariance': [[0.04, 0.01], [0.01, 0.09]], 'covariance_origin': "
          "'reported', 'variance_status': 'estimated'}\n"
          "cells = populate_amount_components(inputs)['cells']\n"
          "print(cells['amount_difference_variance']['value'], cells['amount_difference_variance']['unit'])\n"
          "print(cells['amount_ratio']['value'], cells['amount_ratio_variance']['value'], "
          "cells['amount_ratio_variance']['conditional_on'][-1])\n"
          "inputs.update(covariance=None, covariance_origin=None, variance_status='unknown')\n"
          "cells = populate_amount_components(inputs)['cells']\n"
          "print(cells['amount_ratio']['value'], cells['amount_ratio_variance']['status'], "
          "cells['amount_ratio_variance']['unavailable_reason'])",
 'runs': 'python',
 'seen_in': (('literature/experimental_activity_evidence_literature_amount_inputs.py',
              'validate_amount_calculation_inputs: the covariance is refused unless it is finite, symmetric, '
              'two by two and positive semidefinite, and a missing one must carry no origin and the status '
              "'unknown'; this is what lets the calculator never assume independence"),
             ('literature/experimental_activity_evidence_literature_amount_storage.py',
              'RETURN_UNITS: the squared units of the variance cells are written mg2/ml2 and uM2 when the '
              'cell is handed up'),
             ('literature/experimental_activity_evidence_literature_assay_grading_inputs.py',
              'EFFECT_ROUTES: the amounts, the difference and the ratios are routed to the grader, the '
              'variances, uncertainties and the mass factor are not')),
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_amount_inputs/read_amount_inputs/an_amount_goes_from_a_models_selection_to_a_saved_cell_a_grader_can_take_and_each_step_hands_on_only_what_the_next_needs.py',
               'the whole path of an amount, of which this calculator is the third step'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_native_inputs/native_pair_reason/two_values_of_one_quantity_are_compared_only_when_the_source_states_what_makes_them_comparable.py',
               "the same calculator's other half: when a pair may be compared at all, and why the ratio is "
               'not purity; the code of the two kinds of evidence is the same'),
              ('literature/lessons/evolutionary_history_evidence_literature_amount_inputs/validate_amount_calculation_inputs/a_covariance_that_cannot_be_one_is_refused_and_a_missing_one_is_never_filled.py',
               "the check that stands at this calculator's door and decides which covariance reaches it"),
              ('literature/lessons/experimental_activity_evidence_literature_binding_models/binding_model_operand_keys/a_covariance_belongs_to_named_physical_measurements.py',
               'why a covariance is accepted only for the measurements it names'),
              ('literature/lessons/evolutionary_history_evidence_literature_transport_calculations/populate_transport_response/a_variance_of_the_response_only_from_a_supplied_covariance_of_the_three_named_measurements.py',
               'The same propagation done exactly on fractions for three operands that share one measured '
               'Km.'))}
