LESSON = {'topic': 'A table of binding parameters is validated whole, then rows are selected only by exact labels '
          'into a reference arm and a test arm, each value kept as printed (a limit stays a limit) and each '
          'row tied to where it was printed',
 'use_when': 'turning a supplied table of fitted binding parameters (IC50 or a reported Hill Kd), typed in '
             'as a table or transcribed from a picture, into controlled data for the comparison of two '
             'ligands of one protein state in one experiment, without aliasing a name, averaging repeats or '
             'calling a limit a number',
 'files': ('task.py',),
 'says': 'Point: read_binding_parameter_table takes a table given as JSON text and the exact subject, state, '
         'experiment, the reference ligand, the test ligand and the parameter kind, and returns the rows of '
         'the two arms in nM with, for each row, its value, its relation (equal, greater, greater or equal, '
         'less, less or equal, or unreported), any printed spread, its origin and exactly where it was '
         'printed. It chooses nothing about what the numbers mean.\n'
         'The table is closed: a version, an id, the parameter kind (ic50 or reported_hill_kd), one unit for '
         'the table (nM, uM or mM, with the micro sign or Greek mu allowed), an uncertainty basis, a minimum '
         'experiment count and the rows. Each row names subject, state, experiment, ligand, a printed '
         'expression and a locator. The whole table and every row must be well formed, including rows that '
         'are not selected, because the table is kept whole by the store. A table of another parameter kind '
         'than the one asked for is refused (binding_parameter_kind_mismatch).\n'
         'The locator says where the expression was printed. For a table it is the zero-based row and the '
         'column. For a table transcribed from a picture (representation retained_visual_transcription) it '
         'is the original source, the original artifact and a rectangle of four non-negative integers with '
         'positive width and height; the store then checks that the image is held and holds the rectangle. A '
         'row keeps both its position in the supplied rows and its original locator, as two things.\n'
         'Selection is by exact label and nothing else: a row is taken when its subject, state and '
         'experiment are the ones asked for, and goes to the reference arm when its ligand is the reference '
         'ligand and to the test arm when it is the test ligand. No name is mapped to a similar name. A '
         'label that no row carries leaves that arm empty and is not an error; several rows of one ligand '
         'are all kept, in order, and none is averaged.\n'
         "The expression is '[relation] NUMBER [+- NUMBER]', or 'n.d.', which is kept as no value with "
         'relation unreported. A limit (greater or less) is kept with its sign and a limit with a spread is '
         'refused (censored_parameter_has_spread). A parameter must be above zero, a spread not below zero, '
         "and a nonzero decimal that would underflow to zero is refused. Values are scaled by the table's "
         "unit into nM by exact factors. The table's uncertainty basis (a fit to an averaged curve, a spread "
         'between independent fitted parameters, or unknown) and the minimum number of experiments are kept '
         'as printed and are never upgraded to independent preparations, an exact n, an SD or an SEM. The '
         'origin of a row follows the representation: reported for a table, visual_transcription for a '
         "picture's transcription, synthetic for a fixture.\n"
         'When to use it: where the evidence is already a table of parameters of one comparison. Where the '
         'numbers are in prose, the readers of a sentence are the ones; where a table holds one experiment '
         'of rates, the rate reader reads every row and selects none.\n'
         'Fixed numbers: none takes a decision. The factors to nM are equivalences between spellings of the '
         'unit.',
 'shows': 'import json\n'
          '\n'
          'from function_library.literature.evolutionary_history_evidence_literature_binding_reader import '
          'read_binding_parameter_table\n'
          '\n'
          'table = {"version": "binding_parameter_table", "table_id": "T1", "parameter_kind": "ic50", '
          '"unit": "uM",\n'
          '         "uncertainty_basis": "unknown", "minimum_experiment_count": 3,\n'
          '         "rows": [{"subject": "P", "state": "apo", "experiment": "comp", "ligand": "A", '
          '"expression": "1.5 \\u00b1 0.2",\n'
          '                   "locator": {"row_index": 0, "column": "IC50"}},\n'
          '                  {"subject": "P", "state": "apo", "experiment": "comp", "ligand": "B", '
          '"expression": ">10",\n'
          '                   "locator": {"row_index": 1, "column": "IC50"}}]}\n'
          'read = read_binding_parameter_table({"source_ref": "s", "artifact_ref": "a", "text": '
          'json.dumps(table),\n'
          '                                     "representation": "primary_table"},\n'
          '                                    expected_subject="P", expected_state="apo", '
          'expected_experiment="comp",\n'
          '                                    reference_ligand="A", test_ligand="B", '
          'parameter_kind="ic50")\n'
          'reference, test = read["reference_rows"][0], read["test_rows"][0]\n'
          'assert (reference["value"], reference["relation"], reference["reported_spread"]) == (1500.0, '
          '"eq", 200.0)\n'
          'assert (test["value"], test["relation"]) == (10000.0, "gt") and read["unit"] == "nM"\n'
          'assert read["minimum_experiment_count"] == 3 and read["uncertainty_basis"] == "unknown"\n',
 'runs': 'python',
 'seen_in': (('literature/evolutionary_history_evidence_literature_binding_storage.py',
              "populate: gives this reader the table and the Episode's selection, then checks the custody of "
              "every transcribed row's image before the sheet is saved"),
             ('literature/evolutionary_history_evidence_literature_binding_visual_inputs.py',
              "imports _measurement and _SCALES, so a figure's printed expression is parsed by the same "
              'grammar and units'),
             ('literature/evolutionary_history_evidence_literature_binding_calculations.py',
              'the calculator that takes the two arms this reader returns'),
             ('literature/evolutionary_history_evidence_literature_rate_reader.py',
              'the table reader for rates, where every row is a reading and a mismatch is a refusal')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_binding_storage/LiteratureBindingRepository/a_transcribed_table_is_accepted_only_with_its_original_image_in_custody.py',
               'what the store checks of a transcribed table'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_observation_inputs/read_rate_observations/a_table_or_workbook_is_read_by_code_from_the_places_the_model_names_and_a_fact_that_does_not_fit_refuses_the_read.py',
               'the readers of rate tables and workbooks, which read every row the model names and refuse '
               'the whole read when a fact of the file does not fit'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_native_inputs/native_pair_reason/two_values_of_one_quantity_are_compared_only_when_the_source_states_what_makes_them_comparable.py',
               'the comparison of two printed values across the families of measurement, whose binding part '
               'says what the contrast requires of the two arms these rows fill'))}
