LESSON = {'topic': 'Each estimate has a key hashed from its whole content, null where its physical observation is not '
          'named, and a covariance model is accepted only if it lists exactly these two keys in order',
 'use_when': 'tying a covariance or other joint model to the very two estimates being compared, so that a '
             'model made for one reading of a document cannot be applied to another reading, and a shared '
             'observation is seen as shared',
 'files': ('task.py',),
 'says': 'kinetic_operand_keys(inputs) validates the inputs and gives, for the numerator and the '
         "denominator, a key: 'kinetic_estimate_' and the hash of the whole operand (kind, unit, value, "
         'status, relation, approximate flag, origin, ids, subject, context, uncertainty and the source span '
         'it was read from), or null where the role has no operand or where the operand names no physical '
         'observation (its physical measurement id is null). The key is therefore the name of the estimate '
         'as it was read: change anything in the reading, even the approximate flag, and the key changes. '
         'The sheet keeps both the keys and the physical measurement ids.\n'
         'A model of the two log estimates must list the keys of the two estimates in the order numerator, '
         'denominator. A model made for another reading names other keys and is refused with an error '
         '(kinetic_model_measurement_owner_mismatch) instead of being applied. Unless its variance status is '
         'unknown, neither owner may be null: a covariance cannot belong to an estimate that names no '
         'physical observation (known_physical_measurement_owner_required). The saved-sheet check recomputes '
         'each key from the saved operand, so a key cannot be changed apart from the estimate it names.\n'
         'Why: a covariance belongs to those exact measurements, and a printed spread or a count of repeats '
         'never stands in for it. Distinct keys only say that two estimates were read from two places; they '
         'never establish that the measurements are independent, and estimates shared between comparisons '
         'stay dependent in every comparison that uses them. A physical measurement id comes from a passage '
         'the model selects to name the physical observation of a value; the same passage in two operands '
         'gives the same physical id, and the calculator then empties the cells of the pair, naming the '
         'reason: one observation read twice (reused_source_observation, or conflicting_source_observation '
         'if the two readings differ).\n'
         'Fixed numbers: none.',
 'shows': 'from function_library.literature.evolutionary_history_evidence_literature_kinetic_calculations '
          'import (\n'
          '    INPUT_VERSION, MODEL_VERSION, kinetic_operand_keys, populate_kinetic_contrast)\n'
          'from function_library.literature.evolutionary_history_evidence_literature_experimental_contracts '
          'import ExperimentalContractError\n'
          '\n'
          'def operand(value, tag, physical=True):\n'
          "    return {'parameter_kind': 'Km', 'unit': 'uM', 'value': value, 'status': 'point', 'relation': "
          "'eq',\n"
          "            'approximate': False, 'origin': 'reported', 'measurement_id': 'm' + tag,\n"
          "            'physical_measurement_id': 'p' + tag if physical else None,\n"
          "            'subject': {k: None for k in ('organism', 'genotype', 'molecule', 'construct')},\n"
          "            'context': {k: None for k in ('substrate', 'preparation', 'experiment', "
          "'experimental_system', 'conditions', 'endpoint', 'normalization')},\n"
          "            'uncertainty': {'statistic': 'unreported', 'magnitude': None, 'interval': None, "
          "'confidence_level': None,\n"
          "                            'count': None, 'repetition_basis': 'unspecified', 'estimate_basis': "
          "'unknown'},\n"
          "            'source': {'source_ref': 's', 'artifact_ref': 'a', 'representation': 'original', "
          "'start': 10 * int(tag), 'end': 10 * int(tag) + 4},\n"
          "            'unavailable_reason': None}\n"
          '\n'
          "inputs = {'version': INPUT_VERSION, 'numerator': operand(30.0, '1'), 'denominator': operand(10.0, "
          "'2', physical=False),\n"
          "          'subject_relationship': 'same_molecule_and_construct', "
          "'parameter_definition_relationship': 'same',\n"
          "          'substrate_arrangement': 'separate_assays', 'comparison_scope': 'reported_protocols',\n"
          "          'nonintended_conditions_relationship': 'unknown'}\n"
          'keys = kinetic_operand_keys(inputs)\n'
          "print(keys['numerator'][:24], keys['denominator'])\n"
          "reading = dict(inputs, numerator=dict(inputs['numerator'], approximate=True))\n"
          "print(kinetic_operand_keys(reading)['numerator'] != keys['numerator'])\n"
          "model = {'version': MODEL_VERSION, 'measurement_order': ['numerator', 'denominator'],\n"
          "         'measurement_keys': [keys['numerator'], keys['denominator']], 'covariance': None,\n"
          "         'variance_status': 'known', 'observation_model': 'known_normal_log_parameters',\n"
          "         'log_basis': 'natural_log_canonical_parameter', 'origin': 'reported', 'source': None}\n"
          'def refused(inputs, model):\n'
          '    try:\n'
          '        populate_kinetic_contrast(inputs, model)\n'
          '    except ExperimentalContractError as error:\n'
          "        return error.args[0].split(':')[0]\n"
          'print(refused(inputs, model))\n'
          "both = dict(inputs, denominator=operand(10.0, '2'))\n"
          'keys = kinetic_operand_keys(both)\n'
          "print(refused(both, dict(model, measurement_keys=[keys['denominator'], keys['numerator']])))",
 'runs': 'python',
 'seen_in': (('literature/experimental_activity_evidence_literature_kinetic_calculations.py',
              'the same code for the other kind of evidence; only the import of the contract error differs'),
             ('literature/evolutionary_history_evidence_literature_kinetic_model_inputs.py',
              "read_kinetic_model takes the two keys from kinetic_operand_keys and checks a model's owners "
              'against them'),
             ('literature/evolutionary_history_evidence_literature_kinetic_validation.py',
              'recomputes each key from the saved operand and compares it with the one the sheet holds')),
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_binding_models/binding_model_operand_keys/a_covariance_belongs_to_named_physical_measurements.py',
               'the same rule for the two-estimate binding comparison'),
              ('literature/lessons/evolutionary_history_evidence_literature_binding_interaction_calculations/binding_interaction_operand_keys/an_estimate_has_a_key_made_from_its_content_and_a_model_must_name_the_four.py',
               'the same rule for four estimates, where a key is kept apart from the identity of the fit it '
               'came from'),
              ('literature/lessons/evolutionary_history_evidence_literature_binding_model_inputs/read_binding_model/a_supplied_noise_model_is_read_from_retained_bytes_exactly_and_only_for_the_estimates_it_names.py',
               'how a supplied model is read from its document and checked against these two keys before any '
               'cell uses it'),
              ('literature/lessons/evolutionary_history_evidence_literature_kinetic_model_storage/LiteratureKineticModelRepository/a_model_layer_adds_the_cells_that_need_a_supplied_noise_model_as_a_second_sheet_over_a_saved_one.py',
               'the model layer that adds the variance, likelihood and index cells over a saved kinetic '
               'sheet, using these keys'))}
