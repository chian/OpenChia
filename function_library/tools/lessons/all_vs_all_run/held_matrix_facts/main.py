LESSON = {'topic': "The facts of each held matrix's score ratios, shown before the first try",
 'use_when': "showing a model the shape of the data it will tune on (a distribution of scores, each candidate's "
             'internal and to-target similarity) before it chooses its first tuning',
 'files': ('task.py',),
 'says': 'held_matrix_facts(reader, members) gives, for each held sequence_similarity_matrix product, its matrix_ref '
         "and the matrix facts of its score-ratio graph (the pairs and those with an alignment, the ratios' minimum, "
         'percentiles and maximum, and for each candidate the median ratio within its own sequences and to the '
         'target), with members from set_members. These are the numbers each percentile contrast cuts at, so a first '
         'choice of contrast and inflation can rest on what the matrix is and not on a guess. It reads the held '
         'products and recomputes; nothing is stored.'}
