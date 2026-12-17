LESSON = {'topic': 'The database size a covariance-model search is scored against',
 'use_when': 'a search for structured RNA families needs the database-size value that makes its E-values comparable '
             "with the family database's own definition",
 'files': ('task.py',),
 'says': "z_megabases(length) is twice the query's length in nucleotides, divided by a million: the nucleotides "
         'searched, in millions, counting both strands, as the family database defines the value passed to the '
         "program's -Z option. It is used for every scan so that the E-values a scan reports mean what the "
         "database's documentation says they mean; the same value is recorded in the scan's settings. It is "
         "arithmetic with no choice in it: the length is the query's, and the factor of two is the two strands."}
