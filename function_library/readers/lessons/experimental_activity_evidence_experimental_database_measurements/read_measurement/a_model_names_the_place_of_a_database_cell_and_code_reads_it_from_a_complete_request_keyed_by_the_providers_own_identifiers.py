LESSON = {'topic': 'A model names only the place of a database cell; code reads the value from the original bytes of '
          "a source whose request completed successfully, and keys it by the provider's own identifiers of "
          'the cell, so the same cell read twice is one measurement',
 'use_when': 'letting an Episode use a value deposited in a public experimental database (a kinetic '
             'parameter, an activity value, an assay result, a variant score) as the measured effect it is '
             'graded on, without a model ever typing the number; refusing a value whose fetch failed or was '
             'cut short; giving each measured value a key so that two fetches of one deposited value are '
             'recognised as one measurement and not two',
 'files': ('task.py',),
 'with': ('measurement_schema',),
 'says': 'read_measurement turns a place into one measured quantity: value, unit, status, reason, one '
         "measurement key, the sources it rests on, 'origin' 'reported', 'native_component' (provider:field) "
         'and the qualifications the provider attached. The assay grader takes that quantity as the effect '
         'of one experiment like any other operand.\n'
         "The place is the form measurement_schema: kind 'database_measurement', source_ref, record_index "
         '(an integer from 0), field (1 to 200 characters) and metadata_source_ref (a record id or null); '
         'all five are required and nothing else is allowed. There is no field for the value, the unit or '
         'the comparator, so the model cannot supply a number: it chooses which cell, and code reads what '
         'the cell holds. The record view of a retained source hands the model a ready selector for the '
         'cells it offers as measurements, and the model copies one into the grading form, which offers it '
         'for the effect only. The place is checked when it is read, not when the form is filled: an index '
         'out of range or a field the provider does not declare is refused when read_measurement runs.\n'
         'What counts as a source. The reference must be a record of type source whose id is that reference, '
         'from one of the four providers the reader knows (SABIO-RK, ChEMBL, MaveDB, PubChem BioAssay; any '
         'other, BRENDA among them, is refused). Its retained request, handed in by the '
         'read_database_request callback, must be a search or read of that same provider whose response has '
         'status 200 and a complete body; anything else is refused '
         "('database_measurement_complete_successful_source_required'). The value is then read from the "
         "source's original bytes, never from a readable projection of them, by the same row numbering the "
         "record view showed (the record view's own parser native_rows for MaveDB scores and PubChem "
         "results; the 'data' and 'activities' lists taken by key for SABIO-RK and ChEMBL). A partial or "
         'failed fetch would give a number from bytes nobody can vouch for, so it is no source at all; the '
         'record view applies the same test before it shows a page.\n'
         "The key. The measurement key is a hash of the cell's own native identity: for SABIO-RK the entry "
         'id and the parameter index; for ChEMBL the activity id; for MaveDB the variant accession and the '
         'field; for PubChem BioAssay the assay id, the result tag, the substance id and the field; each '
         "with the provider's name. The request, the source reference and the artifact are not in it, so a "
         'second search that returns the same row, or a second read of the same page, gives the same key, '
         'while source_refs still name every source it was read from. The grader compares the keys of the '
         "effect with those of a prediction and gives 'prediction_reuses_observed_measurement' when they "
         'share one, so a prediction cannot pass the observation off as independent by fetching it again '
         "through another request. ChEMBL's key holds the activity id alone, so its standard value and its "
         'original value are one measurement.\n'
         'The role. Any role but the effect is refused: the reader gives measured parameters and scores, not '
         'variances, attribution fractions, recoveries or independent predictions, and supplies no assay '
         "validity, variance or prediction defaults. Those operands come from the form's other kinds of "
         'selection or are left null.\n'
         'When another design is right: a number printed in a paper is read from its span by the reader of '
         'printed numbers; this reader is for a value the database itself deposits as a cell.\n'
         "What is refused and how: a wrong place, a source that is not the cell's, a declaration that is not "
         "the table's own, or a value that is not a plain finite number raises a coded ContractError; a "
         "ChEMBL source fetched from any collection but 'activities', or a SABIO-RK body with no 'data' "
         'list, fails with an uncoded Python error, since those lists are taken by key (the record view '
         'offers ChEMBL selectors only for activity rows).\n'
         'Fixed numbers: status 200 is the success status of the request; the 200 characters of the field '
         'and the 24 hexadecimal characters of the key are guards of the form and of the shared identity '
         'function. None takes from the Episode its choice of which cell is the effect.\n'
         'The lines read one deposited score through two different fetches, which give one key, and refuse a '
         'third fetch whose body was cut short.',
 'shows': 'import json\n'
          'from function_library.readers.experimental_activity_evidence_experimental_database_measurements '
          'import read_measurement\n'
          "scores = b'accession,hgvs_pro,score\\nurn:mavedb:00000105-a-1#1,p.Thr10His,0.41564\\n'\n"
          "metadata = json.dumps({'urn': 'urn:mavedb:00000105-a-1', 'datasetColumns': {'scoreColumns': "
          "['score']}}).encode()\n"
          'class Sources:\n'
          '    def source(self, ref, view):\n'
          "        return {'content': metadata if ref == 'meta' else scores, 'artifact_ref': 'artifact_' + "
          'ref}\n'
          "record = lambda ref: {'record_type': 'source', 'id': ref, 'provider': 'experimental.mavedb'}\n"
          'def read(ref, complete=True):\n'
          "    receipt = lambda r: {'request': {'operation': 'public.mavedb.read', 'arguments': {'section': "
          "'metadata' if r == 'meta' else 'scores'}},\n"
          "                         'transport': {'response': {'status': 200, 'body_complete': complete or r "
          "== 'meta'}}}\n"
          "    selector = {'kind': 'database_measurement', 'source_ref': ref, 'record_index': 0, 'field': "
          "'score', 'metadata_source_ref': 'meta'}\n"
          '    return read_measurement(selector, sources=Sources(), read_record=record, '
          "read_database_request=receipt, role='effect')\n"
          "first, second = read('scores_fetched_first'), read('scores_fetched_again')\n"
          "print(first['value'], first['source_refs'], second['source_refs'], first['measurement_keys'] == "
          "second['measurement_keys'])\n"
          'try:\n'
          "    read('scores_cut_short', complete=False)\n"
          'except ValueError as error:\n'
          "    print('refused:', error)\n",
 'runs': 'python',
 'seen_in': (('readers/experimental_activity_evidence_experimental_database_measurements.py',
              'measurement_schema is the form of the place; _record makes the checks of the source and its '
              'request; read_measurement builds native_measurement, the identity the key is made from, in '
              "each provider's branch"),
             ('readers/evolutionary_history_evidence_experimental_database_measurements.py',
              'the same reader for the evolutionary history evidence, differing only in import lines, line '
              'breaks, comments and the name of the identity variable (native_identity); its comment at the '
              'role check states why only the effect is given'),
             ('records/experimental_activity_evidence_experimental_database_records.py',
              "summarize hands the model the ready selectors (for ChEMBL only 'standard_value', though the "
              "reader also reads 'value'; for MaveDB scores every column but the identifying ones, and for "
              'PubChem results every column not starting with PUBCHEM_, so some offered selectors are '
              'refused by the reader as undeclared); native_rows is the row numbering this reader shares; '
              'read_records makes the same test of a complete, successful request before it shows a page'),
             ('records/evolutionary_history_evidence_experimental_database_records.py',
              'the same record view for the evolutionary history evidence'),
             ('literature/experimental_activity_evidence_literature_assay_grading_inputs.py',
              'assay_grading_population_schema offers measurement_schema for the effect only; '
              'read_assay_grading_inputs calls read_measurement with read_database_request'),
             ('literature/evolutionary_history_evidence_literature_assay_grading_inputs.py',
              'the same offer and call for the evolutionary history evidence'),
             ('literature/experimental_activity_evidence_literature_assay_grading_storage.py',
              'read_database_request returns the retained receipt of the request that fetched the source and '
              'binds it to the saved sheet'),
             ('literature/experimental_activity_evidence_literature_assay_grading.py',
              'the grader compares the measurement keys of the effect and a prediction '
              "('prediction_reuses_observed_measurement')"),
             ('literature/evolutionary_history_evidence_literature_assay_grading.py',
              'the same comparison for the evolutionary history evidence')),
 'leads_to': (('records/lessons/experimental_activity_evidence_experimental_database_records/read_records/a_database_response_is_shown_as_pages_of_its_own_records_and_each_measurement_by_where_it_sits.py',
               "How the Episode is shown pages of the response's own records, each measurement cell carrying "
               'the selector it copies into the grading form.'),
              ('literature/lessons/evolutionary_history_evidence_literature_assay_grading_inputs/read_assay_grading_inputs/a_held_cell_or_printed_number_enters_the_common_sheet_as_one_operand_routed_by_its_quantity_keeping_its_limits_origin_and_measurements.py',
               'The whole set of operands a grader takes, of which a database measurement is one, and how '
               'each keeps its limit, its origin and the measurements under it.'),
              ('literature/lessons/literature_perturbation_inputs/read_perturbation_inputs/the_reader_of_a_family_reads_every_number_from_the_bytes.py',
               'The design for a number printed in a paper rather than deposited as a database cell: the '
               "model says where it is, and code reads it from the document's bytes."),
              ('readers/lessons/experimental_activity_evidence_experimental_database_measurements/read_measurement/each_provider_declares_a_cells_meaning_in_its_own_place_and_the_reader_keeps_limits_ranges_and_caveats_as_declared.py',
               "How each provider's cell is read once its place is named, and when what comes back is a "
               'point, a limit or unavailable.'))}
