LESSON = {'topic': 'The counts of chosen positions or columns are worked out from the rows, count each position and '
          'each covered unit once, and leave a count that cannot be known empty, never zero',
 'use_when': 'counting what happened at chosen positions or in a stretch of an alignment when the same '
             'position may be asked for twice, intervals may overlap, and the outside result may be partly '
             'or wholly unreadable: keeping a count measured as zero apart from one that could not be '
             'measured, and keeping what is known when part is not',
 'files': ('task.py',),
 'says': "The point. A sheet's measured_counts are worked out by code from its own rows, never copied from "
         "the program's report, and they never let a request or an overlap be counted twice. A count that "
         'the result does not let anyone know is None; a zero is a measured zero. A later decision (what the '
         "chosen positions show, how far to trust it) can then never read 'could not be read' as 'nothing "
         "happened there'.\n"
         'Counting once. Rows for chosen reference positions keep every request in order, repeats included, '
         'but requested_position_count is the only count taken over the rows as asked: '
         'unique_requested_position_count counts distinct positions, duplicate_requested_position_count is '
         'the difference, and every other count is taken over the distinct positions (_observed_counts). '
         'paired_positions is identical plus substituted; aligned_reference_positions is paired plus '
         'query_gap, so a reference_skip is not aligned; selected_insertion_events and '
         'inserted_query_positions count the insertions kept for the selection and their query symbols. In '
         "both sheets the units each operand's paired positions cover (selected_query_paired_units and "
         'selected_reference_paired_units; query_paired_units and reference_paired_units in a window) are '
         'the length of the union of the paired intervals, so overlap and adjacency are not counted twice. A '
         'window of columns has no repeats to fold: each column is in it once, and its counts are '
         'window_alignment_columns, paired, identical, substituted, query-gap and reference-gap columns.\n'
         'Empty, never zero, and how much is kept. The two sheets differ in how finely they keep what is '
         'known, and the difference follows from what a row is. A row for a reference position is found by '
         "its position on the reference, so without the alignment's geometry no row can be placed: every row "
         'is unavailable, and only the three request counts and unavailable_positions hold numbers while '
         'every other count is None (_counts); the insertion counts are None whenever insertions could not '
         'be read. A column of a window is a pair of symbols before it is a pair of positions, so the window '
         'sheet keeps two levels: with no readable aligned strings every count is None; with readable '
         'strings whose coordinates do not hold up, the symbol counts are kept and only the two covered-unit '
         'counts are None (_selected_counts). A designer counting over rows that are found by position takes '
         'the first; one counting over columns or pairs that stand without coordinates takes the second, and '
         'keeps what the strings alone show.\n'
         'A result that says nothing aligned is the opposite case: in the Biopython reader, the only one '
         'that has that state, every chosen position is outside_alignment and the counts are real numbers '
         '(zeros for everything paired or inserted), because that was measured.\n'
         'The calculators that read these sheets next keep the same line for their ratios, each with a '
         'numerator, a denominator and a state, and the counts still known for the rows that could be read '
         'kept apart as observed_subset_counts; their lessons teach that step.\n'
         'Fixed numbers: none. The count names (fifteen for chosen positions, eight for a window) are each '
         "sheet's schema, the same fields in the same order on every sheet; no count is thresholded.",
 'seen_in': (('readers/alignment_site_inputs.py',
              '_observed_counts counts over distinct positions and takes covered units as a union; _counts '
              'empties everything but the request counts when rows are unavailable, and the insertion counts '
              'when insertions could not be read'),
             ('readers/blast_hsp_site_inputs.py',
              '_selected_counts gives None for all without a traceback and keeps the symbol counts without '
              'the covered units when the geometry is not available; _union_size is the union of paired '
              'intervals'),
             ('tools/alignment_correspondence.py',
              'interval_union_length, the union the reference-position sheet uses'),
             ('calculations/alignment_site_calculators.py',
              'calculate_reference_site_components divides from these counts and recounts '
              'observed_subset_counts with _observed_counts'),
             ('calculations/blast_hsp_site_calculators.py',
              "calculate_blast_hsp_column_components divides from the window's counts")),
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
          "arguments = dict(selection={'kind': 'reference_positions', 'positions': [10, 13, 13, 17]},\n"
          "    operands={'query': operand('q1', 10), 'reference': operand('r1', 20)}, source=source)\n"
          "counts = extract_phmmer_reference_sites(native, **arguments)['measured_counts']\n"
          "assert (counts['requested_position_count'], counts['unique_requested_position_count']) == (4, 3)\n"
          "assert counts['query_gap_positions'] == 1  # position 13, asked twice, counted once\n"
          "unknown = extract_phmmer_reference_sites({**native, 'query_aligned': None}, "
          "**arguments)['measured_counts']\n"
          "assert unknown['unavailable_positions'] == 3 and unknown['paired_positions'] is None\n"
          '\n'
          "hsp = {'query_from': 1, 'query_to': 6, 'hit_from': 5, 'hit_to': 99, 'qseq': 'MKTAYI', 'hseq': "
          "'MKs-YI'}\n"
          "blast_source = {'alignment_ref': 'a', 'source_ref': 's', 'native_artifact_ref': 'n', 'provider': "
          "'ncbi_blast',\n"
          "    'format': 'ncbi_blast_json_hsp', 'native_version': None,\n"
          "    'native_locator': {'report_ordinal': 0, 'hit_ordinal': 0, 'hsp_ordinal': 0}}\n"
          "window = extract_blast_hsp_columns(hsp, program='blastp', query_length=6, reference_length=12, "
          'column_offset=0,\n'
          "    column_limit=4, operands={'query': operand('q', 6), 'reference': operand('r', 12)}, "
          'source=blast_source)\n'
          "assert window['availability']['geometry'] == 'incompatible'\n"
          "assert window['measured_counts']['identical_pairs'] == 2 and "
          "window['measured_counts']['reference_paired_units'] is None",
 'runs': 'python',
 'leads_to': (('readers/lessons/alignment_site_inputs/extract_biopython_reference_sites/one_alignment_read_into_rows_for_chosen_positions_or_a_window_of_columns_adjusted_to_how_the_program_hands_it_over.py',
               'The readers that make the rows these counts are taken from, and how each adjusts to the way '
               'its program hands over which symbol faces which.'),
              ('calculations/lessons/phylogeny_calculation_contracts/quantity/a_worked_out_number_carries_its_numerator_denominator_unit_and_population_and_is_empty_with_a_reason_never_zero.py',
               'How the calculators divide these counts into identities and coverages, each with its own '
               'numerator, denominator and state when it cannot be made, and keep the counts of the rows '
               'that could be read apart.'),
              ('readers/lessons/blast_hsp_site_inputs/validate_blast_hsp_column_sheet/a_saved_sheet_carries_its_inputs_and_is_made_again_from_them_and_refused_unless_identical.py',
               'How the counts are kept from drifting away from their rows once the sheet is saved: every '
               'calculator makes the sheet again from its inputs and refuses it unless it comes out the '
               'same.'))}
