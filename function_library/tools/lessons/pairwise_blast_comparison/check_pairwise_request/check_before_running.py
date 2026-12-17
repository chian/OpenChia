LESSON = {'topic': 'Check a pairwise comparison request before anything runs, and say what to choose instead',
 'use_when': 'an Episode lets its model fill out a small request for one sequence comparison and the request must be '
             'refused with a fix list before a job is made',
 'files': ('task.py',),
 'says': 'check_pairwise_request(request, sequences=, scope_subjects=, resources=) gives back a list of problems, '
         'one per field at fault, each with a code and, where there is a choice, choose_from; an empty list means '
         "the request can run. It refuses a query that is not a subject of the Episode's scope, a reference that is "
         'the query itself, a program that does not compare the molecule of the query with the molecule of the '
         'reference (blastp protein against protein, blastn nucleotide against nucleotide, blastx nucleotide against '
         'protein, tblastn protein against nucleotide, tblastx nucleotide against nucleotide; the problem names both '
         'molecules and lists the programs that do), and a resource that is not local. Use it as the one check of a '
         'comparison tool, so that a bad request makes no unit and the model corrects the request from the choices '
         "it is given; the request's references are expected to be already bound by the caller's schema to the "
         'sequences and resources held, since this function indexes them directly and raises KeyError for a name it '
         'does not hold. It takes nothing away from the model that a program-by-molecule table does not: the '
         'molecule table only says which programs can compare the two sequences, and the model still picks among '
         'them.'}
