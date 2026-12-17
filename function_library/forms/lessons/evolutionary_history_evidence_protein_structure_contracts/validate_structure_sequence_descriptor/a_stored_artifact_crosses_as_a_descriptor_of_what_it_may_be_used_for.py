LESSON = {'topic': 'A stored file crosses between Episodes as a descriptor naming its files, what it was made from '
          'and the uses it allows, and a request may spend it only for a listed use and only on what it was '
          'made from',
 'use_when': 'earlier work leaves something in storage (a sequence taken from a structure with its residue '
             'map, a saved comparison sheet with the components of its calculation) and a later decision is '
             'to build on it by reference, without its values being passed, and a request that names it must '
             'be refused if it uses it for something it was not kept for or on a different input than the '
             'one it was made from',
 'files': ('task.py', 'messages/final_to_parent.py', 'messages/read_from_child.py'),
 'says': 'What crosses is a descriptor, not the data. A StructureSequenceDescriptor holds the custody of the '
         'sequence (a source reference), a reference reference, three file identities (the sequence text, '
         'the residue map, the structure it was taken from), the selection it was made for, its length, and '
         'allowed_uses from the closed list sequence_align, structure_correspondence. A SavedSheetDescriptor '
         'holds custody, the sheet file and the components file of its original calculation, the operation, '
         'the original mode, and allowed_uses from recalculate, select_projection, use_transform. A file '
         "identity names a file by its content: artifact_ref must be 'artifact_' followed by its sha256 "
         '(input_digest_mismatch otherwise), with its byte length and format. The uses are a closed list, '
         'not empty, without repeats.\n'
         'Checked twice, in two places, for two different things.\n'
         '1. Where a descriptor is admitted, it must agree with itself '
         "(validate_structure_sequence_descriptor, validate_saved_sheet_descriptor): the selection's file is "
         'the structure file, the sequence file is as many bytes as the sequence is long (both '
         'sequence_artifact_mismatch), and each file has the format of its place (the sequence as '
         'ascii_protein_sequence, the residue map as protein_structure_sequence, the sheet as '
         'protein_structure_comparison_sheet, the original components as protein_structure_components; '
         'unsupported_format). The same check runs on every descriptor nested inside a larger record (a '
         "correspondence, a received transform, a returned row), because the scientific module's relation "
         'check walks the whole record.\n'
         "2. Where it is spent, validate_protein_structure_request checks the request's parts against each "
         'other, and the descriptors among them against the use being made. A retained alignment builds a '
         'correspondence on a sequence descriptor of each side: that descriptor must list '
         'structure_correspondence (sequence_not_received), and its selection, copied with the role set to '
         "the side, must equal the request's selection of that side (sequence_artifact_mismatch). The role "
         "is reset on the copy, so whatever role the descriptor's selection carries does not count (an "
         "extract request's selection carries 'single', which the request validator requires): one extracted "
         'sequence may serve either side, while every other part of its selection, its structure file '
         'included, must match. Together with check 1 this means a sequence is used for correspondence only '
         'on the very structure and chain it was taken from. Any declared transform, supplied or received, '
         "must have fixed and moving selections equal to the request's (invalid_transform), and one received "
         'from a saved sheet must come from a sheet that lists use_transform (saved_sheet_not_received). The '
         'other relations the request checks are of the same kind, how its parts name each other: an inspect '
         'request names a file in one of the two structure text formats (unsupported_format), and a PDB-text '
         'file, which has no data blocks, is inspected only with the inventory of all blocks '
         '(unselected_data_block: a choice of a block is refused, not ignored); supplied metadata files are '
         'unique and each a metadata file by format; each selection carries the side it is used for, '
         "'single' for an extraction and 'fixed' and 'moving' for a comparison (conflicting_identity); and a "
         "selection that declares what its B column means points to evidence that is one of the request's "
         'supplied metadata files (metadata_join_conflict), so the evidence is among the files the run will '
         'be given. The records inside the request (file identities, selections, the correspondence, the '
         "parameters) are judged by the scientific module's own validators, which the request validator "
         'calls; it adds only how they fit together.\n'
         'Every comparison of one record with another here (a selection, a file identity), in both checks, '
         'uses the type-strict equality same (a count that became a float is a difference); and the '
         "request's closed schema already refuses a count written as a float (invalid_schema). Both checks "
         "return a copy and refuse with ValueError carrying one code from the scientific module's closed "
         'list of issue codes, so a refusal is told in the same words as a recorded issue.\n'
         'Neither check opens a file or decides who may hold one. The scientific module says it performs no '
         'authority check; the report boundary that admits recorded descriptors '
         '(_validate_protein_structure_fact_rows) calls its check strict native shape, distinct from actual '
         'receipt and operand authority; and the meaning a receiver is told for a saved sheet is that '
         'receipt of the descriptor is not receipt of the values it does not select. What makes the file '
         "identities bind is the run: required_input_files turns the descriptor's files into the run's "
         "inputs (each side's sequence and residue map; the saved sheet's sheet file and the received "
         "components file), and the bundle check holds each staged input to its identity's sha256 and byte "
         'length.\n'
         'Of the five uses, structure_correspondence and use_transform are checked where a request spends '
         'them, both in the request validator; sequence_align, recalculate and select_projection are the '
         'other uses a descriptor may grant. A designer who adds a place that spends a descriptor adds the '
         'check of its use there, as these two do.\n'
         'A receiver asks for these things back in a result selector (ProteinResultSelector): beside the '
         "projections it picks, it declares return_saved_sheet, whether the saved sheet's descriptor comes "
         'back, and sequence_allowed_uses, which of the two sequence uses (sequence_align, '
         'structure_correspondence, without repeats) a returned sequence is to allow. A receiver asks for '
         'the sheet when a later decision will build on it (recalculate it, select another projection of it, '
         'take its transform) rather than only read the values selected now, and lists '
         'structure_correspondence when the sequence is to build a correspondence for a later comparison, '
         'sequence_align when it is to be aligned.\n'
         'Use this when requests are written by an Episode and run later by code on stored files that '
         'earlier runs, often of other Episodes, produced: the parent hands on a stored result by reference '
         'with its limits, and a request that would spend it for the wrong thing or on the wrong input is '
         'refused before a run starts. Where the receiver needs the numbers themselves, they are delivered '
         "as values instead, as a projection result's values delivery does.\n"
         'Fixed values: the closed lists of uses and of formats are the form itself; no number here takes a '
         'decision from an Episode.',
 'shows': 'import copy\n'
          'from function_library.forms import evolutionary_history_evidence_protein_structure_contracts as '
          'science\n'
          'from function_library.forms import native_protein_structure_contracts as native\n'
          '\n'
          'def identity(letter, length, form):\n'
          "    return {'artifact_ref': 'artifact_' + letter * 64, 'sha256': letter * 64, 'byte_length': "
          "length, 'format': form}\n"
          "absent = {'lexeme': None, 'text': None, 'syntax': 'absent', 'lexical_state': 'absent', 'span': "
          'None}\n'
          'def selection(role, structure):\n'
          "    return {'structure_role': role, 'file_identity': structure, 'data_block': None,\n"
          "            'model_key': {'ordinal_0based': 0, 'native_serial_token': absent, 'serial_state': "
          "'implicit'},\n"
          "            'chain_key': {'namespace': 'pdb', 'chain_id': 'A', 'ter_segment_ordinal_0based': 0},\n"
          "            'sequence_basis': 'observed_polymer', 'residue_variant_choices': [],\n"
          "            'symbol_policy': {'unknown': 'reject', 'explicit_component_overrides': []},\n"
          "            'ca_selection': {'policy': 'unambiguous_only', 'choices': []},\n"
          "            'zero_occupancy_policy': 'include', 'bfactor_semantics': 'unspecified', "
          "'semantics_evidence': None}\n"
          'def sequence(letter, reference, structure, uses):\n'
          "    # made by an extraction, so its selection carries the role 'single'\n"
          "    return {'version': 'structure_sequence_descriptor',\n"
          "            'custody': {'version': 'protein_structure_custody', 'source_ref': 'source_' + letter "
          '* 24},\n'
          "            'reference_ref': 'reference_' + reference * 24, 'sequence_file': identity(letter, 3, "
          "'ascii_protein_sequence'),\n"
          "            'residue_map_file': identity(reference, 40, 'protein_structure_sequence'), "
          "'structure_file': structure,\n"
          "            'selection': selection('single', structure), 'sequence_length': 3, 'allowed_uses': "
          'uses}\n'
          'def refused(check, value):\n'
          '    try:\n'
          '        check(value)\n'
          '    except ValueError as error:\n'
          '        return str(error)\n'
          '\n'
          "fixed, moving = identity('a', 10, 'pdb_3x_text'), identity('1', 12, 'pdb_3x_text')\n"
          "kept = sequence('b', 'd', fixed, ['structure_correspondence'])\n"
          "print(science.validate_structure_sequence_descriptor(kept)['allowed_uses'])\n"
          "print(refused(science.validate_structure_sequence_descriptor, {**kept, 'sequence_length': 4}))\n"
          '\n'
          "alignment = {'version': 'structure_alignment_descriptor', 'observation_ref': 'observation_' + '2' "
          '* 24,\n'
          "             'source_ref': 'source_' + '3' * 24, 'original_operation_key': 'align',\n"
          "             'query_reference_ref': 'reference_' + 'd' * 24, 'reference_reference_ref': "
          "'reference_' + '4' * 24,\n"
          "             'native_file': identity('5', 9, 'biopython_pairwise_json'), 'grading_file': "
          "identity('6', 9, 'tool_grading_artifact'),\n"
          "             'molecule': 'protein', 'mode': 'global', 'traceback_selection': "
          "'explicit_retained',\n"
          "             'producer_traceback_selection': 'first_native_optimal_returned', "
          "'optimal_alternative_count': None}\n"
          "tolerances = dict.fromkeys(('svd_relative_tolerance', 'svd_absolute_tolerance_A2', "
          "'geometry_absolute_tolerance_A',\n"
          "                            'rotation_orthogonality_tolerance', "
          "'rotation_determinant_tolerance',\n"
          "                            'sse_roundoff_absolute_tolerance_A2', "
          "'sse_roundoff_relative_tolerance'), 1e-9)\n"
          "request = {'version': 'protein_structure_compare_request', 'operation': 'compare',\n"
          "           'fixed_selection': selection('fixed', fixed), 'moving_selection': selection('moving', "
          'moving),\n'
          "           'correspondence': {'kind': 'retained_alignment', 'alignment': alignment, "
          "'orientation': 'fixed_is_query',\n"
          "                              'fixed_sequence_descriptor': kept,\n"
          "                              'moving_sequence_descriptor': sequence('c', '4', moving, "
          "['structure_correspondence'])},\n"
          "           'parameters': {'version': 'protein_structure_calculation_parameters', 'mode': "
          "'fit_then_evaluate_ca',\n"
          "                          'fit_selection': {'kind': 'all_mapped_pairs'}, 'evaluation_selection': "
          "{'kind': 'all_mapped_pairs'},\n"
          "                          'missing_coordinate_policy': 'use_available', 'declared_transform': "
          'None,\n'
          "                          'distance_threshold_A': None, 'numerical': tolerances, "
          "'coordinate_sets': []},\n"
          "           'supplied_metadata_files': []}\n"
          'print(refused(native.validate_protein_structure_request, request))\n'
          'only_align = copy.deepcopy(request)\n'
          "only_align['correspondence']['moving_sequence_descriptor']['allowed_uses'] = ['sequence_align']\n"
          'print(refused(native.validate_protein_structure_request, only_align))\n'
          'other_structure = copy.deepcopy(request)\n'
          "other_structure['correspondence']['moving_sequence_descriptor'] = sequence('c', '4', fixed, "
          "['structure_correspondence'])\n"
          'print(refused(native.validate_protein_structure_request, other_structure))\n'
          'print([role for role, _ in native.required_input_files(request)])\n',
 'runs': 'python',
 'with': ('validate_saved_sheet_descriptor', 'validate_protein_structure_custody'),
 'seen_in': (('forms/evolutionary_history_evidence_protein_structure_contracts.py',
              'StructureSequenceDescriptor, SavedSheetDescriptor and ProteinStructureCustody, their three '
              "validators, and the branches of _relations for 'structure_sequence_descriptor' and "
              "'protein_structure_saved_sheet': the descriptor's agreement with itself; ReceivedTransform, "
              'which carries a saved-sheet descriptor inside a declared transform'),
             ('forms/structural_homology_evidence_protein_structure_contracts.py',
              'the same code, kept for another kind of evidence'),
             ('forms/native_protein_structure_contracts.py',
              "validate_protein_structure_request: where the uses are spent and the request's parts are held "
              'to each other (the role reset on a copy before the sequence selection is compared); '
              "required_input_files: the descriptor's files become the run's inputs; "
              "validate_protein_structure_bundle: each staged input is held to its identity's digest and "
              'length'),
             ('forms/evolutionary_history_evidence_communication.py',
              '_validate_protein_structure_fact_rows: recorded sequence and saved-sheet descriptors in a '
              'report are admitted by the same validators, with the docstring that this is shape and not '
              'receipt or authority'),
             ('readers/protein_structure_result_views.py',
              'protein_structure_fact_sources: the meaning a receiver is told for each descriptor; '
              'ProteinResultSelector: return_saved_sheet and sequence_allowed_uses, the fields of a result '
              'selector that say whether a saved sheet is returned and which uses a returned sequence is to '
              'allow; _shared_relations: a descriptor embedded in a returned row is checked whole by its own '
              'validator')),
 'leads_to': (('forms/lessons/protein_conservation_result_contracts/conservation_fact_sources/a_kind_of_recorded_fact_is_registered_by_its_source_and_the_ways_sources_register_differ.py',
               'how a descriptor reaches a parent: registered as a named source of recorded facts, and a '
               "parent's field asking for it carries exactly that source's schema"),
              ('readers/lessons/sequence_homology_evidence_blast_utility_result_views/validate_blast_utility_projection/a_view_is_trusted_only_after_what_it_may_hold_and_the_references_it_hands_on_are_derived_again.py',
               'the same idea for a selected table, and the values delivery for when the receiver needs the '
               'numbers'),
              ('forms/lessons/evolutionary_history_evidence_protein_structure_contracts/validate_calculation_parameters/a_comparison_request_states_everything_that_decides_its_result.py',
               'the retained alignment that spends the sequence descriptors, and its own check of their '
               'references; the declared transform received from a saved sheet'),
              ('forms/lessons/sequence_homology_evidence_sequence_masking_contracts/validate_sequence_masking_record/nothing_is_joined_chosen_or_written_without_stated_proof.py',
               'the selection a descriptor was made for and a request is compared against'),
              ('forms/lessons/evolutionary_history_evidence_execution_contracts/canonical/one_canonical_text_names_a_value_binds_a_record_to_what_it_came_from_and_equality_is_exact_about_types.py',
               'the equality used for every comparison of records here'),
              ('forms/lessons/native_hmmer_contracts/validate_native_hmmer_job/a_job_for_an_outside_program_is_closed_on_every_side_and_its_files_follow_a_table_by_program_and_mode.py',
               "the files a run is given, which include the descriptor's files"),
              ('forms/lessons/native_blast_masking_contracts/validate_original_bundle/the_sealed_record_of_an_attempt_is_accepted_only_against_the_plan_held_outside_it_and_every_absence_carries_its_failure.py',
               'where the staged bytes are held to the identities a descriptor named'))}
