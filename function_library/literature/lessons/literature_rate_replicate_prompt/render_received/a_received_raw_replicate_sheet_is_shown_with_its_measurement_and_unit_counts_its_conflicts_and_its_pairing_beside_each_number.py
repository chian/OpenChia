LESSON = {'topic': 'A received raw replicate sheet is shown with the counts of measurements, representations and '
          'units, the conflicts and the pairing beside each number, and the statistical conditions beside '
          'each cell',
 'use_when': 'showing a deciding Episode the numbers of a comparison of two groups of raw readings so that '
             'it sees how many physical measurements and units each group rests on, whether any identity '
             'conflicted, which units were shared, and under what conditions each number holds',
 'files': ('task.py', 'messages/read_from_child.py'),
 'says': 'The point. render_received(parts, rows, section=..., table=...) shows the rows of one saved '
         'raw-replicate comparison as seven tables, one comparison for each sheet, so that the receiver '
         'reads every number with the design behind it. is_row recognises a row by evaluation_scope '
         'source_raw_rate_replicates and a component; rows_from_values finds rows at any depth of nesting '
         'and rows_from_reports in the top-level lists of each report.\n'
         'The seven tables: the requested components, each with value, unit, status, the reason it is '
         'unavailable, the statistical conditions it holds under (for example iid_units) and its origins, '
         'and whether it is approximate; the subject and experiment actually observed, with the unit model '
         'and the dependence across groups; the requested groups, with their status in the source and their '
         'arm, condition, endpoint and normalization; the repetition basis and actual counts of each group '
         '(sampling basis, physical measurements, representations, distinct units, complete units); each '
         'unit with its measurements, observed points, representations, whether it is complete, whether its '
         'identity conflicted and its limitations; the pairing, as shared units, reference-only units and '
         'test-only units; and the calculation of each component. A group the source did not contain appears '
         'in the group table with its status and in neither count table.\n'
         'What is particular here. The display separates physical measurements from representations and '
         'distinct units from complete units, and shows conflicting identities and the pairing of units, '
         'because these are the facts the instruction for raw replicates asks the model to keep and to '
         'decide from: an SE shown without the unit count, the dependence and the pairing would look like a '
         'property of the numbers. The statistical condition is a column of the component table, so a '
         'conditional SE is never shown as an ordinary value. Unlike the display of the entry reading, '
         'nothing is renamed with local numbers: units carry their own identities from the table. It reads '
         'no source and recomputes nothing, and it trusts the rows it is given; a row missing a field raises '
         'KeyError.\n'
         'Fixed numbers: none; the table titles and column names are fixed text.',
 'shows': 'from function_library.literature.literature_rate_replicate_prompt import rows_from_reports, '
          'render_received\n'
          "unit = {'sampling_unit': 'u1', 'sampling_basis': 'technical', 'measurement_count': 2, "
          "'point_count': 2, 'representation_count': 2, 'complete': True, 'conflicting_identity': False, "
          "'limitations': []}\n"
          'def group():\n'
          "    return {'status': 'observed', 'selection': {'arm': 'a', 'condition': 'c', 'endpoint': 'e', "
          "'normalization': 'n'}, 'observed': {'sampling_basis': 'technical', 'measurement_count': 2, "
          "'representation_count': 2, 'sampling_unit_count': 1, 'complete_unit_count': 1, 'units': [unit]}}\n"
          "row = {'evaluation_scope': 'source_raw_rate_replicates', 'component': 'rate_difference', "
          "'sheet_ref': 's1', 'value': 1.5, 'unit': 'uM/min', 'status': 'populated', 'unavailable_reason': "
          "None, 'conditional_on': [], 'input_origins': ['reported'], 'approximate': False, 'formula': "
          "'reference_rate-test_rate', 'observed_subject': 'S', 'observed_experiment': 'X', 'unit_model': "
          "'none', 'dependence': 'unknown', 'groups': {'reference': group(), 'test': group()}, 'pairing': "
          "{'shared_units': ['u1'], 'reference_only': [], 'test_only': []}}\n"
          'parts = []\n'
          'def section(parts, title, body):\n'
          '    parts.append((title, body))\n'
          'def table(headers, rows):\n'
          '    return [headers, *map(tuple, rows)]\n'
          "found = list(rows_from_reports([{'cells': [row]}]))\n"
          'render_received(parts, found, section=section, table=table)\n'
          'print(len(found), len(parts))',
 'runs': 'python',
 'with': ('is_row', 'rows_from_values', 'rows_from_reports'),
 'seen_in': (('literature/experimental_activity_evidence_literature_rate_replicate_storage.py',
              'the closed sheet whose rows these tables show'),
             ('literature/*_literature_rate_replicate_calculations.py',
              "the cells, the groups' unit lists and the pairing this display shows")),
 'leads_to': (('literature/lessons/literature_assay_prompt/literature_assay_prompt/the_instruction_of_a_family_of_measurement_settles_what_each_reading_is_before_any_number_names_its_look_alikes_and_leaves_the_numbers_to_code.py',
               'what the instructions of the entry, curve and raw-replicate readings tell the model, written '
               "in the one manner every family's instruction shares: what each reading is, the look-alikes "
               'to keep apart, and the numbers left to code'),
              ('literature/lessons/literature_rate_observation_prompt/render_received/a_received_sheet_of_reported_entries_or_of_curve_precision_is_shown_as_tables_that_put_each_number_beside_its_count_basis_and_what_it_does_not_establish.py',
               'the display of the entry and the curve readings, with local numbers for reuse'))}
