LESSON = {'topic': 'The program and database pairs an Episode may offer',
 'use_when': 'an Episode that lets a model choose a search program and a database, and must offer only pairs where '
             'the database holds what the program searches',
 'files': ('task.py',),
 'says': "combinations(databases=PRECOMPUTED_DATABASES) gives every (program, database) pair in which the database's "
         'unit (amino acids or nucleotides) is the unit the program searches, programs in sorted order. Pass the set '
         'of databases the Episode searches (the protein set by default, or the nucleotide set); the pairs follow '
         'from it. learned_statistics is keyed by exactly these pairs, so what a decision shows and what it may '
         'choose agree.'}
