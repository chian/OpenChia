LESSON = {'topic': 'One request that can be made in several ways is one closed choice: each mode admits exactly the '
          'fields it needs, a field of another mode is refused, and a reference must be of the kind its '
          'place says',
 'use_when': 'one request can start from different places or work in different ways (run a program on new '
             'input, work out more from a result saved earlier, only read back what is stored; a recipe that '
             'may be one of several methods; a report that may be one of several formats) and the request '
             'must say by its form which way it is, never be half filled, and never be readable as another '
             'way',
 'files': ('task.py',),
 'says': 'Make the request (here the arguments of a tool an Episode calls in its go) one closed choice keyed '
         'by a mode. Each mode admits exactly the fields it needs; a field that belongs to another mode is '
         'refused, not ignored, and nothing a mode needs is filled in by a default. After the shape, code '
         'checks what the shape cannot say across fields, chiefly that a reference is of the kind its place '
         'names. Every check here gives back a detached copy of what it accepted and raises a ValueError '
         'with a code when it refuses; nothing is repaired, read or run.\n'
         '\n'
         'How the modes are cut, as the result forms do it. What every mode carries is the selection, the '
         'page of what is to come back. What differs is where the work starts and what is to be worked out. '
         'run_native starts from an input file, calculate_saved from the reference of a result stored '
         "earlier (a stored result is always named by a Source reference, while a new run's input may be "
         'named by an artifact or a Source), and both carry what is to be worked out (the conservation '
         "form's population_request, which rows and columns; the tree form's pair_requests, which pairs of "
         "nodes of which tree). read_stored carries only the stored result's reference and the selection: "
         'nothing is worked out, so the part that says what to work out is not admitted.\n'
         '\n'
         'What the shape cannot say, code checks. The reference field of an input accepts either form of '
         'reference, so in run_native the function requires the reference to be of the namespace the request '
         'names (source_ followed by 24 to 64 lowercase hex characters for a Source, artifact_ followed by '
         '64 for an artifact); an artifact reference sent as a Source is refused as input_namespace_conflict '
         'instead of being looked up in the wrong place. The tree form also checks its selection names each '
         'tree role once. The fluorescence selector checks its page (requests without repeats, a limit of at '
         'least 1) and the names of the definition lists to come back, and, when the job is given, that a '
         "fresh selector asks only for cells the job's definitions and parameters expand to. A reference is "
         'checked for its form and kind only: these forms never look up or authenticate the File or Source '
         "it names (the conservation and tree modules say so in their docstrings). A recalculation's "
         'requests are checked neither against a job, since there is none, nor against the parameters the '
         'selector carries.\n'
         '\n'
         'Three ways the closure is built, each for a circumstance:\n'
         '1. Modes as a schema choice of closed records (the conservation and tree forms). The arguments are '
         'a oneOf of three records, each with every field required, no other field allowed and the mode a '
         'single const; a field of another mode is simply absent, and writing it is refused by the schema '
         '(protein_conservation_arguments_invalid). The module hands the same schema out as '
         "conservation_result_schema('Arguments') (phylogeny_result_schema('Arguments') for the tree form), "
         'and the check builds its schema by that same call, so the schema handed out is the very one the '
         "arguments are checked against. The two forms are near copies; the tree form's run_native also "
         'takes an input_mode (an alignment supplied, or one made first by the alignment program) and '
         'accepts fasta or aligned_fasta where the conservation form accepts fasta only. The request does '
         "not tie the input mode to the file's format; the record of the run ties it to its fields "
         '(validate_phylogeny_context: a supplied alignment has no alignment settings and no alignment run, '
         'and its alignment file is the input file). Want this where the request is written from a schema '
         'shown to the one who writes it and the modes have different fields.\n'
         '2. One record whose keys are the same in every mode, with the fields a mode does not use written '
         'as null (the fluorescence selector). A native_result selector must have saved_sheet_file and '
         'parameters null; a saved_sheet_recalculation selector must fill both, a file whose format is the '
         "saved sheet's own and four closed lists of parameters without repeats, each control named once. In "
         'that mode there is no job to say which cells exist, so the selector carries the same four lists of '
         'parameters a job carries (native_fluorescence_contracts). There are two modes and no read-only '
         'one. The mode does not stop at the request: the plan check and the result check further down the '
         "same file require the plan's and the result's mode to be the selector's, the plan's retained sheet "
         "to be the selector's saved file, and a recalculation's result to say native_binding false, no "
         'original events acquired, a native outcome of not_applicable, and that saved sheet as its only '
         'input. The same keyed-null shape closes one cell request '
         '(fluorescence_event_contracts._cell_request: its kind decides which identities must be given and '
         'every other identity must be null, and only a fraction takes a denominator) and the cytokine log '
         'locator of the report form (marker_occurrence is required for marker_percent and must be null for '
         'the two counts). Want this where a record is carried whole from request to plan to result and '
         "compared there, and should state outright that a mode's part is empty.\n"
         "3. The choice sits inside one part and decides that part's closed shape (the preparation request "
         'and the report declaration). The rest of the request is the same for every kind; recipe.method '
         "decides the exact names of the recipe's parameters (the scaling method one policy with one allowed "
         'value; the compensation method five, among them axes that tie each label of the matrix once to one '
         "channel of the input), and a report's profile decides each field's locator shape and the one kind "
         'of worked-out component a number found there may be compared with. Want this where only one part '
         'of the request varies with its kind.\n'
         '\n'
         'Fixed numbers: the lengths of the reference forms (24 to 64 hex characters for a Source, 64 for an '
         'artifact digest) are the identifier forms these modules accept, and the page limit of at least 1 '
         'is the smallest page; they name things and bound a page, and no decision of an Episode turns on '
         'them.',
 'shows': 'from function_library.forms import protein_conservation_result_contracts as cons\n'
          'from function_library.forms import fluorescence_result_contracts as fluo\n'
          "selection = {'version': cons.SELECTION_VERSION,\n"
          "             'native_rows': {'row_indices': None, 'offset': 0, 'limit': 2},\n"
          "             'sites': {'columns_0based': None, 'offset': 0, 'limit': 5}}\n"
          "scope = {'kind': 'all_output_rows_and_columns', 'label': 'all', 'completeness': 'complete'}\n"
          "saved = 'source_' + 'a' * 24\n"
          "again = {'mode': 'calculate_saved', 'result_ref': saved, 'population_request': scope, "
          "'selection': selection}\n"
          "print(cons.validate_conservation_arguments(again)['mode'])\n"
          "read = {'mode': 'read_stored', 'result_ref': saved, 'selection': selection}\n"
          "fresh = {'mode': 'run_native', 'population_request': scope, 'selection': selection,\n"
          "         'input': {'namespace': 'source', 'reference': 'artifact_' + 'a' * 64, 'format': "
          "'fasta'}}\n"
          'for wrong in (dict(read, population_request=scope), fresh):\n'
          '    try:\n'
          '        cons.validate_conservation_arguments(wrong)\n'
          '    except ValueError as error:\n'
          '        print(error)\n'
          "native = {'version': fluo.SELECTOR_VERSION, 'mode': 'native_result',\n"
          "          'selection': {'requests': [], 'offset': 0, 'limit': 5}, 'context_fields': [],\n"
          "          'saved_sheet_file': None, 'parameters': None}\n"
          "print(fluo.validate_fluorescence_selector(native)['mode'])\n"
          "for wrong in (dict(native, parameters={}), dict(native, mode='saved_sheet_recalculation')):\n"
          '    try:\n'
          '        fluo.validate_fluorescence_selector(wrong)\n'
          '    except ValueError as error:\n'
          '        print(error)\n',
 'runs': 'python',
 'seen_in': (('forms/protein_conservation_result_contracts.py',
              "_definitions builds 'arguments' as a oneOf of three closed records and 'InputSelection' whose "
              'reference accepts either form; validate_conservation_arguments then checks the reference '
              'against its namespace; TOOL names the tool whose arguments these are'),
             ('forms/protein_phylogeny_result_contracts.py',
              'the same three modes with pair_requests for what is worked out and input_mode in run_native; '
              'validate_phylogeny_arguments also checks the selection (each tree role once); '
              'validate_phylogeny_context ties the recorded input_mode to the alignment fields it allows; '
              'the arguments carry no settings of the programs, which are recorded in the context and '
              'checked there (validate_iqtree_parameters, validate_muscle_alignment_parameters)'),
             ('forms/fluorescence_result_contracts.py',
              "validate_fluorescence_selector: one record, the unused mode's fields null; with a job, a "
              "fresh selector's cells must be among the job's; the plan and result checks below require the "
              'same mode throughout; cell_request_schema writes the keyed-null shape of a cell request as a '
              'schema'),
             ('forms/fluorescence_event_contracts.py',
              "_cell_request: a request's kind decides which identities are given and every other must be "
              'null; _expected_requests expands a job into the cells a fresh selector may ask for'),
             ('forms/native_fluorescence_contracts.py',
              'validate_fluorescence_job gives the definitions and parameters a fresh selector is checked '
              "against; a job's parameters are the same four lists a recalculation's selector carries "
              'itself'),
             ('forms/fluorescence_preparation_contracts.py',
              '_request: recipe.method chooses the exact parameter names, one policy for scaling and five '
              'for compensation; validate_preparation_request is the check that runs it'),
             ('forms/fluorescence_native_report_contracts.py',
              "_locator and _metric_link: the report's profile chooses each field's locator shape and the "
              'one kind of component it may be compared with; validate_report_input applies them to every '
              'field')),
 'leads_to': (('forms/lessons/bvbrc_data_schema/schema/one_description_gives_the_schema_a_model_fills_and_the_validator_cut_to_what_is_asked.py',
               'how the schema of the arguments is cut from one table of closed definitions and why types '
               'are checked exactly'),
              ('forms/lessons/protein_conservation_result_contracts/validate_conservation_selection/a_part_says_how_it_stands_to_the_whole_and_claims_the_whole_only_on_evidence_in_the_same_record.py',
               'the selection every mode carries'),
              ('forms/lessons/fluorescence_preparation_contracts/validate_preparation_request/a_derived_measurement_set_is_requested_by_its_parent_position_and_a_closed_recipe_and_checked_for_lineage_never_for_its_result.py',
               'the parameters of each preparation method in full'),
              ('forms/lessons/fluorescence_native_report_contracts/validate_report_input/a_number_of_an_outside_printout_is_declared_by_its_place_and_tied_to_the_one_meaning_its_format_gives_that_place.py',
               "each report format's locator and the component it may be tied to, in full"))}
