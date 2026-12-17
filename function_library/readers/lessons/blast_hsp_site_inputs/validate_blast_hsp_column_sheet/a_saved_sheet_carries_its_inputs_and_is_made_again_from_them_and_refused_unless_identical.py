LESSON = {'topic': 'A saved sheet carries every input that made it, and whoever uses it makes it again from those '
          'inputs with the same reader and refuses it unless the result is identical',
 'use_when': "keeping a sheet read from an outside program's result so that a later calculation, grading or "
             'another Episode can trust it without fetching the result again and without trusting whoever '
             'stored or edited it: deciding what a stored sheet must carry, how it is checked before use, '
             "and where checking the result's custody ends and checking the reading begins",
 'files': ('task.py',),
 'says': 'The point. A sheet is worth saving only if it can be checked from itself. So the reader keeps its '
         'whole input in the sheet (the native result as handed over, the operands, the source description, '
         'the selection or window asked for, the original-mapping inputs, and anything else the reader was '
         'given), the reader is deterministic from those inputs, and the check of a saved sheet runs the '
         'same reader again on them and requires the rebuilt sheet to equal the saved one exactly. It reads '
         'no file, fetches nothing, consults no current reference or state of the machine. An edited row, a '
         'count that no longer follows from its rows, a status or issue list that was changed, or a value '
         'whose type changed in storage cannot reach a calculation, because every calculator of these sheets '
         'calls the check before it does any arithmetic. The price is one more run of the reader each time '
         'the sheet is used.\n'
         'Where the check ends. It decides that the sheet is what its inputs give, not that the inputs are '
         "true of the world. That is the host's work, done before the reader runs: the host fetches the kept "
         'result, proves its custody and binds operands and source to it, and its own comment draws the '
         'line: custody errors raise before anything is published, and only failures of the pure reading go '
         'on into the path where a partial sheet is kept with its issues. The same holds for a kept '
         "component of another step carried inside the sheet (the window reader's whole_hsp_input): the "
         'check tests its binding to the same source, units and lengths again and does no reading of stored '
         "files and no grading again (the code's comment).\n"
         'Exact means exact. Both checks compare with the types kept: true is not 1, and 1 is not 1.0. '
         '_same_json in alignment_site_inputs walks both sheets and requires the same type at every place '
         '(its docstring: storage comparison must not equate bool with int or an integer with a float); '
         'validate_blast_hsp_column_sheet compares the two sheets written as JSON text with sorted keys and '
         'no non-finite number, which writes true, 1 and 1.0 differently. Both refuse a sheet that holds a '
         'value which is not plain finite JSON.\n'
         'The two adjustments. One sheet schema made by several readers records which reader made it: the '
         "reference-position sheet's mode ('biopython_pairwise', 'native_phmmer_sequence_alignment', "
         "'minimap2_placement') picks the reader that _validate_saved_sheet runs again, and an unknown mode "
         'is refused. A sheet made by one reader needs no such field. The refusals differ in how finely they '
         "say what went wrong. The reference-position check gives 'reference_site_sheet_required' for a "
         "document that is not this kind of sheet and 'reference_site_sheet_components_invalid' both for a "
         'missing input and for any difference from its rebuilding. The window check keeps three apart: '
         "'blast_hsp_column_sheet_required' for another kind of document, 'blast_hsp_column_sheet_invalid' "
         'when an input the rebuilding needs is missing or of the wrong shape, and '
         "'blast_hsp_column_sheet_conflict' when the sheet differs from what its own inputs give (a derived "
         'part deleted is a difference, so it is a conflict). A designer who wants the refusal to tell '
         "'cannot be made again' from 'made again differently' takes the second. In both, a saved input that "
         "the reader itself refuses raises the reader's own code ('site_selection_invalid', "
         "'site_source_invalid'), as it would have when the sheet was first made.\n"
         'The same principle elsewhere among the readers. A sheet joined from several outside files keeps '
         "each row's native text and reads that row again with the parser its format names "
         '(blast_vdb_inputs); a layered sheet whose facts depend on earlier layers is proved by recomputing '
         'each dependent fact from the original rows it saved, without running its producer, parser or '
         'calculator again (sequence_homology_evidence_blast_vdb_function_inputs). What they share with this '
         'check is the rule: what a saved sheet claims is derived again from what it carries, and it is '
         'refused, not mended, when it differs (for the joined sheet, a row that differs is left out of the '
         'counts with an issue saying so).\n'
         'Fixed numbers: none.',
 'seen_in': (('readers/blast_hsp_site_inputs.py',
              'validate_blast_hsp_column_sheet runs extract_blast_hsp_columns again on the inputs the sheet '
              'holds, whole_hsp_input included, and compares JSON text; three refusal codes'),
             ('readers/alignment_site_inputs.py',
              "_validate_saved_sheet picks the reader by the sheet's mode, runs it on the retained inputs "
              'and compares with _same_json, which is strict about types; _finish is where every input is '
              'copied into the sheet'),
             ('calculations/alignment_site_calculators.py',
              'calculate_reference_site_components calls _validate_saved_sheet before any ratio'),
             ('calculations/blast_hsp_site_calculators.py',
              'calculate_blast_hsp_column_components calls validate_blast_hsp_column_sheet before any '
              'fraction'),
             ('tools/alignment_site_native.py',
              'reference_grading and blast_grading: custody checked and inputs bound before the reader runs; '
              'the comment that custody errors raise before publication and only pure reading failures are '
              'kept as partial sheets'),
             ('readers/blast_vdb_inputs.py',
              '_recheck_metadata reads a saved row again from its own native text and compares; the same '
              'principle for rows joined from several files'),
             ('readers/sequence_homology_evidence_blast_vdb_function_inputs.py',
              'validate_blast_vdb_function_sheet proves saved relations from saved original rows without '
              'calling the producer again; the layered form of the principle')),
 'shows': 'from function_library.readers.alignment_site_inputs import extract_phmmer_reference_sites\n'
          'from function_library.readers.blast_hsp_site_inputs import extract_blast_hsp_columns, '
          'validate_blast_hsp_column_sheet\n'
          'from function_library.calculations.alignment_site_calculators import '
          'calculate_reference_site_components\n'
          '\n'
          'def refusal(check, sheet):\n'
          '    try:\n'
          '        check(sheet)\n'
          '    except ValueError as error:\n'
          '        return str(error)\n'
          '    return None\n'
          'def operand(ref, length):\n'
          "    return {'subject_ref': ref, 'length': length, 'unit': 'aa', 'alignment_unit': 'aa', "
          "'molecule': 'protein'}\n"
          '\n'
          "hsp = {'query_from': 1, 'query_to': 6, 'hit_from': 5, 'hit_to': 9, 'qseq': 'MKTAYI', 'hseq': "
          "'MKs-YI'}\n"
          "source = {'alignment_ref': 'a', 'source_ref': 's', 'native_artifact_ref': 'n', 'provider': "
          "'ncbi_blast',\n"
          "    'format': 'ncbi_blast_json_hsp', 'native_version': None,\n"
          "    'native_locator': {'report_ordinal': 0, 'hit_ordinal': 0, 'hsp_ordinal': 0}}\n"
          "sheet = extract_blast_hsp_columns(hsp, program='blastp', query_length=6, reference_length=12, "
          'column_offset=0,\n'
          "    column_limit=4, operands={'query': operand('q', 6), 'reference': operand('r', 12)}, "
          'source=source)\n'
          'assert refusal(validate_blast_hsp_column_sheet, sheet) is None\n'
          "sheet['measured_counts']['identical_pairs'] = 2.0  # same number, another type\n"
          "assert refusal(validate_blast_hsp_column_sheet, sheet) == 'blast_hsp_column_sheet_conflict'\n"
          "del sheet['native_input']\n"
          "assert refusal(validate_blast_hsp_column_sheet, sheet) == 'blast_hsp_column_sheet_invalid'\n"
          '\n'
          "native = {'query_aligned': 'MKV-LQ', 'reference_aligned': 'MKVALE', 'query_length': 10, "
          "'reference_length': 20,\n"
          "    'query_interval_aa_zero_based_half_open': [0, 5], "
          "'reference_interval_aa_zero_based_half_open': [10, 16]}\n"
          "phmmer_source = {'alignment_ref': 'a1', 'source_ref': 's1', 'native_artifact_ref': 'n1',\n"
          "    'provider': 'native.phmmer.alignment', 'format': 'native_phmmer_alignment_json', "
          "'native_version': None,\n"
          "    'native_locator': {}}\n"
          "sites = extract_phmmer_reference_sites(native, selection={'kind': 'reference_positions', "
          "'positions': [10, 13]},\n"
          "    operands={'query': operand('q1', 10), 'reference': operand('r1', 20)}, source=phmmer_source)\n"
          "assert calculate_reference_site_components(sites)['summary']['selected_paired_identity'] == 1.0\n"
          "sites['sites'][0]['relationship'] = 'substituted'\n"
          'assert refusal(calculate_reference_site_components, sites) == '
          "'reference_site_sheet_components_invalid'",
 'runs': 'python',
 'leads_to': (('readers/lessons/alignment_site_inputs/extract_biopython_reference_sites/one_alignment_read_into_rows_for_chosen_positions_or_a_window_of_columns_adjusted_to_how_the_program_hands_it_over.py',
               'The readers this check runs again, and where each copies its whole input into the sheet.'),
              ('readers/lessons/blast_vdb_inputs/populate_blast_vdb_sheet/from_the_programs_files_to_a_sheet_that_can_be_checked_again_from_what_it_holds.py',
               'The same trust for a sheet joined from several fetched files, where each saved row is read '
               'again from its own native text and a row that differs is left out with an issue instead of '
               'the whole sheet being refused.'),
              ('readers/lessons/sequence_homology_evidence_blast_vdb_function_inputs/validate_blast_vdb_function_sheet/a_saved_function_sheet_is_proved_by_recomputing_each_dependent_fact_from_the_rows_it_saved.py',
               'The form for a sheet built in layers, where each dependent fact is recomputed from the '
               'original rows it saved and the producer, parser and calculator are not run again.'),
              ('readers/lessons/native_blast_hsp_views/native_blast_pairwise_hsp/a_stored_hit_is_shown_only_after_each_of_its_claims_is_derived_again_from_what_was_kept_when_it_was_made.py',
               'The custody check this one leaves to the host and that comes before the reader runs: each '
               'claim a stored hit makes is derived again from what was kept when it was made.'),
              ('grading/lessons/sequence_translation_grader/calculate_translation_scores/a_saved_sheet_checks_the_same_later_its_rule_kept_with_it_and_a_changed_cell_made_unknown.py',
               'The other answer to a cell that no longer agrees: the rule the sheet was made by is kept '
               'with it and the changed cell is made unknown, instead of the whole sheet being refused.'))}
