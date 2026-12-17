LESSON = {'topic': 'Adding the gap columns of the two strings, absent when either is unknown',
 'use_when': "an alignment's counts are held per string and a total of gap columns is needed for a report or a ratio",
 'files': ('task.py',),
 'says': "total_gap_columns(counts) adds the query's gap columns to the reference's gap columns from a counts "
         'dictionary and gives back the sum, or None when either of the two is None. A missing count stays missing '
         'instead of being read as zero, so a total is never reported for an alignment whose gaps were not measured. '
         'Counts from reported_column_measurements carry None for both, so this gives None for them.',
 'shows': 'from function_library.tools.alignment_correspondence import total_gap_columns\n'
          "assert total_gap_columns({'query_gap_columns': 1, 'reference_gap_columns': 2}) == 3\n"
          "assert total_gap_columns({'query_gap_columns': 1, 'reference_gap_columns': None}) is None",
 'runs': 'python'}
