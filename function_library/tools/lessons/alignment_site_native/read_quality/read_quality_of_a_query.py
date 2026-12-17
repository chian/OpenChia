LESSON = {'files': ('task.py',),
 'says': 'read_quality(store, query_ref) returns the pair (quality text, declared encoding) of the original read '
         "member a read-subject query is bound to, reading its quality component over the query's length; the "
         'quality is None when the read carries none. For a query that is not a read subject it returns (None, '
         "'unspecified'). Use it when grading the sites of a mapping of reads, so that each site can carry the "
         'quality of the base it rests on; other alignments have no read and need no quality.',
 'topic': 'Read quality of a query',
 'use_when': 'getting the base qualities of a sequencing read that was used as the query of a mapping'}
