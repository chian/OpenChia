LESSON = {'topic': 'The unit that is one try of a clustering: tuned, kept as a working result, never graded',
 'use_when': 'a tool the model may run many times to tune a clustering, where only one of the results is later '
             'handed in for grading',
 'files': ('task.py',),
 'says': 'cluster(ctx, resource_id, matrix_ref, inflation, contrast, commission, per_candidate) builds the '
         'score-ratio graph of the matrix under the contrast, runs mcl on it at the inflation as one job, adds each '
         'sequence mcl left out (one with no edge is a cluster of its own, since mcl reads edges) and keeps the '
         'clusters as a sequence_clusters product whose settings are the tuning and the hash of the mcl program. It '
         'returns the clusters_ref, the facts of the clustering (cluster_facts, with edges_kept and edge_count) and '
         'same_as_held, which is True when the same partition was already held under another tuning; a partition '
         'already held is not recorded again, so the same tuning of the same matrix gives the same clustering and '
         "one product. Nothing is graded and nothing reaches the parent's credit. A failed job is job_not_accepted, "
         'job_not_fetched or mcl_exit_nonzero. Use it for a step the model repeats with changed settings, shown the '
         'facts of each try; commit_clustering is the step that hands one in.'}
