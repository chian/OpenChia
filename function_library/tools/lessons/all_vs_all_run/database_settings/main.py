LESSON = {'topic': 'The settings of the prepared database product',
 'use_when': 'recording the settings of a prepared search database so that the same set and the same build are '
             'recognised as the same product',
 'files': ('task.py',),
 'says': "database_settings(commission, per_candidate) gives the set's settings plus tool makeblastdb, molecule "
         'protein, parse_seqids True and db_version 5, the version of the database format asked for, the same values '
         'the build job is given. Use it for the product of the build step; the matrix settings extend the same set '
         'settings with the search that was run.'}
