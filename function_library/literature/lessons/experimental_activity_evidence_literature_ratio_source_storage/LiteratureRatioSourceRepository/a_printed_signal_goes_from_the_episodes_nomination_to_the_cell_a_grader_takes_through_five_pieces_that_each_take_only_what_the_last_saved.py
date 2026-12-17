LESSON = {'topic': "The path of one printed relative signal: the Episode's form, the reader of the bytes, the "
          'calculator, the check of the saved sheet and the store, each taking only what the one before '
          'saved',
 'use_when': 'building a way to turn a number a paper prints as a fraction or percentage of a reference (in '
             'its prose, or in a figure an Episode looked at) into values a grader can take, where the '
             'Episode must say what is compared, code must say what the bytes allow, and nobody downstream '
             'may choose a number',
 'files': ('task.py',),
 'says': "A printed relative signal is a variant's signal as a fraction (or percentage) of a reference's. It "
         'goes through five pieces, and each takes from the one before only what that one saved; none of '
         'them judges.\n'
         '1. The form. relative_signal_source_arguments_schema is the closed request the Episode fills, and '
         'validate_relative_signal_source_selection refuses a request whose states are not borne out by what '
         'it offers. The Episode says what is compared (thirteen meanings, each known, unknown or '
         'conflicting, with witnesses; four meanings from fixed lists) and where each printed literal is: a '
         'section and paragraph for prose, a region of an image view it made for a figure, with the literal '
         "typed as that region's quote. There is no field for a measured number. 'Unknown' is always "
         'accepted, so an Episode that cannot tell is never made to cite.\n'
         '2. The reader. read_relative_signal_source_inputs takes the request and two callbacks that give it '
         'bytes, and reads no store itself. It turns the request into an extraction: a quoted text span is '
         'found again at its exact bytes, a region is checked to lie inside its view, and each literal is '
         'parsed into an exact fraction and the interval of reported values it allows (a printed limit stays '
         'a range). What cannot be read is kept as unavailable, or as a capability gap for a sentence the '
         'grammar does not take; nothing is guessed.\n'
         '3. The calculator. populate_relative_signal_from_source takes the extraction alone and returns a '
         'sheet of seven cells and three flags. Ratio, difference from the reference and log ratio get a '
         'value only when every selected reading is resolved and agrees; they are one contribution, not '
         'three. Four cells stay empty and name the model that would fill them.\n'
         '4. The saved check. validate_relative_signal_saved derives each saved reading, cell and flag again '
         'from the saved selection and extraction and requires it to equal what was saved, opening no '
         'source.\n'
         '5. The store. LiteratureRatioSourceRepository authorizes the sources and views, calls the reader '
         'and the calculator, and then, inside one transaction, saves the records, runs the saved check and '
         'saves the operation. The sheet is saved with a record for each meaning the Episode stated as known '
         'with at least one witness that could be authenticated (a meaning stated unknown or conflicting, or '
         'whose witnesses could not be read, gets none). The store reads a sheet back by checking it again, '
         'and project_cells hands up only the cells asked for, each with how it was read and what it was '
         'said to mean and no picture.\n'
         'What the pieces share. The arithmetic, the parse of a literal and the facts that decide the flags '
         'and the one point live in the validation module: the reader calls its parse and ratio functions, '
         'and the calculator and the saved check call the same facts function (the code says the facts are '
         "shared 'so they cannot disagree about selected completeness, linked source conflict or dedup "
         "aliases'). So what is built when a sheet is made is what is checked when it is read.\n"
         'Where the path ends. A grader takes only reported_ratio, difference_from_reference and '
         'log_reported_ratio, as a signal ratio, a signal difference and a log signal ratio of the '
         'protein-signal assay type; the four cells that wait for models have no route. The sheet carries no '
         'credit and no replicate count (both are null).\n'
         'When this path is the right one: a ratio or percentage is all that was printed. Where a paper '
         'prints values with a spread and a count, a calculator that takes those is the right one; here the '
         "uncertainty is reported as 'unknown' with the evaluation "
         "'numeric_uncertainty_reader_unimplemented', and an unimplemented capability is not a finding that "
         'the paper lacks the information.\n'
         'Fixed numbers: the 100 of a percentage and the 1 of the difference are the definitions of the '
         "cells. The parse of a literal gives up (reason 'numerical_model_range') when its digits would pass "
         "Python's integer-to-text limit (4300 where the interpreter has none set), and the natural "
         'logarithm is worked with 50 digits beyond the size of the fraction; both only keep the arithmetic '
         'exact and finite. No decision of an Episode turns on any of them.',
 'shows': 'from function_library.literature.experimental_activity_evidence_literature_ratio_source_inputs '
          'import read_relative_signal_source_inputs\n'
          'from '
          'function_library.literature.experimental_activity_evidence_literature_ratio_source_calculations '
          'import populate_relative_signal_from_source\n'
          'from '
          'function_library.literature.experimental_activity_evidence_literature_ratio_source_validation '
          'import validate_relative_signal_saved\n'
          'xml = b\'<article><body><sec id="s1"><p>Foo signal: D12A gave 45% (D12A) of wild-type '
          "signal.</p></sec></body></article>'\n"
          "quote = b'45% (D12A) of wild-type'\n"
          'start = xml.index(quote)\n'
          "witness = {'kind': 'text', 'source_ref': 'src_paper', 'representation': 'original', 'start': "
          "start, 'end': start + len(quote), 'quote': quote.decode()}\n"
          "unknown = {'status': 'unknown', 'value': None, 'witnesses': []}\n"
          "fields = ('subject', 'variant', 'reference', 'organism', 'genotype', 'construct_variant', "
          "'construct_reference', 'preparation_variant', 'preparation_reference', 'experiment', 'condition', "
          "'endpoint', 'normalization', 'signal_kind', 'reference_role', 'arrangement', 'signal_use')\n"
          "selection = {'version': 'relative_signal_source_selection', 'source_ref': 'src_paper', "
          "'comparison': {name: dict(unknown) for name in fields},\n"
          "    'representations': [{'representation_id': 'r1', 'kind': 'jats_percent',\n"
          "        'selection': {'source_ref': 'src_paper', 'section_id': 's1', 'paragraph_index': 0, "
          "'expected_subject': 'Foo', 'variant': 'D12A', 'reference_literal': 'wild-type'},\n"
          "        'comparison_relation': {'value': 'supported', 'witnesses': [witness]},\n"
          "        'physical_measurement': dict(unknown), 'reference_measurement': dict(unknown)}]}\n"
          'extraction = read_relative_signal_source_inputs(selection, read_source=lambda ref, '
          "representation: {'artifact_ref': 'artifact_' + 'a' * 64, 'content': xml},\n"
          "    read_view=lambda ref: None, evidence_origin='synthetic_fixture')\n"
          'sheet = populate_relative_signal_from_source(extraction)\n'
          "flags = ('selected_roster_resolved', 'point_candidate_set_complete', 'known_source_conflict')\n"
          "outcome = {'status': 'completed', 'operation_ref': 'operation_x', 'record_refs': ['source_x'], "
          "'changed_record_refs': [], 'feedback': None,\n"
          "    'result': {'sheet_ref': 'source_x', 'cells': sheet['cells'], **{key: sheet[key] for key in "
          'flags}}}\n'
          'validate_relative_signal_saved(selection, extraction, sheet, outcome)\n'
          "cells = sheet['cells']\n"
          "print(cells['reported_ratio']['value'], cells['difference_from_reference']['value'], "
          "cells['source_signed_index']['unavailable_reason'])",
 'runs': 'python',
 'seen_in': (('literature/experimental_activity_evidence_literature_ratio_source_inputs.py',
              'relative_signal_source_arguments_schema and validate_relative_signal_source_selection are '
              'step 1; read_relative_signal_source_inputs is step 2, which takes the request and two '
              'callbacks'),
             ('literature/experimental_activity_evidence_literature_ratio_source_calculations.py',
              'step 3: populate_relative_signal_from_source takes the checked extraction alone; '
              '_component_facts gives each cell its value, candidates, domains, status and reason'),
             ('literature/experimental_activity_evidence_literature_ratio_source_validation.py',
              'step 4, and the shared arithmetic: _operand and _ratio_reading (through _literal and '
              '_ratio_semantics) are what the reader calls; _facts is what the calculator and '
              'validate_relative_signal_saved both call'),
             ('literature/experimental_activity_evidence_literature_ratio_source_storage.py',
              'step 5: populate calls the saved check before it leaves its transaction, read calls it again, '
              'project_cells and ratio_source_cells_schema give the rows handed up'),
             ('literature/experimental_activity_evidence_literature_assay_grading_inputs.py',
              'EFFECT_ROUTES: which three of the seven cells a grader may take, and as which assay type'),
             ('literature/literature_task_families.py',
              "the row 'literature_ratio_source_cells' pairs this store with the commission field that names "
              'the components asked for and with the instruction shown when the reader is offered'),
             ('literature/literature_ratio_source_prompt.py',
              'the instruction the Episode is shown for this family: what to establish before interpreting a '
              'ratio, and what this route does not do')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_ratio_source_inputs/relative_signal_source_arguments_schema/a_printed_figure_value_is_typed_by_the_episode_as_a_quote_of_a_region_of_its_own_view.py',
               "step 1 in full: the form, its meanings with witnesses, and a figure's printed number typed "
               "as the quote of a region of the Episode's own view"),
              ('literature/lessons/evolutionary_history_evidence_literature_ratio_source_inputs/read_relative_signal_source_inputs/a_printed_figure_value_is_read_from_the_episodes_own_view_by_authenticating_the_region_and_parsing_the_literal.py',
               'step 2 in full: what the reader authenticates of the view and the region, how it parses the '
               'literal, and what it never certifies'),
              ('literature/lessons/evolutionary_history_evidence_literature_ratio_calculations/populate_relative_signal/a_printed_relative_signal_is_a_ratio_only_as_an_exact_point_and_its_readings_give_one_value_only_when_all_agree.py',
               'step 3 in full: when a reading counts as an exact point, why ratio, difference and log are '
               'one contribution, and why four cells stay empty'),
              ('literature/lessons/experimental_activity_evidence_literature_kinetic_validation/validate_saved_kinetic/how_far_the_check_of_a_saved_sheet_derives_again_associations_only_or_every_value_rebuilt_from_saved_text.py',
               'step 4 in full: how the saved check rebuilds each value with the very arithmetic the reader '
               'and the calculator use, and what it leaves to the store'),
              ('literature/lessons/experimental_activity_evidence_literature_ratio_source_storage/LiteratureRatioSourceRepository/this_copy_of_the_store_keeps_its_own_custody_and_takes_only_views_the_episode_itself_made.py',
               'step 5 in full: how this copy of the store keeps its own custody, replays a key and takes '
               'only an image view the Episode itself made'),
              ('literature/lessons/evolutionary_history_evidence_literature_assay_grading_inputs/read_assay_grading_inputs/a_held_cell_or_printed_number_enters_the_common_sheet_as_one_operand_routed_by_its_quantity_keeping_its_limits_origin_and_measurements.py',
               "where the path ends: how the grader's input reader takes a saved cell as one operand, routed "
               'by its family to the one kind of experiment and the quantity kinds it may be graded as'))}
