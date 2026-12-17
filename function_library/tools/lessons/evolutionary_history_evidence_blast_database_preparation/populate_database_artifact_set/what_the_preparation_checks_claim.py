LESSON = {'topic': 'Which checks a preparation record carries, and what they do not say',
 'use_when': 'an Episode must decide what a recorded database preparation does and does not establish',
 'files': ('task.py',),
 'says': 'The checks and failures derived by populate_database_artifact_set are about custody, execution and '
         'family shape only: whether the command succeeded, whether the files each prefix needs are present '
         'among the supplied outputs, and whether the native metadata is consistent with the request and '
         'with itself. The family members it looks for are necessary native members and never proof of '
         "complete capture: completeness comes only from the original producer's closed inventory. It makes "
         'no native integrity check and no search, and compatibility stays "unverified". A record with '
         'failures is still a valid record: the failures are what a later decision reads. Metadata values '
         'marked as approximate by the native source are not held to equality with other values for the same '
         'field.',
 'seen_in': ('tools/gene_context_evidence_blast_database_preparation.py', 'tools/makeblastdb_artifacts.py')}
