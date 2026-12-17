LESSON = {'topic': 'The record in which reported rates enter a calculation is closed and checked for how its fields '
          'relate, so that a limit stays a limit, a conflict has no value and an invented number cannot pass '
          'as a reported one; whether the assay is true is not its question',
 'use_when': 'defining the record through which measurements taken from a paper (a table, retained rows or '
             'quoted operands) reach a calculator, so that the calculator can trust it without reading a '
             'source: what is closed, which fields must go together, and what a missing, censored, '
             'conflicting or synthetic value looks like',
 'files': ('task.py',),
 'says': 'Point. validate_rate_extraction(value) is the one check that every record of reported rates passes '
         'before arithmetic is done on it, whether a reader made it from a table or a caller handed it in. '
         'It returns a copy or raises ExperimentalContractError with a stable code and the path of the field '
         '(closed_fields_required at rows[0], unsupported_rate_unit at rows[0].unit). Its own docstring says '
         "what it is not: it validates representation, not the truth of a paper's assay; matching arms and "
         "conditions to the comparison asked for is the calculator's step, and binding each row to its "
         "literal source fields is the reader's.\n"
         'The shape. The record has four fields (version, subject, experiment, rows); a record whose version '
         "is the one of quoted operands is passed on to that reader's own validator. Each row has exactly "
         'arm, condition, endpoint, normalization (each non-empty text), value, unit (one of the nine of the '
         'unit table), status (observed, unavailable, censored, conflicting), bound (none, lt, le, gt, ge), '
         'approximate (a true boolean), uncertainty (kind, magnitude, count, sampling basis), origin '
         '(reported, graph_derived, synthetic) and source. Every object has exactly its fields.\n'
         'How the fields must go together. A value is a finite int or float (not a boolean) or null; an '
         'observed or censored row must have one, and an unavailable or conflicting row must have none, so '
         'two printed numbers that disagree are recorded as a row with no value and never as one of them. A '
         'bound is present exactly when the status is censored, so a printed limit keeps its relation and is '
         'never turned into a point. An uncertainty of kind unreported has no magnitude, any other kind '
         'needs one, and a magnitude is never negative; the kinds are sd, sem, unspecified and unreported, '
         'so a spread of unknown kind is recorded as unspecified and is not taken for an SD. A count is '
         'absent or a positive integer, and the sampling basis says whether repeats were biological '
         "preparations, technical measurements or unspecified. The source of a row holds the table's "
         'references, its representation (primary table, retained extraction, synthetic fixture), the '
         'physical row number (2 or more, row 1 being the header), the header line and the raw row as '
         'printed; a row of a synthetic fixture must have origin synthetic.\n'
         'Units. The unit of a row is one of the nine names of the table in this file, each with its '
         "dimension and its multiplier into that dimension's base unit; spelling variants (micro sign, Greek "
         "mu, 'µmol min−1 mg−1') are mapped onto those names by the reader before the record is made, and "
         'the check accepts only the names. The table gives amount per time and concentration per time '
         'different dimensions, and the calculators do not compare rates of different dimensions. The lesson '
         'on the unit says what is done with a unit that the table does not hold.\n'
         'The circumstance. Validate at the door and trust inside: the reader validates what it builds, and '
         'the calculator validates again on entry (populate_rate_contrast does), so a record cannot reach '
         'the arithmetic by another route. The check names nothing about a model, an independence or a '
         'target, which are chosen by the request that comes after it.\n'
         "Fixed numbers. Row number 2 or more and a count of 1 or more are the shape of a table's data row "
         'and of a count; the lists of statuses, bounds, kinds, origins and representations are closed '
         'vocabularies. No decision of an Episode turns on them.',
 'shows': 'from function_library.literature.experimental_activity_evidence_literature_experimental_contracts '
          'import validate_rate_extraction\n'
          "row = {'arm': 'wild type', 'condition': 'pH 7', 'endpoint': 'NADH oxidation', 'normalization': "
          "'per mg', 'value': 12.0, 'unit': 'nmol/min', 'status': 'observed', 'bound': 'none', "
          "'approximate': False, 'uncertainty': {'kind': 'sd', 'magnitude': 1.5, 'count': 3, "
          "'sampling_basis': 'technical_measurements'}, 'origin': 'reported', 'source': {'source_ref': "
          "'source_t', 'artifact_ref': 'artifact_t', 'representation': 'primary_table', 'row_number': 2, "
          "'header': 'arm,value', 'raw_row': 'wild type,12'}}\n"
          "record = {'version': 'a105_rate_table_extraction', 'subject': 'enzyme E', 'experiment': 'rate', "
          "'rows': [row]}\n"
          "print(validate_rate_extraction(record)['rows'][0]['unit'])\n"
          "for change in ({'status': 'censored'}, {'value': None}, {'unit': 'uM/s'}):\n"
          '    try:\n'
          "        validate_rate_extraction({**record, 'rows': [{**row, **change}]})\n"
          '    except ValueError as error:\n'
          '        print(error)',
 'runs': 'python',
 'seen_in': (('literature/experimental_activity_evidence_literature_rate_reader.py',
              'read_rate_table builds the rows from a table, maps the spellings of units with '
              'RATE_UNIT_ALIASES and ends by calling this check'),
             ('literature/experimental_activity_evidence_literature_rate_calculations.py',
              'populate_rate_contrast validates the record again on entry and takes the dimension of each '
              'unit from RATE_UNITS'),
             ('literature/experimental_activity_evidence_literature_rate_native_inputs.py',
              'the reader of quoted operands makes the other version of the record, whose validator this '
              'check hands it to'),
             ('literature/experimental_activity_evidence_literature_partner_defined_units.py',
              'raises its refusals as the same ExperimentalContractError')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_rate_observation_inputs/read_rate_observations/a_table_or_workbook_is_read_by_code_from_the_places_the_model_names_and_a_fact_that_does_not_fit_refuses_the_read.py',
               'how a table becomes this record'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_calculations/populate_rate_contrast/a_rate_contrast_of_two_arms_keeps_every_assumption_it_was_not_given_as_an_explained_empty_cell.py',
               'what the calculator does with the record, and why an uncertainty is filled only under a '
               'declared model'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_native_inputs/read_rate_source_inputs/a_rate_unit_is_one_the_table_knows_or_one_the_source_defines.py',
               'the table of units, and the unit that only the source can define'),
              ('literature/lessons/experimental_activity_evidence_literature_contract_error/ExperimentalContractError/a_refusal_names_its_code_and_its_field_and_goes_back_as_feedback_never_as_a_grade.py',
               'The error this check raises, what its code, field and detail carry, and where it goes back '
               'as feedback.'))}
