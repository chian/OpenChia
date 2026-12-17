LESSON = {'topic': 'The settings of the similarity matrix product',
 'use_when': 'recording the settings of a pairwise-similarity matrix so that a different search setting is a '
             'different product',
 'files': ('task.py',),
 'says': "matrix_settings(commission, per_candidate) gives the set's settings plus tool blastp, evalue 10 and the "
         'statement of what the score is: the bit score of the best alignment of the ordered pair. The E-value 10 is '
         "the one the search is run with, so what is recorded is what ran. 10 is BLAST's default: weak relatives are "
         "kept so that the matrix is as complete as BLAST makes it, and a pair's weakness is left to the clustering "
         'step (the score ratio and the contrast), not decided before it; no decision of the model turns on it. Use '
         'it for the product of the search step.'}
