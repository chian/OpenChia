LESSON = {'topic': 'The name a search is filed under in the estimate table',
 'use_when': 'an Episode that runs a long external job and wants later runs of the same kind of job to learn how '
             'long it took, so the estimate table must file each job under a kind that names the service, the '
             'database and the program',
 'files': ('task.py',),
 'says': 'search_kind(program, database) gives the text "bvbrc_blast:bvbrc_homology:<database>:<program>". Every '
         'estimate row, every learned statistic and the handoff record of a launch carry this kind, so a search is '
         'compared only with earlier searches of the same service, database and program; held_searches also finds '
         'the searches of this module among the job rows by its "bvbrc_blast:" start. Use it whenever you read or '
         'write the estimate table for this kind of search, so the reader and the writer cannot disagree on the '
         'name.'}
