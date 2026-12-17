LESSON = {'topic': 'Reading the job id and the wait time out of the reply to a remote BLAST submission',
 'use_when': 'an Episode submits a sequence search to a remote search service and must keep the job id it was given '
             'to poll or to check a later result against',
 'files': ('task.py',),
 'says': 'submission(content) takes the reply bytes of a submission and returns (rid, rtoe): the job id from the '
         "line RID = ... and, when a line RTOE = ... is there, the service's estimate of seconds to wait, else None. "
         "It raises ValueError('blast_submission_rid_missing') when no job id is found, so a reply with no job id "
         'never becomes an empty id. Use it once per submission and keep the id: a later result is checked against '
         'it. The wait time is an estimate the service gives and is not a limit set here.',
 'shows': 'from function_library.tools.blast_search import submission\n'
          "assert submission(b'RID = ABC123\\nRTOE = 18\\n') == ('ABC123', 18)\n"
          "assert submission(b'RID = X1') == ('X1', None)",
 'runs': 'python'}
