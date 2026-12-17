LESSON = {'topic': "Each provider declares a cell's unit, comparator and meaning in its own place; the reader takes "
          'only that declaration after checking it belongs to the cell, and keeps a limit as a limit, a '
          "range, an empty cell and the provider's caveats as they are, never a default",
 'use_when': 'reading a value out of an outside table whose meaning sits in neighbouring columns, in coded '
             'fields or in a second document (a metadata record, an assay description); turning a deposited '
             "value into a quantity for grading without losing censoring ('<', '>'), a reported range, a "
             "native scale, an empty cell or a unit that cannot be converted; keeping a provider's own "
             'comments with the number they qualify',
 'files': ('task.py',),
 'says': 'One reader serves four providers. Every cell ends the same way: its value must be a plain finite '
         "number or empty, its unit and comparator come from the provider's own declaration, and the "
         'quantity is one of three statuses with a reason. What is adjusted per provider is only where that '
         'declaration is found and how it is shown to belong to the cell.\n'
         "The common end. A point: a number, a known unit, the comparator '='; the value is converted to the "
         "unit of the grader's table (nanomolar to micromolar by 0.001, percent to a fraction by 0.01, per "
         "second to per minute by 60). A bound ('bounded', reason 'reported_censoring_event') when the "
         "comparator is '<', '<=', '>' or '>=': the value is None and 'bound' holds the converted limit, as "
         "the upper side for '<' and '<=' and the lower side for '>' and '>=', with the relation 'lt', 'le', "
         "'gt' or 'ge'; a reported limit is kept as the limit the provider reported. Unavailable, with a "
         "reason: 'native_measurement_missing' for an empty cell or one reading NA, NaN, nan or null; else "
         "'native_measurement_unit_unresolved' when the declaration gives no unit; else "
         "'native_measurement_relation_unresolved' when it gives no usable comparator (none, a range, two "
         "that conflict, or any sign other than '=', '<', '<=', '>' and '>='); and, whenever a unit was "
         "declared, 'native_measurement_unit_unsupported:<unit>' replaces the reason if the unit is not in "
         'the table (ppm, mg/kg, day). A value that is a word, a boolean or an infinity is refused, not made '
         "unavailable. Units are first renamed from the databases' spellings ('s^(-1)', 'min^(-1)', "
         "'percent', 'ratio') and then converted only through the one table the grader uses for printed "
         'numbers, which the reader imports from the grading inputs when it needs it. That module imports '
         "the assay grader, which needs scipy, so any cell whose declared unit is not 'native_score' loads "
         'the grader; copying the reader means copying that table and what it imports.\n'
         'The adjustments, and when a designer wants each.\n'
         '- The declaration sits beside the value in the same record (SABIO-RK, ChEMBL): take it from there '
         "and nowhere else. SABIO-RK's field 'parameter:N' names the Nth kinetic parameter of the entry, "
         "whose start value, unit and type are read. ChEMBL's field chooses the pair: 'standard_value' with "
         "standard_units, standard_relation and standard_type, or 'value' with units, relation and type; any "
         'other field is refused.\n'
         '- The provider reports a range (SABIO-RK, an end value that differs from the start): the '
         "comparator becomes 'range' and the quantity is unavailable, with the qualification that a range is "
         'neither a point nor censoring. Want this wherever a source can give an interval: it is not a '
         'measurement of one value and not a limit, and neither may be made of it.\n'
         '- The table alone does not say what its numbers are (MaveDB scores, PubChem results): a second '
         'source is required as metadata_source_ref, from the same provider, fetched completely, and of the '
         "right section ('scores' with 'metadata'; 'results' with 'description'). It must be the table's "
         "own: a score row's accession must begin with the metadata's urn followed by '#'; the description's "
         "assay id must be the results source's accession. And the field must be declared there: a score "
         'column the metadata lists, a result column the description defines. Otherwise the call is refused '
         'with a coded error, and nothing is guessed. Want this whenever the meaning of a column lives in '
         'another document: a declaration that belongs to some other table would give a number the wrong '
         "meaning. The metadata source joins the quantity's source_refs.\n"
         "- The score has no unit of its own (MaveDB): the unit is 'native_score', the comparator '=', "
         "nothing is converted, and the qualifications say the score's definition needs the assay's "
         'interpretation and keep the variant and the construct background. Want this for any score that '
         'means something only within its own assay.\n'
         "- The unit is a code (PubChem): it is read through the provider's own table of unit codes (1 to 27 "
         'and 254); a code not in it, or none, leaves the unit unresolved rather than guessed.\n'
         '- Two places declare the comparator (PubChem): a normalised table declares value, type, unit and '
         "comparator in separate columns. When the field is 'Standard Value' and the description defines, "
         "and the row holds, 'Standard Type', 'Standard Units' and 'Standard Relation', those are used (the "
         "unit only when the value's own definition gives none) and their definitions are kept in the "
         "qualifications. A cell may also carry its comparator inline ('<', '<=', '>', '>=', '='). Where "
         "both are present and disagree the comparator becomes 'conflicting', the quantity is unavailable "
         'and the qualifications say so; a plain number in a table that declares no comparator column is a '
         'reported point. Want this wherever a value can be qualified in two places: a disagreement is '
         'reported, never settled by picking one.\n'
         'What the provider said about the cell stays beside it as qualifications: the native parameter type '
         "(kcat, IC50), ChEMBL's data validity comment, activity comment and potential duplicate when set, "
         "PubChem's result definition and activity outcome, the variant of a score, and 'source_cell:' with "
         "the artifact the cell came from. A provider's label does not become a number of confidence.\n"
         'Why: the reader keeps native units, censoring, missingness and score definitions explicit and '
         'supplies no assay validity, variance or prediction defaults; the comments in the evolutionary '
         "history copy of the reader say why the PubChem unit codes are read from the provider's table and "
         "why the normalised columns are checked against the assay's description before the row is used.\n"
         "Fixed numbers: the PubChem unit codes are the provider's definitions; the section names and the "
         "urn separator '#' are the providers' formats; the tokens read as missing, the renamed spellings "
         "and the unit factors are lists of the reader and of the grader's table. None takes a decision from "
         'an Episode.\n'
         'The lines need no unit conversion: they read a MaveDB score as a point, an empty score as '
         'unavailable, a ChEMBL activity whose unit is not declared as unavailable with its validity comment '
         'kept, and refuse a score read with the metadata of another score set.',
 'shows': 'import json\n'
          'from function_library.readers.experimental_activity_evidence_experimental_database_measurements '
          'import read_measurement\n'
          "bodies = {'scores': "
          "b'accession,hgvs_pro,score\\nurn:mavedb:00000105-a-1#1,p.Thr10His,0.41564\\nurn:mavedb:00000105-a-1#2,p.Thr10Ala,NA\\n',\n"
          "          'meta': json.dumps({'urn': 'urn:mavedb:00000105-a-1', 'datasetColumns': "
          "{'scoreColumns': ['score']}}).encode(),\n"
          "          'other_meta': json.dumps({'urn': 'urn:mavedb:00000999-b-1', 'datasetColumns': "
          "{'scoreColumns': ['score']}}).encode(),\n"
          "          'activities': json.dumps({'activities': [{'activity_id': 7, 'standard_value': '12.5', "
          "'standard_units': None, 'standard_relation': '=',\n"
          "                                                    'standard_type': 'IC50', "
          "'data_validity_comment': 'Outside typical range'}]}).encode()}\n"
          "section = {'scores': 'scores', 'meta': 'metadata', 'other_meta': 'metadata', 'activities': None}\n"
          "provider = lambda ref: 'chembl' if ref == 'activities' else 'mavedb'\n"
          'class Sources:\n'
          '    def source(self, ref, view):\n'
          "        return {'content': bodies[ref], 'artifact_ref': 'artifact_' + ref}\n"
          "record = lambda ref: {'record_type': 'source', 'id': ref, 'provider': 'experimental.' + "
          'provider(ref)}\n'
          "receipt = lambda ref: {'request': {'operation': 'public.' + provider(ref) + '.read', 'arguments': "
          "{'section': section[ref]}},\n"
          "                       'transport': {'response': {'status': 200, 'body_complete': True}}}\n"
          'def read(ref, index, field, meta):\n'
          "    selector = {'kind': 'database_measurement', 'source_ref': ref, 'record_index': index, "
          "'field': field, 'metadata_source_ref': meta}\n"
          '    return read_measurement(selector, sources=Sources(), read_record=record, '
          "read_database_request=receipt, role='effect')\n"
          "for ref, index, field, meta in (('scores', 0, 'score', 'meta'), ('scores', 1, 'score', 'meta'), "
          "('activities', 0, 'standard_value', None)):\n"
          '    result = read(ref, index, field, meta)\n'
          "    print(result['status'], result['reason'], result['value'], result['unit'], "
          "result['qualifications'][:-1])\n"
          'try:\n'
          "    read('scores', 0, 'score', 'other_meta')\n"
          'except ValueError as error:\n'
          "    print('refused:', error)\n",
 'runs': 'python',
 'seen_in': (('readers/experimental_activity_evidence_experimental_database_measurements.py',
              'read_measurement: one branch per provider finds the declaration, then the common end '
              '(_number, the statuses, the renamed spellings, the conversion and the bound) is the same for '
              'all four'),
             ('readers/evolutionary_history_evidence_experimental_database_measurements.py',
              'the same reader for the evolutionary history evidence, differing only in import lines, line '
              'breaks, comments and the name of one local variable; its comments at the PubChem unit codes, '
              'the normalised columns and the inline comparator state why each declaration is read and '
              'checked as it is'),
             ('literature/experimental_activity_evidence_literature_assay_grading_inputs.py',
              '_unit: the one table of units and exact factors this reader converts through'),
             ('literature/evolutionary_history_evidence_literature_assay_grading_inputs.py',
              '_unit: the same table, which the evolutionary history copy of the reader converts through'),
             ('records/experimental_activity_evidence_experimental_database_records.py',
              "summarize says 'metadata_required' (the urn or the assay id) beside MaveDB scores and PubChem "
              'results, so the model knows the second source is needed')),
 'leads_to': (('readers/lessons/experimental_activity_evidence_experimental_database_measurements/read_measurement/a_model_names_the_place_of_a_database_cell_and_code_reads_it_from_a_complete_request_keyed_by_the_providers_own_identifiers.py',
               'How the place of a cell is named, what counts as a source, and how the measurement is keyed '
               'so that one cell read twice is one measurement.'),
              ('records/lessons/experimental_activity_evidence_experimental_database_records/read_records/a_database_response_is_shown_as_pages_of_its_own_records_and_each_measurement_by_where_it_sits.py',
               'Which cells the model is offered as measurements, and where the record view tells it that a '
               'score or result needs its metadata as a second source.'),
              ('literature/lessons/evolutionary_history_evidence_literature_assay_grading_inputs/read_assay_grading_inputs/a_held_cell_or_printed_number_enters_the_common_sheet_as_one_operand_routed_by_its_quantity_keeping_its_limits_origin_and_measurements.py',
               "How a point, a bound or an unavailable quantity from this reader enters the grader's common "
               'sheet as one operand that keeps its limit and its caveats.'))}
