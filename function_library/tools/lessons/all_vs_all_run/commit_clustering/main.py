LESSON = {'topic': 'The unit that grades one held clustering and makes it the source the parent reads',
 'use_when': 'handing in one of several working results for grading, so that what the parent reads is the one graded '
             'test of the commission',
 'files': ('task.py',),
 'says': 'commit_clustering(ctx, clusters_ref, commission, per_candidate) is the only step that grades. It reads the '
         'held clustering back with its tuning, adds singletons for the sequences with no cluster, grades it into '
         "the cluster sheet with grade_clustering (for each candidate, the share of its sequences in the target's "
         'cluster), keeps the grading artifact as a tool_grading_sheet product, and records a source of provider '
         'all_vs_all over the clusters whose version is mcl:inflation:contrast and whose operand is the query. It '
         'returns the source_ref, the inflation, the contrast, cluster_count and target_cluster_size. It is not '
         'asynchronous and runs no job. It is the one graded test of the commission, and the grading is done by this '
         "code on that call. Which of the tries to commit is the model's choice; the task combines this call with "
         'the settling of the annotations in one unit.'}
