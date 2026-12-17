LESSON = {'topic': 'The role a captured file of a job takes in the qualified context',
 'use_when': 'an Episode turns captured file rows into the occurrences of a context and must name each one '
             'by what it is used as',
 'files': ('task.py',),
 'says': 'vdb_utility_occurrence_role(job, row) returns the role the occurrence takes: a database file that '
         'the request names in database_lists becomes database_list, a manifest becomes database_manifest, a '
         'metadata manifest becomes database_metadata, and any other role is kept. Use it where occurrences '
         'are built from a capture, so a file the request reads as a list is told apart from the same kind '
         'of file that is only data.'}
