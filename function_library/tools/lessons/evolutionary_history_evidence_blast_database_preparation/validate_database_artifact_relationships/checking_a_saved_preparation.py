LESSON = {'topic': 'Checking a saved database record, and refusing one that has dropped a failure',
 'use_when': 'an Episode reads back a preparation record and must confirm it is whole and has not lost the '
             'problems that were found when it was made',
 'files': ('task.py',),
 'says': 'validate_database_artifact_relationships(record) gives back the validated record without opening '
         'any file. A record of the preparation kind goes to validate_blast_preparation_relationships. For '
         'the other kind it checks the shape, that no path and no artifact reference names two different '
         "files (by digest and size), and then recomputes the checks and failures from the record's own "
         'facts: every recomputed check and failure must already be in the record, or it raises '
         'preparation_observation_conflict or preparation_failure_missing. So a record may carry more '
         'findings than are recomputed, but cannot leave one out. Call it on any record before projecting or '
         'relying on it.',
 'seen_in': ('tools/gene_context_evidence_blast_database_preparation.py', 'tools/makeblastdb_artifacts.py')}
