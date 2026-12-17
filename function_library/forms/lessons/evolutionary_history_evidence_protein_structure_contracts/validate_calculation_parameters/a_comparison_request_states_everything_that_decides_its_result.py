LESSON = {'topic': 'A comparison request states everything that decides its result: which items pair with which, and '
          'what is done with the pairs down to every tolerance; a kept pairing is trusted only once rebuilt '
          'from its raw result, and the result is named by a digest of its inputs and parameters',
 'use_when': 'an Episode commissions a numerical comparison of two things position by position (superposing '
             'two structures, measuring distances between paired sites) that code runs later on stored '
             'files, and the same request must always give the same named result, a changed setting must '
             'give a result of another name, and the pairing used must be traceable to what produced it',
 'files': ('task.py', 'messages/final_to_parent.py'),
 'with': ('validate_correspondence_input',
          'validate_declared_transform_record',
          'validate_alignment_descriptor',
          'validate_alignment_snapshot',
          'validate_explicit_residue_map_document',
          'validate_correspondence',
          'validate_protein_structure_components'),
 'says': 'A request to compare two structures holds, beside the two selections, two parts that between them '
         'decide every number of the result, and each is a closed form checked on its own: the '
         'correspondence (CorrespondenceInput, checked by validate_correspondence_input), which says which '
         'residue of one side pairs with which of the other; and the parameters (CalculationParameters, '
         'checked by validate_calculation_parameters), which say what is done with the pairs. Nothing that '
         'changes a number is left to a default inside the calculation. Because of that the result can be '
         "named by what made it: calculation_id is 'protein_structure_calculation_' plus the digest of "
         'input_numerical_sha256 and the parameters, and validate_protein_structure_components refuses a '
         'components record whose id is not that digest (conflicting_identity). The same inputs and '
         'parameters always give the same name; a changed mode, selection or tolerance gives another, so a '
         'result can never be mistaken for one made another way. The comparison sheet keeps both parts as '
         'they were asked (input_identities.correspondence and native_request), and its scientific_mode must '
         "be the request's mode.\n"
         'What the parameters state. The mode is fit_then_evaluate_ca (fit a rigid transform on one set of '
         'pairs, then measure another set) or evaluate_declared_transform_ca (measure with a transform that '
         "is supplied or received from a saved sheet's fit). A fit selection is present exactly in the first "
         'mode and a declared transform exactly in the second; a request where they do not fit the mode is '
         'refused (invalid_schema), not quietly corrected. The fit and the evaluation selections are each '
         'all mapped pairs or an explicit, non-empty list of pairs named by correspondence id or by one '
         "side's sequence position, none twice (duplicate_selection). missing_coordinate_policy is "
         'require_all or use_available; what is left out is recorded as an excluded request with its reason '
         '(policy_requires_all among the reasons, available_subset_used among the qualifications). An '
         'optional distance threshold, not negative, marks each site above_threshold or not, and the closed '
         'list of qualifications says a threshold is descriptive. All seven numerical tolerances are fields '
         'of the request: relative and absolute for the singular values, one for the geometry, one each for '
         "the rotation's orthogonality and determinant, absolute and relative for the round-off of the sum "
         'of squares; none may be negative. The coordinate sets to hand back are named, each with its side, '
         'its members (the whole selected chain or a non-empty list of distinct positions), its atom scope '
         'and its frame; only the moving side may be asked for in the fixed frame. The form fixes no value '
         "for any tolerance or threshold: they are the request's own, which is why they can sit in the "
         'name.\n'
         'A declared transform fixes its direction (moving to fixed) and its convention (row vectors, y = xR '
         '+ t), carries its own fixed and moving selections, and is either supplied or received_fitted; the '
         "received_from part (the saved sheet's descriptor, the components file, the calculation id it was "
         'fitted in) is there exactly when it was received (invalid_transform otherwise). Since every '
         'validator here checks each record nested in what it is given, validate_calculation_parameters '
         'checks the declared transform inside it as validate_declared_transform_record would. A transform '
         'result is usable only in the states identifiable_fit and supplied, which is exactly when its '
         'rotation and translation are present; a fit that is not unique has its own state, nonunique_fit.\n'
         'What the correspondence states. It is one of two kinds, and the request says which. A retained '
         'alignment names an alignment run and graded earlier by its descriptor (its native result file and '
         "grading file, local or global mode, the explicit retained traceback, the producer's first optimal "
         'alignment, the number of optimal alternatives recorded as not known), the sequence descriptor of '
         'each side, and the orientation (fixed is the query, or fixed is the reference); '
         "validate_correspondence_input refuses it (alignment_operand_mismatch) when the alignment's query "
         'and reference are not those two sequences in that orientation. An explicit map names only the file '
         'identity of a residue-map document, which must be in the protein_residue_map format '
         '(unsupported_format); the document (validate_explicit_residue_map_document) declares a collinear '
         'order, a fixed and a moving selection, and rows of one fixed and one moving position key, each key '
         "at most once on its side (map_not_injective) and inside its side's selection. The order itself is "
         'checked on the correspondence built from either kind (validate_correspondence): the mapped '
         'positions of each side must strictly increase (map_not_injective if one repeats, map_not_collinear '
         "if the order breaks), each row's relationship (identical, substituted, a gap on one side) must be "
         "the one its two symbols give, a row is never a gap on both sides, row ids are 'column_' or 'map_' "
         "and the row's ordinal by origin, and the positions of a side that have no partner are listed with "
         'why (outside the alignment, unmapped by the map, against a gap in the other sequence, no '
         'alignment), each listed one agreeing with the rows; the code does not check that the list is '
         'complete. In the same way as for the parameters, validate_correspondence_input checks the records '
         "nested in a retained alignment: the descriptor's native file must be biopython_pairwise_json and "
         "its grading file a tool grading artifact, and each sequence descriptor's selection must be of its "
         'own structure file and its sequence file as long as its sequence (unsupported_format, '
         'sequence_artifact_mismatch).\n'
         'The forms say what a pairing is not, in closed words rather than prose: an aligned native result '
         'carries, in a fixed order, that a pairwise alignment is not a database significance test and that '
         'one alignment is not an orthology or function assignment; and the closed list of qualifications a '
         'correspondence may carry holds that a declared correspondence is not proof of homology and that '
         'alternative correspondences were not enumerated. A reader of the result is told by the record '
         'itself how far the pairing can be taken.\n'
         'A kept alignment is not taken as written. Wherever a record holding its snapshot (descriptor, '
         'native result, pairwise sheet) is validated, the pairwise sheet is rebuilt from the native result '
         'with the pairwise grader of the same kind of evidence and must equal the kept one with types '
         'exact; its status must be complete or no_alignment, and an aligned result must have its geometry '
         "(invalid_traceback otherwise); the native mode must be the descriptor's "
         '(alignment_operand_mismatch). So the residue pairs, counts and intervals used are what the kept '
         'raw result gives, and a sheet changed after the fact is refused rather than used. A correspondence '
         'of the retained-alignment kind whose population is available must carry that snapshot.\n'
         'The two parts differ in one way, a limit of this binding and not a rule to copy. The parameters '
         "fix no number: every tolerance is the request's. The alignment's native form fixes its scoring: it "
         'admits only an alignment of protein made with the matrix BLOSUM62, gap open -10.0 and gap extend '
         '-0.5, which are the defaults of the pairwise aligner of calculations/sequence_ops.py (align_pair); '
         'that aligner takes other gap scores, and an alignment made with them is refused by the schema here '
         'rather than used; a designer who lets an Episode choose the gap scores widens these values to what '
         'the aligner records. Both parts are recorded either way: the scoring settings travel inside the '
         'native result, so the kept pairing still says how it was made.\n'
         "Every refusal is a ValueError with one code of the module's closed list, the same words a recorded "
         'issue uses. The validators open no file and run no aligner or fit. That the stored things a '
         'request names are spent only for a use they allow and for the selection they were made for (a '
         'sequence descriptor allowing structure_correspondence, a saved sheet allowing use_transform) is '
         "checked one level up, by the request's own validator; and each part decides which stored files the "
         "run is given: the map file, or the alignment's native and grading files with each side's sequence "
         "and residue map, and a received transform's components and sheet files.\n"
         'When to build a request this way: when a result is commissioned by one Episode, computed later by '
         'code elsewhere and read by others, perhaps recalculated from a saved sheet with other parameters. '
         'Make every setting that changes a number a field of the request; make the pairing an explicit '
         'choice between kinds, each traceable to its source; refuse a combination that does not fit the '
         'mode; and name the result by the digest of what made it, so that two results with the same name '
         'are the same calculation.',
 'shows': 'from function_library.forms.evolutionary_history_evidence_protein_structure_contracts import (\n'
          '    validate_calculation_parameters, validate_correspondence_input)\n'
          'from function_library.forms.evolutionary_history_evidence_execution_contracts import digest\n'
          '\n'
          "tolerances = {'svd_relative_tolerance': 1e-9, 'svd_absolute_tolerance_A2': 1e-12, "
          "'geometry_absolute_tolerance_A': 1e-6,\n"
          "              'rotation_orthogonality_tolerance': 1e-9, 'rotation_determinant_tolerance': 1e-9,\n"
          "              'sse_roundoff_absolute_tolerance_A2': 1e-9, 'sse_roundoff_relative_tolerance': "
          '1e-9}\n'
          "pairs = {'kind': 'all_mapped_pairs'}\n"
          "parameters = {'version': 'protein_structure_calculation_parameters', 'mode': "
          "'fit_then_evaluate_ca',\n"
          "              'fit_selection': pairs, 'evaluation_selection': pairs, 'missing_coordinate_policy': "
          "'require_all',\n"
          "              'declared_transform': None, 'distance_threshold_A': None, 'numerical': tolerances, "
          "'coordinate_sets': []}\n"
          "print(validate_calculation_parameters(parameters)['mode'])\n"
          'def refused(check, value):\n'
          '    try:\n'
          '        check(value)\n'
          '    except ValueError as error:\n'
          '        return str(error)\n'
          "print(refused(validate_calculation_parameters, {**parameters, 'mode': "
          "'evaluate_declared_transform_ca'}))\n"
          "inputs = 'a' * 64\n"
          'def calculation_id(p):\n'
          "    return 'protein_structure_calculation_' + digest({'input_numerical_sha256': inputs, "
          "'parameters': p})\n"
          "looser = {**parameters, 'numerical': {**tolerances, 'geometry_absolute_tolerance_A': 1e-3}}\n"
          'print(calculation_id(parameters) == calculation_id(dict(parameters)), calculation_id(parameters) '
          '== calculation_id(looser))\n'
          "d = 'b' * 64\n"
          "residue_map = {'artifact_ref': 'artifact_' + d, 'sha256': d, 'byte_length': 10, 'format': "
          "'protein_residue_map'}\n"
          "print(validate_correspondence_input({'kind': 'explicit_map', 'map_file': residue_map})['kind'])\n"
          "print(refused(validate_correspondence_input, {'kind': 'explicit_map', 'map_file': {**residue_map, "
          "'format': 'text'}}))\n",
 'runs': 'python',
 'seen_in': (('forms/evolutionary_history_evidence_protein_structure_contracts.py',
              'validate_calculation_parameters and _check_parameters: the mode decides which of '
              'fit_selection and declared_transform is present, no tolerance may be negative, only the '
              'moving side is asked for in the fixed frame; validate_correspondence_input: the two kinds, '
              "the map's format, the alignment's operands against the sequence descriptors in the stated "
              'orientation; _check_snapshot: the kept pairwise sheet rebuilt and compared; '
              '_check_components: the calculation id recomputed from the digest of the inputs and the '
              "parameters; _check_sheet: the sheet's mode is the request's"),
             ('forms/structural_homology_evidence_protein_structure_contracts.py',
              "the same code; its _check_snapshot rebuilds with the structural homology evidence's own copy "
              'of the pairwise grader'),
             ('forms/native_protein_structure_contracts.py',
              'CompareRequest holds the two parts; validate_protein_structure_request checks that a declared '
              "transform's selections are the request's and a received sheet allows use_transform, and that "
              "each sequence descriptor of a retained alignment was made for that side's selection and "
              'allows structure_correspondence; required_input_files turns each part into the files the run '
              "is given; protein_structure_execution_schema narrows the parameters' mode to the one a "
              'commissioned binding allows'),
             ('grading/evolutionary_history_evidence_biopython_pairwise_grader.py',
              "build_biopython_pairwise_sheet is what a kept alignment's sheet is rebuilt with"),
             ('calculations/sequence_ops.py',
              'align_pair: the pairwise aligner whose protein defaults (BLOSUM62, -10.0, -0.5) are the only '
              "scoring the alignment's native form admits; it records its matrix and gap scores in the "
              "native result, and writes the two limitations the form fixes, in the form's order"),
             ('readers/protein_structure_result_views.py',
              'a selected return carries the calculation id and the components file it came from; a fragment '
              'holding calculation parameters has them validated whole; the result selector may carry '
              'parameters beside a saved sheet')),
 'leads_to': (('forms/lessons/evolutionary_history_evidence_protein_structure_contracts/validate_structure_sequence_descriptor/a_stored_artifact_crosses_as_a_descriptor_of_what_it_may_be_used_for.py',
               'how the two parts are checked against the selections and against the uses the stored files '
               'allow'),
              ('forms/lessons/native_hmmer_contracts/validate_native_hmmer_job/a_job_for_an_outside_program_is_closed_on_every_side_and_its_files_follow_a_table_by_program_and_mode.py',
               'the files each part makes the run read, and no others'),
              ('grading/lessons/evolutionary_history_evidence_biopython_pairwise_grader/grade_biopython_pairwise/every_aligner_graded_through_one_common_correspondence_sheet.py',
               "the grader a kept alignment's sheet is rebuilt with, and what that sheet measures"),
              ('calculations/lessons/hmmer_model_calculations/validate_hmmer_probability_cell/a_saved_cell_is_accepted_only_if_rebuilding_it_from_its_own_source_gives_exactly_the_saved_cell.py',
               'the same rule, a kept reading trusted only if rebuilt from its source, in another '
               'calculation'),
              ('forms/lessons/sequence_homology_evidence_blast_utility_contracts/validate_blast_utility_record/shape_first_then_the_record_checked_against_itself.py',
               "the chain of records the request's result is kept in, and the components named by the "
               'digest'),
              ('forms/lessons/evolutionary_history_evidence_execution_contracts/canonical/one_canonical_text_names_a_value_binds_a_record_to_what_it_came_from_and_equality_is_exact_about_types.py',
               'the canonical text and digest the calculation id is made from'))}
