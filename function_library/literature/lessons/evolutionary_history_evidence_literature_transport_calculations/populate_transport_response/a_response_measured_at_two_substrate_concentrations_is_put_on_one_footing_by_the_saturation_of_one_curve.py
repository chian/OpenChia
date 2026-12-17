LESSON = {'topic': 'How much of a measured difference between two conditions is only the substrate being nearer '
          'saturation in one than in the other: the ratio of two saturations on one Michaelis-Menten curve, '
          'as an operand for a correction and never as a grade',
 'use_when': 'working out, from a test and a reference substrate concentration and an apparent Km read from '
             'one paper, the factor between the responses of a transporter or enzyme at the two '
             'concentrations under one saturating curve, so that an effect measured at the test '
             'concentration can be divided by it once; any calculation that puts two readings on the footing '
             'of one saturating curve',
 'files': ('task.py',),
 'says': 'Point: populate_transport_response takes three concentrations in uM, a test substrate, a reference '
         'substrate and an apparent Km, and gives the saturation of each substrate, s/(Km+s), and '
         'condition_response, the test saturation divided by the reference saturation, '
         'st*(Km+sr)/(sr*(Km+st)), both under the same Michaelis-Menten curve. Its own docstring says what '
         'it is for: an operand for an appropriate downstream effect correction, never a reliability weight, '
         'a likelihood, an annotation score or credit; the description of the cell in the returned form adds '
         'that it can divide an appropriate source effect once as a conditional response correction. It '
         'grades nothing and sets no threshold.\n'
         'The sheet has nine cells, each with its value, unit, status, formula, origin, unavailable reason '
         'and the conditions it rests on: the three operands echoed with the origin the caller gave, '
         'test_saturation, reference_saturation, condition_response, log_condition_response, '
         'condition_response_variance and condition_response_standard_uncertainty (the last two are taught '
         'in the lesson on the variance). The saturations and the response are conditional on '
         'same_kinetic_curve and michaelis_menten_response.\n'
         'When a cell is empty, and why, in the order the code asks. A concentration missing: '
         'concentration_inputs_not_supplied (an echoed operand says concentration_not_supplied); a '
         'concentration that is zero or below: positive_concentration_required; a curve identity missing for '
         'one of the operands in the cell: kinetic_curve_identity_not_supplied; the operands of the cell not '
         'all on the same curve: different_kinetic_curves; the observation model anything but '
         'michaelis_menten: observation_model_unspecified; a value that cannot be shown as a finite float: '
         'numerical_model_range. Each saturation needs only its own substrate and the Km, so a missing '
         'reference concentration leaves the test saturation filled; the response needs all three on one '
         'curve. Nothing else makes a saturation, the response or its logarithm empty (the two uncertainty '
         'cells have further reasons, in the lesson on the variance), and nothing fills one by default: an '
         'unknown model or an unknown curve is an empty cell with its reason, not an assumed '
         'Michaelis-Menten curve.\n'
         "What the sheet does not decide: that two readings lie on one curve is the caller's statement, as "
         'an identity per operand (the reader makes it from quoted passages); the function only compares the '
         'identities. Malformed input (fields not closed, a value that is not a finite number, a status '
         'outside its list) is refused with a coded error, not emptied.\n'
         "Where the response is not given as a saturating curve the observation model is 'unknown' and every "
         'cell that rests on it stays empty; the code has no other curve. Where both concentrations are far '
         'above the Km both saturations are near one and so is the ratio.\n'
         'Fixed numbers: every one only keeps the arithmetic exact. The arithmetic is on fractions of the '
         'given numbers, so extreme ranges and cancellation do not lose value; the logarithm of the response '
         'uses log1p of the difference from one when the response is within one half of one (a floating '
         'response would round a small contrast away) and an 80-digit decimal logarithm otherwise. No '
         'decision of an Episode turns on any of them.',
 'shows': 'from function_library.literature.evolutionary_history_evidence_literature_transport_calculations '
          'import populate_transport_response\n'
          "inputs = {'values': {'substrate_test': 10.0, 'substrate_reference': 100.0, 'km': 50.0},\n"
          "          'curve_keys': {'substrate_test': 'c', 'substrate_reference': 'c', 'km': 'c'},\n"
          "          'measurement_keys': {'substrate_test': 'm1', 'substrate_reference': 'm2', 'km': 'm3'},\n"
          "          'covariance': None, 'variance_status': 'unknown', 'observation_model': "
          "'michaelis_menten', 'origin': 'reported'}\n"
          "cells = populate_transport_response(inputs)['cells']\n"
          "print(cells['test_saturation']['value'], cells['condition_response']['value'], "
          "cells['condition_response_variance']['unavailable_reason'])\n"
          "inputs['curve_keys']['km'] = 'another curve'\n"
          "cells = populate_transport_response(inputs)['cells']\n"
          "print(cells['condition_response']['status'], cells['condition_response']['unavailable_reason'])",
 'runs': 'python',
 'seen_in': (('literature/evolutionary_history_evidence_literature_transport_inputs.py',
              'makes the three curve identities and the measurement keys this calculator compares'),
             ('literature/evolutionary_history_evidence_literature_transport_storage.py',
              'the store that calls it once, hands up its cells and says what the response is not'),
             ('literature/experimental_activity_evidence_literature_transport_calculations.py',
              'the same code, built for the other kind of evidence')),
 'leads_to': (('literature/lessons/literature_perturbation_calculations/populate_source_restoration/the_calculator_of_a_family_fills_cells_and_judges_nothing.py',
               'What every calculator of a family does alike: cells that say why they are empty, and no '
               'judging.'),
              ('literature/lessons/evolutionary_history_evidence_literature_transport_calculations/populate_transport_response/a_variance_of_the_response_only_from_a_supplied_covariance_of_the_three_named_measurements.py',
               'The two cells of this sheet that say how uncertain the response is, and when they stay '
               'empty.'),
              ('literature/lessons/evolutionary_history_evidence_literature_transport_storage/transport_response_cells_schema/a_row_of_the_response_carries_the_statuses_and_origins_that_qualify_its_value_and_a_formula_code_not_the_formula.py',
               'What a parent receives of this sheet: one row per cell asked for, with the statuses and '
               'origins that qualify its value.'),
              ('literature/lessons/evolutionary_history_evidence_literature_compiled_assay_storage/LiteratureCompiledAssayRepository/an_operand_from_another_familys_sheet_is_named_by_sheet_and_component_kept_as_received_and_known_by_where_it_was_read.py',
               'How the store takes the apparent Km as a whole saved sheet of one reported number and reads '
               'it again before trusting a saved response.'))}
