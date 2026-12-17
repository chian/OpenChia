LESSON = {'topic': 'Checking a saved record of a prepared BLAST database against the relationships it must keep',
 'use_when': 'a record of prepared sequence-search material was saved or handed on, and an Episode must be sure that it '
             'is exactly what its own operation, files, receipts and documents give, before relying on it',
 'files': ('task.py',),
 'says': 'validate_blast_preparation_relationships(record) refuses a record whose version is not the prepared-database '
         'artifact set, and otherwise runs the shared shape check and the relationship check of the common contracts, '
         'returning a detached copy of the record. The relationship check rebuilds what the record claims (its '
         'dependencies, detail, checks and failures) from the same facts that built it and refuses the record where a '
         'part differs or is missing, so a record edited by hand, or one that leaves out a failure the facts imply, '
         'does not pass. It also refuses a record that says its compatibility is validated, because nothing here '
         'attaches validator evidence. Use it on any record read back from a file or received from another Episode; '
         'a record just built by populate_blast_preparation_artifact_set has already been through it.'}
