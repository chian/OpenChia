LESSON = {'topic': 'Qualifying alignment counts a program reported, with no alignment to check them against',
 'use_when': "the only evidence of an alignment's columns is the counts a search program printed (length, "
             'identities, positives, gaps), not the aligned strings, and those counts must be used only as far as '
             'they are consistent',
 'files': ('task.py',),
 'says': 'reported_column_measurements(alignment_columns=, identical_positions=, positive_positions=, gap_columns=) '
         'gives back (measurements, issues). The measurements hold the alignment length, the paired positions '
         '(length minus gap columns, when the gap count fits inside the length) and the identical positions; every '
         'per-string count is None because reported counts do not say which string held a gap. A count that cannot '
         'hold (identities or gaps or positives above the length, identities above the paired columns) is written to '
         'the issues list as a code, and an impossible identity count is dropped to None rather than kept; positives '
         'above the paired columns, or below the identities, are reported as issues but kept. A negative or '
         "non-integer count raises ValueError. Use it for evidence that is a program's own report; where the strings "
         'exist, count them with count_literal_alignment_columns, which cannot disagree with itself.',
 'shows': 'from function_library.tools.alignment_correspondence import reported_column_measurements\n'
          'measured, issues = reported_column_measurements(alignment_columns=10, identical_positions=7, '
          'positive_positions=8, gap_columns=2)\n'
          "assert measured['paired_positions'] == 8 and measured['identical_positions'] == 7 and issues == []\n"
          'measured, issues = reported_column_measurements(alignment_columns=10, identical_positions=12, '
          'positive_positions=None, gap_columns=2)\n'
          "assert measured['identical_positions'] is None and issues[0]['code'] == "
          "'reported_count_exceeds_alignment_length'",
 'runs': 'python'}
