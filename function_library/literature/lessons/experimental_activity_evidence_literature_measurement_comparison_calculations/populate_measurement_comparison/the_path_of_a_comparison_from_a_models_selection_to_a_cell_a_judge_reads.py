LESSON = {'topic': "The path of a comparison of two published estimates, from the model's selection of where they are "
          'to the saved cell a judge reads: the model points, code reads, converts, calculates, checks, '
          'saves once and hands up only the cells asked for',
 'use_when': 'building the chain that lets a model read papers and still hand a later judge numbers worked '
             'out by code: comparing two published values of one kind of quantity from different papers or '
             'protocols, where an identical unit does not mean an identical quantity, where the numbers may '
             "share error, and where what crosses to the parent is the requested cells and not the child's "
             'whole sheet',
 'files': ('task.py', 'messages/final_to_parent.py'),
 'says': 'Point: the comparison family is a path of six steps, and the model takes part only in the first. '
         'No step lets a number come from the model, so every value in a returned cell can be traced to '
         'bytes of a source and to exact arithmetic on them. The lessons of the single steps say how each is '
         'built; this one says how they meet.\n'
         '1. The model fills the request (literature_measurement_comparison_population). It holds the '
         'selection and, beside it, the windows of surrounding text the caller wants returned for each of '
         'the five roles, for the molecule and for the functional assertion. The selection says where each '
         'estimate sits (a quote and the character span of the numeral, the row and quantity labels, a '
         'unit), what each means as a value of a closed list with its quotes, the fourteen relationships '
         "between the two compared estimates, the common unit and each side's conversion to it, an optional "
         'common model and optical model, the covariance documents named by source, and the cells wanted. '
         "The family's own instruction for the model (literature_measurement_comparison_prompt) is bound to "
         'this family in literature_task_families, with the assignment key '
         'requested_measurement_comparison_components and the operation name '
         'literature.measurement_comparison.populate; it is shown with seventeen questions that each have a '
         'fixed vocabulary: the fourteen relationships and three more (the optical estimate scale '
         "applicability, the optical scenario, and a quantity's estimator scale).\n"
         '2. read_measurement_comparison_inputs reads each number, unit, conversion coefficient and '
         "covariance document from the source's own bytes at the places the selection names, and keeps what "
         'cannot be used as a point with its reason.\n'
         '3. compile_measurement_comparison_inputs keeps the one selection, replaces each retained quantity '
         '(its selection, number, witnesses and reported spread) with its value alone, and keeps the '
         'conversions, relationships, covariance blocks and source artifacts, with two keys: the '
         "assertion's, and a contribution key made from the assertion and the sorted owner keys of the left "
         'and right estimates, so the same two printed measurements under one assertion are one contribution '
         'wherever they were selected.\n'
         '4. populate_measurement_comparison fills one cell for each of 26 components, empty with named '
         'reasons wherever what it rests on is not established, and returns the requested ones. A value that '
         'is not finite as a float, or that would round to zero while its exact value is not zero, leaves '
         'its cell unavailable with the reason numerical_model_range.\n'
         '5. validate_measurement_comparison_sheet, called with the inputs, calculates again and requires '
         'the sheet to equal the result, before anything is saved.\n'
         '6. The store saves the extraction, the inputs, the sheet and the returned rows once, in one '
         'transaction, and later hands up only the rows asked for. Reading a saved sheet checks its parts '
         "against one another and does not read a source's bytes again or calculate again.\n"
         "Where the bytes of a source are checked: the store's read_source compares each artifact with its "
         'content address before the reader sees it, and the reader compares the bytes again with the '
         "artifact it was told they belong to (comparison_source_artifact_mismatch) when that artifact's id "
         'is a sha256 digest. The cells the request asks for must equal the roster in the assignment the '
         'Episode was given (measurement_comparison_assignment_request_roster_mismatch).\n'
         "What the family's own instruction states (an identical unit does not establish an identical "
         'estimand; an assumed coefficient is never divided by silently; a different identifier or row is '
         'not evidence of independence) is what the split follows: what the numbers mean, and what relates '
         'the two estimates, are values the model chooses from closed lists with quotes, and everything '
         'numeric is code on exact fractions. A missing fact empties exactly the cells that need it and does '
         'not stop the rest.\n'
         "This copy and the other kind of evidence's copy: the reader and the calculator are the same code "
         'in both (compared function by function); the calculations file of the other copy adds one '
         'function, measurement_comparison_cell_schema, the cell schema narrowed to one named component. The '
         'copies differ in the store, which here keeps its own custody (see the lesson on the store). This '
         "copy's store is the one the family registry binds.\n"
         'Fixed numbers: this path adds none; those inside a step are in the lesson of that step.',
 'seen_in': (('literature/experimental_activity_evidence_literature_measurement_comparison_inputs.py',
              'read_measurement_comparison_inputs reads (step 2), compile_measurement_comparison_inputs and '
              'validate_measurement_comparison_calculation_inputs make and check the inputs (step 3); the '
              "same code as the other copy's inputs"),
             ('literature/experimental_activity_evidence_literature_measurement_comparison_storage.py',
              'populate runs steps 2 to 5 and saves (step 6); project_cells hands up the rows'),
             ('literature/literature_task_families.py',
              "the row of literature_measurement_comparison_cells binds the family's instruction, this "
              "copy's store and the assignment key"),
             ('literature/literature_measurement_comparison_prompt.py',
              'the instruction under which the model fills the selection (step 1)'),
             ('literature/evolutionary_history_evidence_literature_measurement_comparison_calculations.py',
              'the other copy of this file, with measurement_comparison_cell_schema added'),
             ('literature/evolutionary_history_evidence_literature_measurement_comparison_inputs.py',
              'the other copy of the inputs, the same code')),
 'leads_to': [('literature/lessons/literature_assay_prompt/literature_assay_prompt/the_instruction_of_a_family_of_measurement_settles_what_each_reading_is_before_any_number_names_its_look_alikes_and_leaves_the_numbers_to_code.py',
               "step 1: how the family's instruction for the model is written, and why the comparison's "
               'seventeen questions are kept as data beside it'),
              ('literature/lessons/evolutionary_history_evidence_literature_measurement_comparison_inputs/read_measurement_comparison_inputs/a_number_is_read_from_the_exact_cell_or_record_the_model_named_and_every_meaning_is_a_listed_value_with_a_quote.py',
               'step 2 in full: the five roles, how each number is bound to the exact cell or record the '
               'model named, and what stops arithmetic without raising'),
              ('literature/lessons/evolutionary_history_evidence_literature_measurement_comparison_inputs/validate_measurement_comparison_extraction/a_saved_extraction_is_valid_when_every_value_unit_conversion_and_key_is_derived_again_from_its_own_selection.py',
               'step 3 in full: the two keys of the compiled inputs and how a saved extraction is checked '
               'again from its own selection'),
              ('literature/lessons/evolutionary_history_evidence_literature_measurement_comparison_calculations/populate_measurement_comparison/two_reports_of_one_quantity_are_put_on_one_scale_and_compared_in_steps_each_open_only_under_what_it_needs.py',
               'step 4 in full: the 26 cells of the comparison and what each must have established before it '
               'is filled'),
              ('literature/lessons/evolutionary_history_evidence_literature_measurement_comparison_calculations/validate_measurement_comparison_sheet/a_saved_comparison_sheet_is_valid_when_it_matches_its_schema_and_equals_what_its_inputs_produce.py',
               'step 5 in full: what the check of a saved sheet confirms alone and what it confirms only '
               'when given the inputs'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_storage/LiteratureRateRepository/a_saved_sheet_is_taken_again_on_a_replay_and_on_a_read_by_checks_each_family_chose_how_deep_to_make.py',
               'step 6: what makes a second call the same work for the comparison store, and how deep its '
               'read of a saved sheet goes')]}
