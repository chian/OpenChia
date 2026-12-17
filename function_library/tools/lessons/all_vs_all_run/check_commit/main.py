LESSON = {'topic': 'The one check of a commit_clustering call',
 'use_when': 'validating that what a model asks to hand in for grading is a held working result of the right kind',
 'files': ('task.py',),
 'says': 'check_commit(call, *, reader) returns [] when clusters_ref is a held sequence_clusters product, and '
         'otherwise one problem on the field clusters_ref, with the code data_product_not_held or '
         'data_product_kind_mismatch. It checks nothing else: any held clustering may be committed, whatever its '
         "tuning, and whether it is the best of the tries is the model's decision. Use it for the tool that turns a "
         'working result into the graded one.'}
