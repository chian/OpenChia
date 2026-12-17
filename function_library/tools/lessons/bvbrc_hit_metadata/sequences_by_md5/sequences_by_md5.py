LESSON = {'topic': 'Protein sequences fetched by the md5 a hit feature carries, checked against that md5',
 'use_when': 'an Episode holds hit features from BV-BRC (their aa_sequence_md5) and needs the protein sequences '
             'themselves, for example to build a database or an alignment from the hits',
 'files': ('task.py',),
 'says': 'sequences_by_md5(md5s) asks the public data service (no login) for the feature_sequence records whose md5 '
         'is among the given ones, once for each distinct md5, in batches of 100 at least 10 seconds apart. It gives '
         'back {sequences: {md5: sequence}, requests, failures, responses}. A sequence is kept only when the md5 of '
         'its text is the md5 it was asked for; otherwise it raises ValueError naming the md5, so a wrong sequence '
         'is never handed on. An md5 the service did not return is absent from sequences, and a failed request '
         'leaves its code in failures, so the caller compares what it asked for with what came back and decides '
         'what absence means. The batch size and spacing are the tool\'s own paging and pacing toward an outside '
         'service, and no decision of an Episode turns on them. It makes network requests.'}
