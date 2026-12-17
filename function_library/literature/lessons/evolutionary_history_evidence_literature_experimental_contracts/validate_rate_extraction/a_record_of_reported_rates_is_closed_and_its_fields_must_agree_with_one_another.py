LESSON = {'topic': 'A record of reported rates is closed and its fields must agree with one another: the check '
          'refuses a record that contradicts itself and says nothing about whether the paper is right',
 'use_when': 'building the record that carries rows read from a table of measurements (a value with a unit, '
             'a printed limit or an approximation, a spread and a count, and where each row came from) from '
             'the code that reads them to the code that calculates from them; deciding what such a check '
             'refuses and what it leaves to the calculator',
 'files': ('task.py',),
 'says': 'validate_rate_extraction(value) hands back a copy of a record of reported rates when every field '
         'is there, of the right kind and in agreement with the others, and otherwise raises '
         'ExperimentalContractError, a ValueError that carries a code and the path of the field (for example '
         'censor_status_mismatch at rows[0].bound). It is the one gate between the table reader that makes '
         'such a record (read_rate_table, which ends by calling it) and the calculators that use it '
         '(populate_rate_contrast calls it first). Its docstring limits what it claims: it validates '
         "representation, not the truth of a paper's assay; which arms and conditions are compared is the "
         "calculator's business, and the reader binds each row to its literal source fields.\n"
         'Closed. The record has exactly version, subject, experiment and rows; a row exactly arm, '
         'condition, endpoint, normalization, value, unit, status, bound, approximate, uncertainty, origin '
         'and source; the uncertainty exactly kind, magnitude, count and sampling_basis; the source exactly '
         'source_ref, artifact_ref, representation, row_number, header and raw_row. A missing or an extra '
         'field refuses (closed_fields_required); no field is optional, a thing the source does not give is '
         'a null. Texts must not be empty. A value is a finite int or float: a boolean, a string, NaN or an '
         'integer too large for a float refuses.\n'
         'The relations between fields, which are what the check is for. The status is observed, '
         'unavailable, censored or conflicting; an observed or censored row has a number, any other row has '
         'value null. The bound is none, lt, le, gt or ge, and it is not none exactly when the status is '
         'censored, so a printed limit cannot sit in a row that calls itself a point and a point cannot '
         'carry a limit. approximate is a true boolean kept beside the value. The uncertainty kind is sd, '
         'sem, unspecified or unreported; its magnitude is finite and not negative; unreported means no '
         'magnitude and every other kind needs one (the table reader keeps a printed magnitude whose kind is '
         'blank as unspecified, never as sd or sem). The count is empty or an integer of at least 1, and '
         'sampling_basis says what was repeated (biological_preparations, technical_measurements or '
         'unspecified). The origin is reported, graph_derived or synthetic; the representation of the source '
         'is primary_table, retained_extraction or synthetic_fixture, and a synthetic_fixture requires the '
         'origin synthetic, so a made-up table cannot pass as reported. row_number is an integer of at least '
         '2: line 1 of a table is its header, so a row of data cannot claim it.\n'
         'The unit must be one of the nine of RATE_UNITS, each with a physical dimension and an exact '
         'multiplier into the base unit of that dimension (nmol/min is 0.001 of umol/min; per_s is 60 of '
         'per_min). Amount per time, concentration per time, turnover per time and amount per time per mass '
         'are four different dimensions on purpose, and the calculators compare or subtract only inside one '
         'dimension. RATE_UNIT_ALIASES lists the other spellings a table may print (either micro sign in '
         "place of u, as in µmol/min, µM/min and µmol/min/mg, and 'µmol min−1 mg−1', 'μmol min−1 mg−1' and "
         "'nmol min−1 mg−1') and maps them to those nine. A unit outside the table is refused here "
         '(unsupported_rate_unit); the route that reads quoted spans of text keeps such a unit as an empty '
         'value with a reason instead.\n'
         'Two routes meet here. A record whose version is the native one (a105_rate_native_extraction), made '
         'from quoted spans of text and not from a table, is handed whole to validate_native_extraction, '
         'which derives each of its fields again from its spans; this function checks the table record '
         '(version a105_rate_table_extraction). The file also holds the vocabulary that both routes and the '
         'calculators of other readers import: the unit table, the headers of a table, the closed lists '
         'above.\n'
         'Nothing is repaired: a field that disagrees with another refuses the whole record.\n'
         'Fixed numbers: row_number at least 2 is the place of the first line after the header; a count of '
         'at least 1 is what a count is; the nine multipliers are exact equivalences between units. None '
         'takes a decision from an Episode.',
 'shows': 'from function_library.literature.evolutionary_history_evidence_literature_experimental_contracts '
          'import (\n'
          '    ExperimentalContractError, validate_rate_extraction)\n'
          '\n'
          "row = {'arm': 'wild type', 'condition': 'pH 7', 'endpoint': 'NADH oxidation', 'normalization': "
          "'per mg protein',\n"
          "       'value': 4.0, 'unit': 'nmol/min/mg', 'status': 'observed', 'bound': 'none', 'approximate': "
          'False,\n'
          "       'uncertainty': {'kind': 'sd', 'magnitude': 0.5, 'count': 3, 'sampling_basis': "
          "'technical_measurements'},\n"
          "       'origin': 'reported',\n"
          "       'source': {'source_ref': 's1', 'artifact_ref': 'a1', 'representation': 'primary_table', "
          "'row_number': 2,\n"
          "                  'header': 'arm,value', 'raw_row': 'wild type,4.0'}}\n"
          "record = {'version': 'a105_rate_table_extraction', 'subject': 'enzyme X', 'experiment': 'assay "
          "1', 'rows': [row]}\n"
          'assert validate_rate_extraction(record) == record\n'
          'try:\n'
          "    validate_rate_extraction({**record, 'rows': [{**row, 'status': 'censored'}]})\n"
          'except ExperimentalContractError as error:\n'
          "    assert (error.code, error.field) == ('censor_status_mismatch', 'rows[0].bound')\n",
 'runs': 'python',
 'seen_in': (('literature/evolutionary_history_evidence_literature_rate_reader.py',
              'read_rate_table makes the record from a CSV or TSV, maps each unit spelling with '
              'RATE_UNIT_ALIASES, keeps a magnitude with no printed kind as unspecified, and ends by calling '
              'this check'),
             ('literature/evolutionary_history_evidence_literature_rate_calculations.py',
              'populate_rate_contrast begins with validate_rate_extraction and uses RATE_UNITS to move each '
              'value to the base unit of its dimension'),
             ('literature/evolutionary_history_evidence_literature_rate_native_inputs.py',
              'validate_native_extraction, the check this function hands a native record to'),
             ('literature/evolutionary_history_evidence_literature_controlled_response_calculations.py',
              'uses RATE_UNITS to refuse a comparison of two arms whose units are of different dimensions'),
             ('literature/experimental_activity_evidence_literature_experimental_contracts.py',
              'the same record check for the other kind of evidence; only the import of the error class and '
              'of the native check differ')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_rate_native_inputs/read_rate_source_inputs/a_rate_unit_is_one_the_table_knows_or_one_the_source_defines.py',
               'what the route that quotes spans does with a unit outside the table, and the unit only the '
               'source can define'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_native_inputs/validate_native_extraction/a_saved_rate_extraction_is_rederived_from_its_saved_spans_and_matched_to_the_selection_that_made_it.py',
               'the check a native record is handed to, which works each field out again from its saved '
               'spans'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_calculations/populate_rate_contrast/a_rate_contrast_of_two_arms_keeps_every_assumption_it_was_not_given_as_an_explained_empty_cell.py',
               'what the calculator does with a record that passed, and why an uncertainty is filled only '
               'under a declared model'))}
