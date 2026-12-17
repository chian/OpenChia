LESSON = {'topic': 'The order in which the hits of a graded sequence search are named: highest bit score first, ties by '
          'accession',
 'use_when': 'giving a search fetch an order for its hits when the search is read for the features of the searched '
             'sequence, so that the strongest similarity comes first and equal scores are put in a fixed order',
 'files': ('task.py',),
 'says': 'hits_by_bit_score(report, grading, length) returns [(accession, bit score)] for the hits of the graded '
         'sheet, sorted by bit score from highest and, where scores are equal, by accession. It reads only the '
         "grader's own facts of each hit (the accession of its first description and its maximum bit score), "
         'whatever the program of the search; report and length are in the signature because a fetch calls an order '
         'with them and are not used. Pass it as the order of the fetch-and-grade of a search read for features; a '
         'search read only for organisms is fetched without it. Ordering by bit score and breaking ties by accession '
         'is a plain fixed order, not a decision of an Episode.'}
