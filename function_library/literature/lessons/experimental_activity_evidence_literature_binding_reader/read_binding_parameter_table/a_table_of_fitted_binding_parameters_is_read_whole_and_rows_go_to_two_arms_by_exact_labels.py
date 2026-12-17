LESSON = {'topic': 'A supplied table of fitted binding parameters is read whole, and its rows go into a reference arm '
          'and a test arm by exact labels only, each value kept as printed (a limit stays a limit) and tied '
          'to the place it was printed',
 'use_when': 'turning a table of fitted binding values (IC50 or a reported Hill Kd, typed in or transcribed '
             'from a picture) into the two arms of one comparison between two ligands of one protein state '
             'in one experiment, where a name must not be matched to a similar name, repeats must not be '
             'averaged and a limit must not become a point',
 'files': ('task.py',),
 'says': 'Point: read_binding_parameter_table takes a table given as JSON text and the labels of the '
         'comparison (subject, state, experiment, the reference ligand, the test ligand, the parameter kind) '
         'and gives back the rows of the two arms in nM. Each row keeps its value, its relation (equal, '
         'greater, greater or equal, less, less or equal, or unreported), its printed spread, where its '
         'value came from (reported, visual transcription or synthetic) and exactly where it was printed. No '
         'argument holds a number, so every number it returns was found in the table. It reads and selects; '
         'it does not infer a model, calculate a contrast, identify a biological subject or read image '
         'pixels.\n'
         'Why it is built so: the Episode that reads the paper names the comparison, and the reader only '
         'takes what the table prints for exactly those labels. What the design and the protein arrangement '
         'of the experiment were is not read from the table: the store that saves the sheet takes it from '
         'the Episode, with quoted witnesses, and requires a witness whenever the Episode states something '
         'other than unknown. A table of rates for one experiment is read by the rate reader instead, which '
         'selects no rows; a table of numbers in running prose by the readers of a paragraph.\n'
         'How the table is taken. It is closed: a version, an id, the parameter kind (ic50 or '
         'reported_hill_kd; a table of another kind than the one asked for is refused), one unit for the '
         'whole table (nM, uM or mM, with either micro sign), an uncertainty basis (a fit to an averaged '
         'curve, a spread between independent fitted parameters, or unknown), a minimum number of '
         'experiments (none, or a positive integer) and the rows. Every row is checked, including the rows '
         'that are not selected, because the store keeps the whole table. A row names subject, state, '
         'experiment, ligand, a printed expression and a locator. For a printed table the locator is the '
         'zero-based row and the column; for a table transcribed from a picture it is the original source, '
         'the original artifact and a rectangle of four non-negative whole numbers with positive width and '
         'height. This reader checks only the form of that rectangle; the store, which holds the image, '
         'checks that the image is there and holds the rectangle. A row keeps its position among the '
         'supplied rows and its original locator as two separate things.\n'
         'Selection is by exact label and nothing else. A row is taken when its subject, state and '
         'experiment are the ones asked for; it goes to the reference arm when its ligand is the reference '
         'ligand and to the test arm when it is the test ligand, and is left out when it is neither. A label '
         'no row carries leaves its arm empty and is not an error. Several rows of one ligand are all kept, '
         'in order; none is averaged.\n'
         "The expression is '[relation] NUMBER [+- NUMBER]', or the literal n.d., which is kept as no value "
         'with the relation unreported. A limit keeps its sign, and a limit printed with a spread is refused '
         '(censored_parameter_has_spread). A parameter must be above zero, a spread not below zero, and a '
         'nonzero decimal that would underflow to zero is refused. The uncertainty basis and the minimum '
         'number of experiments are kept as the table prints them and are never upgraded to independent '
         'preparations, an exact n, an SD or an SEM.\n'
         'What is particular to this kind of evidence: the store of binding comparisons reads the saved '
         'source as text, calls this reader with the labels the Episode gave, and, when the table is a '
         'transcription, goes on to check for every row that its original source is one of the saved '
         "source's parents, that the original image opens and that the rectangle lies inside it, before it "
         'hands the two arms to the calculator of the contrast. The grammar of an expression and the table '
         'of units this file holds are used by many other pieces of the kind; that is taught in its own '
         'lesson.\n'
         'Fixed numbers: none takes a decision. The factors to nM are equivalences between spellings of a '
         'unit, and the rectangle and the minimum count are rules of the form.',
 'shows': 'import json\n'
          '\n'
          'from function_library.literature.experimental_activity_evidence_literature_binding_reader import '
          'read_binding_parameter_table\n'
          '\n'
          'table = {"version": "binding_parameter_table", "table_id": "T2", "parameter_kind": '
          '"reported_hill_kd", "unit": "nM",\n'
          '         "uncertainty_basis": "fit_to_averaged_curve", "minimum_experiment_count": None,\n'
          '         "rows": [{"subject": "P", "state": "apo", "experiment": "e1", "ligand": "A", '
          '"expression": "40 \\u00b1 5",\n'
          '                   "locator": {"row_index": 0, "column": "Kd"}},\n'
          '                  {"subject": "P", "state": "apo", "experiment": "e1", "ligand": "B", '
          '"expression": "n.d.",\n'
          '                   "locator": {"row_index": 1, "column": "Kd"}},\n'
          '                  {"subject": "P", "state": "holo", "experiment": "e1", "ligand": "B", '
          '"expression": "9",\n'
          '                   "locator": {"row_index": 2, "column": "Kd"}}]}\n'
          'read = read_binding_parameter_table({"source_ref": "s", "artifact_ref": "a", "text": '
          'json.dumps(table),\n'
          '                                     "representation": "primary_table"},\n'
          '                                    expected_subject="P", expected_state="apo", '
          'expected_experiment="e1",\n'
          '                                    reference_ligand="A", test_ligand="B", '
          'parameter_kind="reported_hill_kd")\n'
          'assert read["reference_rows"][0]["value"] == 40.0 and '
          'read["reference_rows"][0]["reported_spread"] == 5.0\n'
          'assert len(read["test_rows"]) == 1 and read["test_rows"][0]["value"] is None\n'
          'assert read["test_rows"][0]["relation"] == "unreported" and read["unit"] == "nM"\n',
 'runs': 'python',
 'seen_in': (('literature/experimental_activity_evidence_literature_binding_storage.py',
              "populate: calls this reader with the Episode's labels, then checks the lineage and the region "
              "of every transcribed row's image before the calculator of the contrast is called"),
             ('literature/experimental_activity_evidence_literature_binding_calculations.py',
              'the calculator that takes the two arms this reader returns'),
             ('literature/evolutionary_history_evidence_literature_binding_reader.py',
              'the same reader made for the other kind of evidence; its lesson teaches the same behaviour')),
 'leads_to': [('literature/lessons/experimental_activity_evidence_literature_binding_reader/read_binding_parameter_table/one_grammar_of_a_printed_value_and_one_table_of_concentration_units_serve_every_reader_and_grader_of_the_kind.py',
               "What else of this file the kind's readers and graders use: the grammar of one printed value "
               'and the table of concentration units.'),
              ('literature/lessons/evolutionary_history_evidence_literature_binding_storage/LiteratureBindingRepository/a_transcribed_table_is_accepted_only_with_its_original_image_in_custody.py',
               "What the store checks of a transcribed table's original images before the two arms reach the "
               'calculator.'),
              ('literature/lessons/evolutionary_history_evidence_literature_binding_calculations/populate_binding_contrast/one_physical_cell_counts_once_and_a_conflict_empties_the_arm.py',
               "How the calculator reduces each arm's rows to one reading, counts copies of one cell once "
               'and empties an arm read two ways.'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_observation_inputs/read_rate_observations/a_table_or_workbook_is_read_by_code_from_the_places_the_model_names_and_a_fact_that_does_not_fit_refuses_the_read.py',
               'The readers of delimited tables and workbooks for rates, where a row of another experiment '
               'refuses the whole read instead of being skipped and choosing the reference and the test is '
               'left to the calculator.'),
              ('literature/lessons/evolutionary_history_evidence_literature_binding_visual_inputs/read_binding_visual_inputs/a_number_printed_in_an_image_is_nominated_by_the_episode_authenticated_by_code_and_read_only_when_exact.py',
               'The reader of the same values printed in an image, whose table for this reader is marked '
               'complete or partial with every withheld cell listed, so a partial table is taken only '
               'knowingly.')]}
