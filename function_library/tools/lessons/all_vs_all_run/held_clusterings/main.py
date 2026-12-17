LESSON = {'topic': 'The clusterings already committed, each with the commission it answers',
 'use_when': 'a parent that must know which datasets a child has already graded, and with what tuning, before it '
             'commissions more',
 'files': ('task.py',),
 'says': 'held_clusterings(reader) gives one row for each held source of provider all_vs_all: its source id, the '
         "query, the commission's identity (search_ref, candidates, per_candidate) and the tuning and facts of the "
         'clustering (inflation, contrast, cluster_count, target_cluster_size), all read from the grading kept with '
         'the source. It expects exactly one grading entry for each such source and raises otherwise. Use it to show '
         'a parent what is already held and to keep a commission from being repeated; commission_keys turns it into '
         'the identities to compare.'}
