LESSON = {'topic': "Joining the caller's operand names, lengths and sequences to a placement: checked against the "
          'native row, never allowed to change it, and the only way to count original-base identity',
 'use_when': 'a grader is given outside facts about what was aligned (the full lengths, the actual '
             'sequences) to compute coverage or exact base identity, and a wrong outside fact must '
             "invalidate only that join while the tool's own result stands",
 'files': ('task.py',),
 'says': 'query_metadata and reference_metadata are optional dicts of name, length and, if wanted, sequence. '
         "Each is checked against the native row: a name or length that differs from the row's makes that "
         "operand's metadata 'invalid' with its length null and an issue ('operand_metadata_name_mismatch', "
         "'operand_metadata_length_mismatch'); a sequence of the wrong length or with letters outside the "
         "IUPAC nucleotide codes is 'invalid'; a sequence whose bases disagree with the bases the cs writes "
         "out makes only the operand it implicates 'incompatible' ('operand_sequence_cs_mismatch'). The "
         'docstring says it: "Bad joined metadata cannot change native identities or geometry", and a '
         'mismatch "invalidates only the implicated metadata join". The sheet\'s status becomes \'partial\', '
         'the native facts, path and counts are unchanged, and only what rests on the join goes: '
         'availability.query_coverage or reference_coverage is false, because the coverage denominators of '
         "the scores are the joined lengths. A metadata left out is 'not_supplied' and the native length is "
         'used. Identity of the original bases is counted only here and only with both sequences joined and '
         'valid: original_symbols compares the upper-cased original symbols along the path (the query '
         "complemented on the '-' strand) and gives equal_positions and substituted_positions; it is "
         "'available' only when its count of non-ambiguous equal bases equals the row's matching bases and "
         "its ambiguous columns agree with the block length and nn, and otherwise 'incompatible' with both "
         "joins invalidated. Without the sequences it stays 'unavailable', never filled from cs or the "
         'CIGAR: the module docstring, "Neither a normalized N match nor CIGAR M establishes original-symbol '
         'equality". In the sequence homology evidence Episode the read-mapping action joins only names and '
         'lengths when it grades every placement, so coverage is available and original_symbols is not; the '
         'sequence site comparison (readers/alignment_site_inputs.extract_minimap2_reference_sites) builds '
         'the sheet again with the actual sequences joined and, when either join is not valid, compares no '
         "sites along it and records the issue 'site_operand_identity_conflict'.",
 'shows': 'from function_library.grading.minimap2_grading_inputs import parse_minimap2_paf_row, '
          'build_minimap2_placement_sheet\n'
          '\n'
          'row = parse_minimap2_paf_row(\n'
          '    '
          '"read1\\t12\\t0\\t10\\t+\\tref1\\t20\\t5\\t14\\t8\\t10\\t60\\ttp:A:P\\tNM:i:2\\tnn:i:0\\tcg:Z:5M1I4M\\tcs:Z::5+a:2*ga:1")\n'
          'joined = build_minimap2_placement_sheet(row, preset="map-ont", native_version="2.31",\n'
          '    query_metadata={"name": "read1", "length": 12, "sequence": "ACGTAAGCATGG"},\n'
          '    reference_metadata={"name": "ref1", "length": 20, "sequence": "NNNNNACGTAGCGTNNNNNN"})\n'
          'assert joined["status"] == "complete" and joined["original_symbols"]["status"] == "available"\n'
          'assert (joined["original_symbols"]["equal_positions"], '
          'joined["original_symbols"]["substituted_positions"]) == (8, 1)\n'
          'wrong = build_minimap2_placement_sheet(row, preset="map-ont", native_version="2.31", '
          'query_metadata={"name": "read1", "length": 13})\n'
          'assert wrong["status"] == "partial" and wrong["metadata"]["query"]["status"] == "invalid"\n'
          'assert wrong["availability"]["query_coverage"] is False and wrong["native_facts"]["query_length"] '
          '== 12\n'
          'assert wrong["measured_counts"] == joined["measured_counts"]\n',
 'runs': 'python',
 'leads_to': (('readers/lessons/nhmmer_inputs/build_nhmmer_sheet/two_accounts_of_one_thing_are_joined_only_where_exactly_one_matches_and_every_printed_number_agrees.py',
               'the general rule this join follows: two accounts of one thing are joined only where exactly '
               'one matches and every printed number agrees'),
              ('readers/lessons/alignment_site_inputs/extract_biopython_reference_sites/one_alignment_read_into_rows_for_chosen_positions_or_a_window_of_columns_adjusted_to_how_the_program_hands_it_over.py',
               "the reader of chosen positions that hands the original sequences to this sheet's checker and "
               'compares the bases on them, with the reverse strand and the base qualities read for each '
               'position'),
              ('grading/lessons/minimap2_grader/calculate_minimap2_query_scores/one_query_summed_up_without_reading_absence_or_independence_into_it.py',
               'how the placements of one query are summed up: unions counted once, repeated and alternative '
               'correspondences kept apart'),
              ('grading/lessons/sequence_composition_grader/grade_sequence_composition/a_tools_output_is_graded_in_two_steps_a_kept_sheet_then_scores_that_measure_and_judge_nothing.py',
               'the sheet step this builder is, the native row kept whole beside literal counted cells for a '
               'calculator that works only from the saved sheet, and why the read mapping keeps its sheet in '
               'a file of its own'))}
