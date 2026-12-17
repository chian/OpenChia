LESSON = {'topic': 'Tries are working results that are never graded or credited; the model commits one held try, and '
          'only that one is graded and read by the parent',
 'use_when': 'several tuned attempts at one result are made and only the chosen one should count as '
             'evidence, so trying more must neither add to nor dilute what the parent reads',
 'files': ('task.py', 'credit.py', 'messages/internal_summary.py'),
 'says': 'Keep the attempts apart from the result handed up. A try is kept as a clustering product and its '
         'facts are shown to the model, but it is not graded and earns no credit; only the clustering the '
         'model commits is graded, and only a committed clustering is a test the parent reads. So another '
         'tuning can neither add to nor dilute what the parent reads, and the model is free to look for the '
         'tuning that best shows where the target falls among the candidates. commit_clustering is offered '
         'whenever a clustering is held, after one try or many, and any held clustering may be committed: '
         'when to commit, and which, is decided by the model in task.py, never by a rule in code such as a '
         'required number of tries; what a commit is worth in credit reaches the decision only as '
         'information. The commit is worth the same whatever the clustering shows, and since a clustering '
         'exists only once the database and the matrix are held, the first commit brings the credit to its '
         'target and the stop rule ends the run on that go: a run commits exactly one clustering. Tries '
         "still spend goes: each adds 0, and goes that add nothing bring the stop rule's forecast down, so a "
         'run whose model keeps trying without committing ends with nothing committed. That is the part not '
         "to copy: here the grading, and with it the credit, waits on the model's commit, and nothing that "
         'must happen for credit to be earned should wait on a choice. Built anew, each try is graded by '
         'code on the go that made it, and the parent reads the tries as tests of one dataset, as its sheet '
         'already does (grading/differential_credit.py: a replicate earns nothing and a better clustering '
         'only what it adds above the best), so trying more still does not dilute what it reads. That a try '
         'earns no credit belongs to this Episode, whose progress is its short list of products; where an '
         'Episode needs finer feedback than better or not, working through more candidates may earn.',
 'leads_to': (('episodes/lessons/gene_annotation/graded_or_handed_in_by_code_where_the_result_arrives.py',
               'the design to build anew: whatever must be graded before it can earn is graded by code on '
               'the go that brings the result, never on a choice of the model'),
              ('grading/lessons/differential_credit/differential_credit/re_analyses_of_held_data_earn_only_what_they_add.py',
               'how the parent can read several clusterings of one search as tests of one dataset: together '
               'they earn only their best, so a replicate earns nothing and a better clustering only its '
               'margin'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/all_vs_all/the_commit_go_grades_and_settles_by_code.py',
               'what the commit go does: the grading onto the cluster sheet, the settling of the '
               'annotations, and how the parent adds the sheet into its scores'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/all_vs_all/stop_when_the_list_is_done_or_stops_paying.py',
               'why a run that keeps trying without committing ends unfinished: goes that add nothing bring '
               "the completion stop's bound down to its cost"))}
