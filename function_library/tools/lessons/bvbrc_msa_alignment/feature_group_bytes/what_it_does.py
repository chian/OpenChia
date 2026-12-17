LESSON = {'files': ('task.py',),
 'says': 'feature_group_bytes(plan) gives the ASCII bytes of the closed JSON {feature_ids: [...]}, the feature ids '
         "of the plan's hits in plan order. The service creates a feature group from it (group.json) and reads the "
         "hits' sequences itself; the target goes in beside it as pasted FASTA. Because the bytes depend only on the "
         'plan, the same commission always gives the same file.',
 'topic': 'the feature group of an alignment plan, as the closed JSON the job is given',
 'use_when': "staging the sequences of an alignment as the database service's own feature group, so that the service "
             'reads them and none is fetched'}
