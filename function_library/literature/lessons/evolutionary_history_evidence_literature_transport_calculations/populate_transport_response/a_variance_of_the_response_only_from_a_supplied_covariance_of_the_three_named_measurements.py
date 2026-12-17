LESSON = {'topic': 'The uncertainty of a response that is a function of three measured concentrations: a first-order '
          'variance from a supplied full covariance of the three, exact arithmetic, and no covariance ever '
          'assumed from a missing one',
 'use_when': 'propagating the uncertainty of several measured numbers through a formula in which one of them '
             '(here the Km) enters twice, when what is known of how the numbers vary together must be '
             'supplied and must belong to exactly those measurements, and where a missing covariance must '
             'leave the uncertainty empty rather than become independence',
 'files': ('task.py',),
 'says': 'Point: condition_response_variance is J C J-transpose, where C is the full 3x3 covariance of the '
         'three operands (substrate_test, substrate_reference, km, in that order, in uM squared) that the '
         'caller supplied and J is the gradient of the response in the same order, h times [km/(st*(km+st)), '
         '-km/(sr*(km+sr)), 1/(km+sr)-1/(km+st)]; condition_response_standard_uncertainty is its square '
         'root. The Km is one operand shared by both saturations, so its term appears once, and its '
         'correlation with the two concentrations is whatever C says. The cells are conditional on '
         'first_order_covariance_propagation as well as on the curve and the model: the docstring says known '
         'or estimated covariance permits first-order propagation and does not establish a sampling '
         'distribution.\n'
         'When the two cells are empty. For every reason that empties the response (the lesson on the '
         'response lists them); then, in order: no covariance supplied (primitive_covariance_not_supplied); '
         'any of the three operands without a physical measurement key '
         '(primitive_measurement_identity_not_supplied); variance status unknown '
         '(primitive_variance_status_unknown). The code never makes a covariance of a printed spread, never '
         'takes a missing one for zero, and never reads an unknown status as independence: unknown '
         'covariance, ownership or status leaves the cells empty. Known and estimated give the same number; '
         'the status travels with the cell when it is handed up.\n'
         'What a covariance must be to be used, checked before anything is calculated and refused with a '
         'coded error (not emptied): three rows of three finite numbers, symmetric, and positive '
         'semidefinite. Semidefiniteness is tested exactly, on fractions, as every principal minor of the '
         'symmetric 3x3 matrix being non-negative, which holds for singular matrices as well; the comment '
         'says why: an exact test has no tolerance that depends on scale, and no repair or added jitter. A '
         'matrix that fails is refused, never nudged into validity.\n'
         'Shared measurements. Two operands with the same measurement key are one physical measurement: '
         'their values must be equal and their rows and columns of the covariance identical, else the call '
         'is refused (shared_measurement_value_mismatch, shared_measurement_covariance_mismatch). Two '
         'operands with equal values and different keys stay two random variables. So a numeral read once '
         'and used for two operands is one variable in the covariance, and the covariance must say so.\n'
         'Why exact: the docstring says rational arithmetic keeps the response, its derivatives and J C '
         'J-transpose stable through extreme intermediate ranges and through cancellation of terms of '
         'different sign. The square root is taken at 80 decimal digits. Each cell separately says '
         'numerical_model_range if its final value is outside float range. These precisions only keep the '
         'arithmetic exact; no decision of an Episode turns on them.\n'
         'A diagonal covariance is accepted like any other; the code never makes one itself. Where only a '
         'printed spread of the response exists and no covariance of the operands, the cells stay empty.',
 'shows': 'from function_library.literature.evolutionary_history_evidence_literature_transport_calculations '
          'import populate_transport_response\n'
          "inputs = {'values': {'substrate_test': 10.0, 'substrate_reference': 100.0, 'km': 50.0},\n"
          "          'curve_keys': {'substrate_test': 'c', 'substrate_reference': 'c', 'km': 'c'},\n"
          "          'measurement_keys': {'substrate_test': 'm1', 'substrate_reference': 'm2', 'km': 'm3'},\n"
          "          'covariance': [[1.0, 0, 0], [0, 4.0, 0], [0, 0, 9.0]], 'variance_status': 'known',\n"
          "          'observation_model': 'michaelis_menten', 'origin': 'reported'}\n"
          "cells = populate_transport_response(inputs)['cells']\n"
          "print(cells['condition_response_variance']['value'], "
          "cells['condition_response_standard_uncertainty']['value'])\n"
          "inputs['variance_status'] = 'unknown'\n"
          "cells = populate_transport_response(inputs)['cells']\n"
          "print(cells['condition_response_variance']['unavailable_reason'])\n"
          "inputs['covariance'] = [[1.0, 0, 0], [0, -4.0, 0], [0, 0, 9.0]]\n"
          'try:\n'
          '    populate_transport_response(inputs)\n'
          'except Exception as error:\n'
          '    print(type(error).__name__)',
 'runs': 'python',
 'seen_in': (('literature/evolutionary_history_evidence_literature_transport_inputs.py',
              '_covariance: the document the covariance is read from, whose measurement keys must be those '
              'of the three operands'),
             ('literature/experimental_activity_evidence_literature_transport_calculations.py',
              'the same code, built for the other kind of evidence')),
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_binding_models/binding_model_operand_keys/a_covariance_belongs_to_named_physical_measurements.py',
               'Why a covariance belongs to named physical measurements and no printed spread stands in for '
               'it.'),
              ('literature/lessons/evolutionary_history_evidence_literature_transport_calculations/populate_transport_response/a_response_measured_at_two_substrate_concentrations_is_put_on_one_footing_by_the_saturation_of_one_curve.py',
               'The response whose variance this is, and every reason that empties it first.'),
              ('literature/lessons/experimental_activity_evidence_literature_amount_calculations/populate_amount_components/the_uncertainty_of_a_difference_and_of_a_ratio_of_two_amounts_comes_from_their_full_covariance_and_is_empty_without_one.py',
               'The same first-order propagation for two amounts, done in floats with an eigenvalue '
               'allowance where this one is exact.'),
              ('literature/lessons/experimental_activity_evidence_literature_compiled_assay_inputs/read_compiled_assay_inputs/a_covariance_document_is_checked_on_floats_with_an_allowance_or_on_fractions_with_none.py',
               'When to check a covariance document on exact fractions with no allowance, as here, and when '
               'on floats with one.'))}
