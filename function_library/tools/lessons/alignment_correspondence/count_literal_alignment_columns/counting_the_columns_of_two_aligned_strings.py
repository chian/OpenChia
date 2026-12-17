LESSON = {'topic': 'Counting the columns of two aligned strings that are already checked',
 'use_when': 'an Episode or tool holds a pairwise alignment as two equal-length gapped strings and needs the counts '
             'of its columns (paired, identical, gaps) without running an aligner',
 'files': ('task.py',),
 'says': 'count_literal_alignment_columns(query, reference) takes two gapped strings of equal width and gives back a '
         'dictionary: alignment_columns, paired_positions (columns with no gap on either side), identical_positions '
         '(equal and not a gap), substituted_positions (paired minus identical), the gap columns of each string and '
         'the non-gap positions of each. It compares the characters as given: it does not change case, check the '
         'alphabet or refuse a column that is a gap in both strings, so the caller normalizes and rejects those '
         'first (populate_correspondence_sheet refuses unequal widths, characters other than letters, * and -, and double-gap columns before it calls this). Use it when the strings themselves are '
         'the evidence; where only reported counts exist, use reported_column_measurements instead, which gives no '
         'gap or per-string counts.',
 'shows': 'from function_library.tools.alignment_correspondence import count_literal_alignment_columns\n'
          "counts = count_literal_alignment_columns('AC-GT', 'ACTG-')\n"
          "assert counts['alignment_columns'] == 5 and counts['paired_positions'] == 3 and "
          "counts['identical_positions'] == 3\n"
          "assert counts['query_gap_columns'] == 1 and counts['reference_aligned_positions'] == 4",
 'runs': 'python'}
