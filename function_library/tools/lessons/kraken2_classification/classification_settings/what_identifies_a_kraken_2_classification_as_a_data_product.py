LESSON = {'topic': 'classification_settings: the closed JSON that says which program and which index made a classification',
 'use_when': 'the output of a classifier is labelled as a data product and a later reader must tell which program, '
             'index and index version made it',
 'files': ('task.py',),
 'says': "classification_settings(manifest) gives {'program': 'kraken2', 'index': name, 'index_version': version} "
         "from the index's manifest. The thread count and the memory mapping are left out because they do not change "
         'the result. The same value is written into the recorded request, the grading and each labelled data '
         'product, so the settings of a result are the same wherever it is read.'}
