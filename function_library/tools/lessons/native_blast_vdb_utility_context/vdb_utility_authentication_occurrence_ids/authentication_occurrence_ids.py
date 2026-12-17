LESSON = {'topic': 'Which captured files must have their bytes supplied for authentication',
 'use_when': 'an Episode that is to authenticate a context must first fetch the bytes of the files that '
             'authentication reads and no others',
 'files': ('task.py',),
 'says': 'vdb_utility_authentication_occurrence_ids(capture) returns the set of occurrence ids that '
         'authenticate_vdb_utility_context needs the bytes of: the selected documents, the manifest of every '
         'database, the lists (entry batches, database lists and requested lists), and the alias files that '
         'a declared dependency points to. The binary data of the databases is not in it: it stays known by '
         'hash only. Use it to decide what to read, so that nothing larger than needed is read.'}
