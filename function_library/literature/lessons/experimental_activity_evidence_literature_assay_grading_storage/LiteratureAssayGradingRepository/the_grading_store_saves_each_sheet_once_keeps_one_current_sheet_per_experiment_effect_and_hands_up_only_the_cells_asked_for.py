LESSON = {'topic': 'The store of the common grading sheet saves each grading once with every input it used, keeps one '
          "current sheet for each experiment's graded effect, counts the experiment as one instance however "
          'often it is seen, and hands up only the cells asked for, each with only the verdicts that bear on '
          'it',
 'use_when': 'saving the evaluation of one experiment so that a replay gives the same sheet, a later grading '
             'of the same effect replaces the current one while every earlier one stays readable, a repeated '
             'representation of an experiment is never counted as a second experiment, and a parent receives '
             'the values it asked for with what is needed to read and check them and nothing of the rest',
 'files': ('task.py', 'messages/final_to_parent.py', 'messages/read_from_child.py'),
 'with': ('assay_grading_cells_schema', 'family'),
 'says': 'LiteratureAssayGradingRepository(store, read_cells=None) keeps grading sheets in the store the '
         'Episode is given, which holds its own records and those passed to it. It has the shape of the '
         'store of a family of measurement (one call reads, calculates and saves; reading back checks and '
         "recomputes nothing; a parent gets only the cells asked for), and custody is the store's, so it "
         'keeps no ledger of its own. What is particular to the grading of experiments is below.\n'
         'One call, one sheet. populate(scope, page_source_ref, arguments, operation_key, requested) refuses '
         'a form without an experiment reference and a requested list that repeats or does not know a '
         'component, then runs the reader of operands with four callbacks that are the custody: a record '
         'only if held and in scope; a source only if held, in scope and, where the Episode is assigned one '
         "page, descended from that page's source, and its bytes only if their artifact's name is their "
         'hash; the cells of another sheet only if that sheet is held and a reader of cells was given (else '
         'assay_grading_reader_namespace_unbound); a retained database request after the same checks. Every '
         'record, artifact and row handed over is remembered, grade_assay makes the sheet, and one '
         'transaction saves an artifact with the form, the operands read, the sheet, the references the '
         'Episode possessed directly, the digest of every record read, the artifact behind every source '
         'representation and the rows taken from other sheets; an artifact with the request (operation key, '
         'form, scope, requested components); and one source record whose parents are every source the '
         "inputs came from with their ancestors. The sheet's reference is that record's identity, which "
         'names the request, so the same form, scope, operation key and requested components give the same '
         'reference and saving them again changes nothing, while another operation key or another requested '
         'list gives another sheet. All nine cells are saved (the table CELLS) even when none is requested; '
         "the outcome returns only the requested ones. read(sheet_ref) checks the record's kind, provider "
         'and version, recomputes its identity, reads the request and payload back from artifacts whose '
         "names are their hashes, requires the saved form to be the request's and the saved sources the "
         "record's parents, validates form, operands, sheet and the cells cut from it, and reads no source "
         'and grades nothing again.\n'
         'Which sheet is current. family(arguments, saved) is the revision family of a sheet: the '
         'experiment, the assertion, the kind of experiment, the quantity kind and the physical identity of '
         "the measured effect (its measurement keys, sorted; where it has none, the effect's selection as "
         'given). Each save writes the sheet to SHEETS and CURRENT[family] = the sheet, so the latest '
         'grading of the same effect of the same experiment about the same claim is the current one and the '
         "earlier ones stay saved and readable. The effect's identity is in the key so that a partial "
         'grading about another quantity of the same experiment does not withdraw the measurement. '
         'sheet_refs lists every sheet saved, current_sheet_refs the current one of each family in the order '
         'the families began; what reads a finding from saved sheets reads the current ones.\n'
         'One experiment, one instance. The experiment reference is an anchored reference record of type '
         "'assay', so it is tied to a place in a source and not to a label; the form's own description says "
         'to reuse it for another assessment of the same experiment and to give different experiments '
         'distinct references even when they share a protocol or a paper, and the instruction to the model '
         'says the same, adding that the reference is reused when a paper and a database show the same '
         'experiment and that a repeated representation or a revised extraction stays tied to its original '
         'experiment. Code does not decide that two references name one experiment; everything after counts '
         'references as given. The reference is part of the revision family, rides on every cell cut from '
         'the sheet, and is among the records a receiver must hold. What reads saved sheets counts distinct '
         'experiment references (two sheets of one experiment are two sheets and one experiment), and the '
         'aggregation takes each experiment once, refuses a repeated one, and checks that each chosen cell '
         'belongs to the experiment it is chosen for and to the claim being scored, before it adds or takes '
         'the maximum across experiments. Use this where the same experiment can reach the Episode in more '
         'than one representation and the score adds instances up: a repeated representation is not '
         'independent evidence.\n'
         "What goes up. _rows makes each cell a row that can be read alone: the grader's cell with the sheet "
         'reference, the evidence source, the evaluation scope, the kind, the assertion, the quantity kind, '
         'the experiment and annotation_credit null, and only the verdicts its guard used: none for the '
         'effect; variance correspondence for the variance and the precision; calibration for the recovery; '
         'identity and attribution for the attributed fraction; identity and condition scope for the '
         'condition response; every question of the kind but variance and sampling for a prediction error; '
         'all of them for the ratio, which alone carries the prediction model. This is a cut made by code '
         'from the saved record, so a cell cannot differ from its sheet, and verdicts that do not bear on a '
         'cell are not sent to a parent deciding on that cell. cells(sheet_ref, components) gives the saved '
         'rows of a sheet this Episode saved and refuses a repeated or unknown name; '
         'project_cells(sheet_ref, components) cuts them from the saved record of any held sheet. '
         'cell_record_refs(cells) lists what a receiver needs to hold to read and check them: the sheet, the '
         "evidence source, the assertion, the experiment, the cell's sources and every supporting reference. "
         'A store that holds the sheet can still cut any of its cells with project_cells: that is how the '
         'aggregation takes the cells it chooses by sheet and component.\n'
         "The closed cell. assay_grading_cells_schema() is the grader's cell with those added fields, each "
         "reference typed by its namespace, marked as the source 'literature_assay_grading_cells'. A report "
         'field bound to these cells must carry exactly this schema, compared as canonical text, so a '
         'message cannot declare a wider shape; the aggregation stores validate the cells they receive with '
         'it.\n'
         'Variation. The other copy of this store, for the eight-kind grader, is the same code with its own '
         'table names and three more ways to list: held_sheet_refs, the grading sheets the store holds that '
         'a tool made, its own and those passed or returned to it, and selected_sheet_refs (also named '
         'available_sheet_refs, as in its aggregation store), which reads and authenticates each, so one '
         'held sheet that fails its check refuses the whole listing instead of being left out. Ask the saved '
         'list for what this Episode did, the current list for what stands now, and the held list where '
         'sheets came from below.\n'
         'Fixed numbers: none. The table names and the naming of artifacts by their hash are identifiers.',
 'seen_in': (('literature/experimental_activity_evidence_literature_assay_grading_storage.py',
              'populate, read, family, _rows, cells, project_cells, cell_record_refs and '
              'assay_grading_cells_schema; the tables SHEETS, CELLS and CURRENT'),
             ('literature/evolutionary_history_evidence_literature_assay_grading_storage.py',
              'the same store for the eight-kind grader, adding held_sheet_refs and selected_sheet_refs / '
              'available_sheet_refs'),
             ('literature/experimental_activity_evidence_literature_assay_grading_inputs.py',
              'assay_grading_population_schema: the experiment reference, required, with the rule to reuse '
              'it written in its description; read_assay_grading_inputs, which populate gives its callbacks'),
             ('literature/evolutionary_history_evidence_literature_assay_grading_inputs.py',
              'the same form and reader for the eight-kind grader'),
             ('literature/*_evidence_literature_assay_grading_prompt.py',
              'the instruction states the rule of one experiment, one reference in words: a different '
              'experiment is another instance, a repeated representation or revised extraction stays tied to '
              'its original experiment, and the original reference is reused when a paper and a database '
              'show the same experiment'),
             ('literature/experimental_activity_evidence_literature_assay_grading.py',
              'grade_assay, the grading populate saves, and the cell and sheet schemas the cells are built '
              'from'),
             ('literature/evolutionary_history_evidence_literature_assay_grading.py',
              'the same for the eight-kind grader'),
             ('literature/experimental_activity_evidence_literature_sheet_policy.py',
              'family_use: what identifies the revision family of a grading sheet'),
             ('literature/literature_assay_grading_features.py',
              'assay_counts counts distinct experiment references; the finding is read from the current '
              'sheet'),
             ('literature/experimental_activity_evidence_literature_aggregation.py',
              'aggregate_a105 refuses a repeated experiment and checks each chosen cell belongs to its '
              'experiment'),
             ('literature/experimental_activity_evidence_literature_aggregation_storage.py',
              'takes the chosen cells with project_cells and validates them with assay_grading_cells_schema'),
             ('literature/evolutionary_history_evidence_literature_aggregation_storage.py',
              "the parent's store for the eight-kind grader: validates received cells and gathers their "
              'references with cell_record_refs'),
             ('forms/evolutionary_history_evidence_communication.py',
              "a report field bound to 'literature_assay_grading_cells' must carry exactly "
              'assay_grading_cells_schema()')),
 'leads_to': [('literature/lessons/experimental_activity_evidence_literature_rate_storage/LiteratureRateRepository/the_store_of_a_family_saves_once_reads_back_without_recomputing_and_hands_up_only_what_was_asked.py',
               'The store of a family of measurement, whose shape this store has: one call that saves once, '
               'a read that never recomputes, and only the cells asked for handed up.'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_storage/LiteratureRateRepository/the_same_store_with_custody_left_to_a_scoped_store.py',
               'Custody left to the store the Episode is given, which this store relies on instead of '
               'ledgers of its own.'),
              ('literature/lessons/evolutionary_history_evidence_literature_assay_grading/grade_experimental_measurement/one_experiment_on_a_common_sheet_of_nine_cells_each_from_what_it_names_with_a_log_evidence_ratio_only_under_a_declared_model.py',
               'The sheet that is saved: its nine cells and the verdicts each cell rests on.'),
              ('literature/lessons/evolutionary_history_evidence_literature_sheet_updates/publication/keeping_sheets_current_the_same_question_the_rebuilt_total_the_read_back_and_who_keeps_custody.py',
               'What counts as the same question is a policy kept apart from the store, and how the refresh '
               'of saved sheets reads it.'),
              ('literature/lessons/literature_finding_forms/sheet_return_fields/one_return_form_serves_every_level_of_a_chain_and_a_parent_gets_the_fields_it_selected_as_counts_and_references.py',
               'How sheets read upward are counted by distinct experiment, so two sheets of one experiment '
               'are one experiment.'),
              ('literature/lessons/experimental_activity_evidence_literature_aggregation/aggregate_a105/a_total_across_graded_experiments_is_declared_arithmetic_over_the_one_cell_the_parent_chose_for_each.py',
               'How the cells of the experiments are combined into one total for a claim, each experiment '
               'once.')]}
