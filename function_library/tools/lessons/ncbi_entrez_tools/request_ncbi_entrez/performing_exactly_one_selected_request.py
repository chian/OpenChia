LESSON = {'topic': 'Carrying out one validated Entrez request through a bounded transport and keeping what the response '
          'really was',
 'use_when': 'the single network step of a retrieval is run, and what was recorded must be exactly what was sent and '
             'received, with a contradiction between the two kept rather than smoothed over',
 'files': ('task.py',),
 'says': "request_ncbi_entrez(client, arguments) checks the arguments against the tool's schema, builds the one "
         "request they select, and runs it through the client's bounded HTTP call with the byte limit and timeout, "
         'and with redirects only as the request spec says. It gives back the response snapshot. Its one piece of '
         "care: the snapshot's recorded request is replaced by the caller's arguments only when the request the "
         'transport actually recorded equals the request that was built; when it does not, or the snapshot is not '
         'one, the snapshot is passed on untouched and the later check rejects it, so a request is never relabelled '
         'to look as selected. When the transport fails with a snapshot attached, the same rule is applied to that '
         'snapshot before the failure is raised again. It needs a client with that HTTP call and a network, so it is '
         'not shown here.'}
