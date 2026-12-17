LESSON = {'topic': 'One alignment result read into a row for each reference position asked for, or for each column of '
          'a chosen window, saying what could not be read instead of guessing it; adjusted to how each '
          'program hands over which symbol faces which',
 'use_when': "reading an outside alignment or mapping program's result into rows that later code counts: "
             'what each chosen position of a reference (a site, a window of residues or bases) is paired '
             'with, which are gapped, skipped or not covered, and what was inserted beside them; reading a '
             'long alignment a stretch of columns at a time; the program gives a correspondence another '
             'reader already checked, two aligned strings, only a path over sequences held elsewhere, or one '
             'reported local alignment',
 'files': ('task.py',),
 'says': 'The point. A reader of one alignment result gives back one sheet: a row for every reference '
         'position asked for, in the order asked and with repeats kept (or, when the selection is a window '
         'of the alignment, a row for every column in it), each row naming one relationship, and a status '
         'with coded issues saying what could not be read. Nothing unreadable is filled in. The three '
         'readers of chosen positions give the same sheet and the window reader a sheet built the same way; '
         'they differ in how the program hands over which symbol faces which, so the adjustment a designer '
         'copies is the one that matches the form of the result in hand.\n'
         'What is the same in all four. (1) The reader is pure: the host binds one observation, its two '
         'operands (each exactly subject_ref, length, unit, alignment_unit and molecule; the minimap2 reader '
         'builds them itself, as DNA in nucleotides, from the original sequences the host hands in) and its '
         'source description (exactly seven keys: alignment_ref, source_ref, native_artifact_ref, provider, '
         "format, native_version, native_locator, the locator's own keys fixed by the format); the reader "
         'fetches nothing, runs no aligner, chooses no placement and resolves no reference. What the host '
         'binds wrongly (values that are not finite JSON, an operand whose unit or molecule does not suit '
         'the program, a length that disagrees with the result, an unknown provider and format, a selection '
         'or window out of range) raises a ValueError with a code before any sheet exists. So does a '
         'Biopython result that cannot be taken up at all (no boolean aligned flag, a mode other than local '
         'or global, an unknown native format), which the checked reader it reuses refuses. What else the '
         "program's result gets wrong raises nothing: the sheet is still built and says so. (2) What the "
         'program reported about the whole alignment (scores, its own counts and percentages) is copied into '
         'inherited_native_measurements and never given to a row or used for a count. (3) The inputs are '
         'kept whole in the sheet (native input, operands, source, the selection or the window asked for, '
         'the original-mapping inputs), which is what lets a saved sheet be checked later from itself. (4) '
         "Every row's interval is mapped back to the original sequence by map_operand_interval: 'available', "
         "'unavailable' when no mapping was supplied, 'incompatible' when the supplied one does not fit, "
         "'not_applicable' for a gap, which is not missing geometry; no identity mapping is ever assumed, "
         "and an unavailable mapping is an issue, so a sheet read without mappings is 'partial' even though "
         "its counts are given. Positions are zero-based and half-open. (5) The status is 'complete' with no "
         "issue, 'partial' with any issue, 'unavailable' when the alignment's geometry could not be read or "
         'does not hold up (for a window, only when its traceback could not be read).\n'
         'The relationship words of a row for a reference position are not interchangeable: identical and '
         'substituted (paired with a query symbol), query_gap (the query has a gap here), reference_skip '
         '(the path jumps over this stretch of reference and there is no alignment column), '
         'outside_alignment (the alignment was read and does not cover the position: a measured absence) and '
         'unavailable (nothing is known). An insertion (query symbols against a reference gap) gets no '
         'reference residue: it is an event at a reference boundary with its query interval and symbols, '
         'kept when either position beside the boundary was asked for.\n'
         'The adjustments.\n'
         'extract_biopython_reference_sites, the plainest: the result already has a checked reader '
         '(build_biopython_pairwise_sheet), so this one asks it for its columns instead of reading the '
         'result again. It adds two checks the other reader cannot make: the version in the result against '
         "the version the host states ('site_native_version_conflict'), and the alignment's end against the "
         "host-bound operand length (the code's comment: the other reader checks only the lengths the result "
         "carries). Amino-acid results keep each column's original query symbol; nucleotide results leave it "
         "empty. It is the only reader with the status 'no_alignment': when the result says nothing aligned, "
         'every row is outside_alignment, which is a result and not a failure. A designer wants this '
         'adjustment whenever a checked reader of the result already exists: reuse its correspondence and '
         'add only the checks that need what the host knows.\n'
         'extract_phmmer_reference_sites, for a result that holds the two aligned strings and the interval '
         'each covers: it makes the columns itself (one for each index of the strings), so it is the one '
         'that must check them. The geometry is accepted only when both strings are non-empty, of equal '
         "length and made of letters, '.', '-' and '*'; no column is a gap in both; each interval is 0 <= "
         "start < end <= that sequence's length; the interval's length equals the residues in its string; "
         "and the end does not pass the host operand's length. Strings are upper-cased and '.' becomes '-'; "
         'symbols are compared by plain equality, no ambiguity code resolved. When the result also states '
         'its own paired_intervals, they are compared with those the columns give, and any difference makes '
         'the geometry a conflict: the program saying one thing and the strings another is found, not '
         "averaged. Each of the program's own measurements is checked for its type and sign one by one; a "
         'bad one becomes None with an issue naming its field and the rest stay. The alignment is read as '
         "protein in amino acids (an operand may say 'symbol' or 'unknown', no other unit or molecule), and "
         "its query row is read as the actual query sequence, not a profile's consensus, as the sheet's "
         'symbol_interpretation says. A designer wants this adjustment for any result that carries aligned '
         'strings together with claims about them.\n'
         'extract_minimap2_reference_sites, for a placement that is only a path (matches, deletions, skips, '
         'insertions) and carries no sequences: the host hands in the original sequences (subject_ref, name, '
         "length, sequence), whose names must be the row's own, and the program version the host states must "
         "be the source's; only the host's custody field subject_ref is taken off before the row's own "
         'checker (build_minimap2_placement_sheet) sees them. The path is walked: a match step pairs a '
         'position with a query base, a deletion gives query_gap, a skip gives reference_skip with no '
         'column, an insertion is an event with its bases and, when supplied, its quality characters. The '
         'base comparison is made here on the original sequences, the query base complemented on the reverse '
         "strand, upper-cased, by plain equality; the row's cs tag holds normalised A, C, G, T and N, so it "
         'is not used for identity, and its absence is only an issue. On the reverse strand the query '
         'position and the quality index stay on the original read, query_symbol is the oriented base and '
         'query_original_symbol the base as the read has it, so nobody has to undo an orientation. Quality '
         "is optional and its encoding is declared by the host ('phred33', 'phred64', 'solexa64' or "
         "'unspecified'): a string of the wrong length gives no quality ('incompatible'); a character "
         "outside the encoding's range keeps the raw characters, 'incompatible'; 'unspecified' keeps the raw "
         "characters and gives no number; only a declared encoding gives a score (the character's code less "
         "33 or 64, labelled 'phred' or 'solexa_log_odds'), the quality the input stated, not a recalibrated "
         'accuracy. Mapping quality 255 means missing and is kept as not available. A designer wants this '
         'adjustment when the result is a path over sequences held elsewhere, or when strand and base '
         'qualities at the chosen positions matter.\n'
         'extract_blast_hsp_columns (readers/blast_hsp_site_inputs.py), for one reported local alignment '
         'read by column: the selection is a window, column_offset and column_limit, and the sheet gives '
         'realized_window, total_columns and next_column_offset (None at the end), so a long alignment is '
         'read in pages; an offset greater than the number of columns raises (an offset equal to it gives an '
         "empty window). Its columns come from the grader's column view (blast_hsp_column_correspondence), "
         "with each side's interval, unit, frame, strand and direction, and the view's issues are translated "
         "into the sheet's own (a hit becomes 'reference'). A reference gap is a column of its own "
         '(reference_gap), so there are no insertion events. Readable strings with coordinates that do not '
         "hold up give geometry 'incompatible': the columns and symbol counts are kept and no positional "
         'coverage is given. availability says per part (traceback, geometry, each length, each original '
         'mapping) whether it could be read, and any part unavailable or incompatible makes the sheet '
         "'partial'. Original mapping is checked in the column's own coordinate unit, which the program "
         "fixes even when the operand's material is given as 'symbol' or 'unknown' (the code's comment), and "
         'the operand is kept in the sheet as supplied. A tabular report is read with directional '
         "coordinates and a JSON report with the JSON report's convention. When the host supplies "
         "whole_hsp_input (the same alignment's measures, already worked out and kept), its binding is "
         "checked against the source, the program's units and both lengths and it is used in place of "
         'measuring again; it is accepted only for the format ncbi_blast_json_hsp, and any mismatch raises '
         "'site_whole_hsp_binding_invalid'. A designer wants this adjustment when the question is about "
         'stretches of one long alignment rather than chosen reference positions, or when the two sides are '
         'in different units (a translated search).\n'
         "Fixed numbers. The window's limit of 4096 columns is a page size: the Episode chooses the offset "
         "and how many columns, and no decision of it turns on the bound. The quality encodings' offsets 33 "
         'and 64, their lowest characters 33, 64 and 59, the highest character 126 and mapping quality 255 '
         'are definitions of the file formats. The status words, relationship words, key sets and the '
         "zero-based half-open convention are the sheet's closed vocabulary. None takes a decision from an "
         'Episode.',
 'with': ('extract_phmmer_reference_sites', 'extract_minimap2_reference_sites'),
 'seen_in': (('readers/alignment_site_inputs.py',
              'the same in all three readers of this file: _inputs and _source check and refuse what the '
              'host binds; _finish builds the rows, the insertions kept beside chosen positions, the counts '
              'and the status; _gapped_columns, used by the Biopython and phmmer readers, turns columns into '
              'rows and insertion events'),
             ('readers/alignment_site_inputs.py',
              'particular: extract_biopython_reference_sites reuses build_biopython_pairwise_sheet and adds '
              "the version and host-length checks and 'no_alignment'; extract_phmmer_reference_sites builds "
              'and checks the columns from the strings, compares paired_intervals and checks each '
              'measurement; extract_minimap2_reference_sites walks the path over host-joined sequences, '
              'keeps strand and original symbols apart, and reads quality with _quality and _quality_fields'),
             ('readers/blast_hsp_site_inputs.py',
              'particular: extract_blast_hsp_columns reads a paged window of columns, keeps symbol counts '
              'without positional coverage when coordinates fail, gives availability per part, maps in the '
              "column's own unit, and takes a kept whole-alignment component through whole_hsp_input"),
             ('readers/alignment_site_mapping.py',
              "map_operand_interval gives every row's original intervals and keeps unavailable, incompatible "
              'and not applicable apart'),
             ('grading/sequence_homology_evidence_biopython_pairwise_grader.py',
              'build_biopython_pairwise_sheet is the checked correspondence the Biopython reader asks for'),
             ('grading/minimap2_grading_inputs.py',
              "build_minimap2_placement_sheet is the placement's own checked reader the minimap2 reader "
              'builds on'),
             ('grading/sequence_homology_evidence_blast_pairwise_grader.py',
              'blast_hsp_column_correspondence is the column view the window reader takes its columns and '
              'issues from'),
             ('tools/alignment_site_native.py',
              'reference_grading picks the reader by provider and binds operands, source, mappings and, for '
              "a placement, the original sequences and quality; blast_grading binds the window reader's "
              'arguments and whole_hsp_input')),
 'shows': 'from function_library.readers.alignment_site_inputs import extract_phmmer_reference_sites\n'
          'from function_library.readers.blast_hsp_site_inputs import extract_blast_hsp_columns\n'
          '\n'
          'def operand(ref, length):\n'
          "    return {'subject_ref': ref, 'length': length, 'unit': 'aa', 'alignment_unit': 'aa', "
          "'molecule': 'protein'}\n"
          "native = {'query_aligned': 'MKV-LQ', 'reference_aligned': 'MKVALE', 'query_length': 10, "
          "'reference_length': 20,\n"
          "    'query_interval_aa_zero_based_half_open': [0, 5], "
          "'reference_interval_aa_zero_based_half_open': [10, 16]}\n"
          "source = {'alignment_ref': 'a1', 'source_ref': 's1', 'native_artifact_ref': 'n1', 'provider': "
          "'native.phmmer.alignment',\n"
          "    'format': 'native_phmmer_alignment_json', 'native_version': None, 'native_locator': {}}\n"
          "sheet = extract_phmmer_reference_sites(native, selection={'kind': 'reference_positions', "
          "'positions': [10, 13, 13, 17]},\n"
          "    operands={'query': operand('q1', 10), 'reference': operand('r1', 20)}, source=source)\n"
          "assert [row['relationship'] for row in sheet['sites']] == ['identical', 'query_gap', 'query_gap', "
          "'outside_alignment']\n"
          "assert sheet['status'] == 'partial'  # no original mappings were supplied\n"
          "unreadable = extract_phmmer_reference_sites({**native, 'query_aligned': None},\n"
          "    selection={'kind': 'reference_positions', 'positions': [10, 13]},\n"
          "    operands={'query': operand('q1', 10), 'reference': operand('r1', 20)}, source=source)\n"
          "assert unreadable['status'] == 'unavailable'\n"
          "assert {row['relationship'] for row in unreadable['sites']} == {'unavailable'}\n"
          '\n'
          "hsp = {'query_from': 1, 'query_to': 6, 'hit_from': 5, 'hit_to': 9, 'qseq': 'MKTAYI', 'hseq': "
          "'MKs-YI'}\n"
          "blast_source = {'alignment_ref': 'a', 'source_ref': 's', 'native_artifact_ref': 'n', 'provider': "
          "'ncbi_blast',\n"
          "    'format': 'ncbi_blast_json_hsp', 'native_version': None,\n"
          "    'native_locator': {'report_ordinal': 0, 'hit_ordinal': 0, 'hsp_ordinal': 0}}\n"
          "window = dict(program='blastp', query_length=6, reference_length=12, column_limit=4,\n"
          "    operands={'query': operand('q', 6), 'reference': operand('r', 12)}, source=blast_source)\n"
          'first = extract_blast_hsp_columns(hsp, column_offset=0, **window)\n'
          "assert first['realized_window'] == {'column_offset': 0, 'column_end': 4} and "
          "first['next_column_offset'] == 4\n"
          'last = extract_blast_hsp_columns(hsp, column_offset=4, **window)\n'
          "assert last['total_columns'] == 6 and last['next_column_offset'] is None",
 'runs': 'python',
 'leads_to': (('readers/lessons/alignment_site_inputs/extract_biopython_reference_sites/the_counts_of_chosen_positions_count_each_once_and_an_unknown_count_is_empty_never_zero.py',
               'How the rows become counts: a position asked for twice is counted once, overlapping '
               'intervals are counted as their union, and a count that cannot be known is left empty instead '
               'of zero.'),
              ('readers/lessons/blast_hsp_site_inputs/validate_blast_hsp_column_sheet/a_saved_sheet_carries_its_inputs_and_is_made_again_from_them_and_refused_unless_identical.py',
               'How a saved sheet is checked before any calculation, by running the same reader again on the '
               'inputs the sheet keeps and refusing it unless the result is identical.'),
              ('readers/lessons/sequence_mapping/map_interval/a_derived_sequence_maps_back_to_its_sources_through_the_path_its_making_reported.py',
               'Where the original mapping each row is carried back through comes from: the path the '
               'operation that made the sequence reported, checked every time it is used.'),
              ('grading/lessons/minimap2_grading_inputs/build_minimap2_placement_sheet/joining_operand_lengths_and_sequences_without_letting_them_change_the_placement.py',
               "How the placement's own reader checks the names, lengths and sequences joined to it, so that "
               'a wrong one spoils only that join and never the placement.'),
              ('grading/lessons/evolutionary_history_evidence_biopython_pairwise_grader/grade_biopython_pairwise/every_aligner_graded_through_one_common_correspondence_sheet.py',
               'How the checked reader the Biopython adjustment reuses and the column view the window '
               'adjustment is built on grade a whole alignment, which is what a designer wants when the '
               'question is about the whole alignment and not chosen positions.'),
              ('readers/lessons/blast_result_views/read_blast_hsp/what_is_shown_of_an_authenticated_hit_a_paged_window_of_one_or_a_closed_row_of_numbers_for_many.py',
               'How a window of one stored hit is shown to an Episode, which chooses the offset and how many '
               'columns, and pages through the rest.'),
              ('calculations/lessons/sequence_ops/align_pair/a_sequence_measurement_carries_the_terms_it_was_made_under_marks_what_it_could_not_measure_and_leaves_the_meaning_to_the_episode.py',
               'The plain form for when only the letters at chosen positions of one alignment record are '
               "wanted: one row a position, without the sheet's kept inputs, checks and counts."))}
