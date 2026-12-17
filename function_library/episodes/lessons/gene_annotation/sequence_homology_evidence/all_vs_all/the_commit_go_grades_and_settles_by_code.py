LESSON = {'topic': "The commit's own unit grades the clustering onto a sheet by library code and settles the parent's "
          "annotations; the parent's code adds the sheet into a subscoring sheet and its scoring sheet",
 'use_when': "a child's result must be graded before anyone can count it, and the grade should be made by "
             "code in the same go, on a scale the parent's other tests share, so the parent can add it into "
             'its sheets without a model judging it',
 'files': ('task.py', 'credit.py', 'messages/final_to_parent.py'),
 'says': 'Grading is done by library code inside the unit that commits, on that go, and no model grades. '
         "commit_clustering puts the clustering through the cluster sheet's grader: every member of the set "
         'in exactly one cluster (a sequence the clustering program left out becomes a cluster of its own; a '
         "mismatch raises), and for each candidate its size, how many of its sequences are in the target's "
         'cluster, and the share. It keeps the sheet as a grading artifact labelled as a data product and '
         'makes a source record of the commit: the one graded test the parent reads. In the same unit code '
         "settles the parent's annotations over every record held: one model call sorts the candidate names "
         "that may mean one function into groups, when some name is not yet sorted, and each target's two "
         'leading annotations that have no claims yet get them; those records go up with the graded ones. '
         'The test value is the share, 0 to 1, about 1 for a typical strong result, on the scale of the '
         "parent's other tests, so the parent's code can add it in: it reads each committed sheet as one "
         "test of the cluster kind with one measurement per candidate, a candidate's value on the cluster "
         'subscoring sheet is the sum of its values in such tests (the largest from the clusterings of one '
         'search), and the scoring sheet weighs that sheet, at 1.0, with the database-search, profile-scan '
         "and alignment sheets into each candidate's score, each weight chosen so that a typical strong "
         'result of its kind counts comparably. Grader, subscoring sheet and scoring sheet are three layers '
         'of code, each filling its own sheet. The database and the matrix are not graded: they are kept as '
         'labelled data products, for the next step to require and for the parent to hold.',
 'leads_to': (('grading/lessons/cluster_sheet/grade_clustering/the_share_that_clusters_with_the_target_with_the_count_behind_it.py',
               "the grader itself: each candidate's share of its sequences in the target's cluster, the "
               'count kept beside it, and when that test tells candidates apart'),
              ('tools/lessons/annotation_settling/settle_annotations/settling_after_a_unit_changed_the_candidates.py',
               'the settling run after the grading in the same unit: one model call that joins candidate '
               'names, and claims for the two leading annotations of each target'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/graders_add_into_subscoring_sheets_that_add_into_the_score.py',
               "the parent's side: how each committed sheet becomes one test on the cluster subscoring sheet "
               "and is weighed with the other kinds into each candidate's score"),
              ('grading/lessons/differential_credit/sheet_weight/one_scale_for_every_kind_of_test.py',
               "how the cluster sheet's weight of 1.0 is reached: each kind of test weighed by one over its "
               'typical strong value, derived from real runs and written beside the weights'),
              ('episodes/lessons/gene_annotation/graded_or_handed_in_by_code_where_the_result_arrives.py',
               'the whole path this commit is one case of: where a result arrives decides where code grades '
               'it, in the same step when that step holds all the grader reads, and how credit then reads '
               'what was graded'))}
