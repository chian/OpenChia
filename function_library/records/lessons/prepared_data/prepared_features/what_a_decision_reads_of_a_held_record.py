LESSON = {'topic': 'What a deciding Episode is shown of a held record: numbers, booleans and fixed values read by '
          'code, with a fact the check did not establish absent',
 'use_when': 'a parent or a step must decide whether to use a built thing, rebuild it or move on, and you '
             'want it to decide from measures of the record (counts, sizes, whether the checks held) and not '
             "from paths, prose or a model's summary",
 'files': ('task.py', 'messages/final_to_parent.py'),
 'says': 'prepared_features(row) reads one prepared-data row and returns a flat mapping of controlled '
         "features: the kind, the state, usable, the input's record and residue counts, the count of files "
         'and their total bytes, and, where the receipt established them, the number of sequences and '
         'letters, whether the counts match the input, whether the database inventory is complete, and for a '
         'masked set the masked residues and fraction. No path and no text goes in.\n'
         '\n'
         'A fact the receipt did not establish is absent from the result, never defaulted. A database has '
         "sequences and letters and a masked set has a masked fraction; a masked set carries no 'sequences', "
         'so the key is missing, and a parse that failed leaves its fact None, which is dropped, so a count '
         'of zero and a count not measured are told apart. Two database facts are always set by the '
         "receipt's evaluation: inventory_complete and counts_match, the second False when the native "
         "summary was not parsed. The row's own fields carry the references and the failure codes; they are "
         'not copied into the features.\n'
         '\n'
         'The feature names are a fixed list in the function (the six names read from facts, beside the '
         "row's own fields): a subset of the facts the receipt's evaluation sets (info_parsed, "
         "output_present and mask_parsed are not among them). The list is the receipt's measures, read by "
         'code; it removes no choice from the deciding Episode, which is given measures and reaches what the '
         'row holds beyond them by its reference.\n'
         '\n'
         "Circumstance: the features are what the step that establishes the record returns beside the row's "
         "reference, for whoever decides which built thing a later search is given. A row's state and usable "
         'are among the features, so a decision about use turns on a recorded fact.',
 'shows': 'from function_library.records.prepared_data import prepared_features\n'
          '\n'
          "row = {'prepared_kind': 'masked_fasta', 'state': 'usable', 'usable': True, 'input_records': 12,\n"
          "       'input_residues': 3400, 'facts': {'files_count': 1, 'bytes_total': 3500, "
          "'masked_residues': 80,\n"
          "       'masked_fraction': 0.0235, 'sequences': None}}\n"
          'features = prepared_features(row)\n'
          "assert features['masked_fraction'] == 0.0235 and features['usable'] is True\n"
          "assert 'sequences' not in features and 'counts_match' not in features",
 'runs': 'python',
 'seen_in': (('jobs/blast_preparation_run.py',
              'acquire_prepared_data and prepare_locally: return prepared_features(values) with the '
              'reference of the row'),
             ('readers/blast_preparation_receipt.py',
              'evaluate: where each fact is established, or left None')),
 'leads_to': (('records/lessons/data_products/record_product/a_made_thing_is_one_typed_row_with_its_provenance_passed_and_asked_for_by_reference.py',
               'the prepared row these features are read from, and why a failed build stays on record with '
               'its reason'),
              ('jobs/lessons/blast_preparation_run/launch_preparation/launch_and_leave_or_wait_in_one_unit_come_back_once_record_what_it_built.py',
               'the step that judges the receipt and writes the row whose features these are, and how a '
               'running job is come back to'))}
