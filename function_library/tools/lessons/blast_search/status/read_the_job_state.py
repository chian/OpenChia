LESSON = {'topic': "Reading the state of a remote BLAST job from the service's status reply",
 'use_when': 'an Episode polls a remote search service for a submitted job and must tell waiting from finished, '
             'failed, or finished with no hits',
 'files': ('task.py',),
 'says': "status(content) takes the reply bytes of a status request and returns {'status': one of WAITING, READY, "
         "FAILED, UNKNOWN, 'has_hits': True or False from ThereAreHits=yes or no, or None when the reply does not "
         "say}. A reply with no Status= line raises ValueError('blast_status_invalid'), so an unreadable reply is "
         'never taken for a state. READY with has_hits False is a finished search that found nothing, which is a '
         "result and not a failure. How often to poll, and how long to wait, are the caller's: this reads one reply.",
 'shows': 'from function_library.tools.blast_search import status\n'
          "assert status(b'Status=READY\\nThereAreHits=yes\\n') == {'status': 'READY', 'has_hits': True}\n"
          "assert status(b'Status=WAITING') == {'status': 'WAITING', 'has_hits': None}",
 'runs': 'python'}
