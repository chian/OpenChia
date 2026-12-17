LESSON = {'topic': 'Requests that are checked in full before any byte is sent, and built from their operands alone, '
          'so that the same operands give the same bytes and the same hash',
 'use_when': 'writing the part that sends requests to an outside service when a malformed request should '
             'never leave, the recorded request must be comparable with another by its hash, a download must '
             'be bounded by a limit the caller gives, or a large upload should not be copied into a second '
             'body',
 'files': ('task.py',),
 'says': 'Each operation refuses with ValueError, before any connection is made, what cannot be a valid '
         'request. The endpoints must be a non-empty dict whose keys are names from AppService, Workspace '
         'and Minhash, each an http or https address with no fragment, no user or password and no query. rpc '
         'takes a request already prepared by the protocol module and prepares it again: it must have '
         'exactly the four fields version, method, params and id and equal what prepare_rpc_request makes of '
         'its method, params and id, or it is refused (conflict), so a request that was altered after '
         'preparation never goes out; the namespace to call is the part of the method before the dot, and '
         'the body is compact JSON with sorted keys and NaN refused. task_log and task_info take a task name '
         'with no path characters, and a file from a closed list (stdout and stderr for the first; those and '
         'job_result_id and job_result_folder for the second, which also limits the task name to letters, '
         "digits, underscore and hyphen). download requires the caller's byte limit (a positive int) and may "
         'take a (start, end) range; the limit bounds what is kept, so the caller sets it from what it knows '
         'of the object (the route passes the size the service listed). upload takes bytes and a plain '
         'filename, builds a multipart body whose boundary is derived from the sha-256 of the filename and '
         "the content's own sha-256, so equal inputs give an equal body, refuses if that boundary occurs in "
         'the content, and sends the three pieces (opening, content, closing) in turn with the length and '
         'hash computed beforehand, so a large file is not copied into a second whole body. The request '
         "record keeps the body's length and sha-256, and the operands keep the input's sha-256 and size. "
         'These checks refuse; they do not rewrite a request into a nearby valid one. The job route sends '
         "with rpc and download; a designer takes task_log or task_info where a submitted task's own stdout "
         'and stderr (or, with task_info, the reference of its result object and folder) are to be read, and '
         'upload where a file is to be put at a workspace node, as the other operations of the same '
         'transport.',
 'shows': 'from function_library.acquisition.bvbrc_analysis_transport import BVBRCAnalysisClient\n'
          '\n'
          "client = BVBRCAnalysisClient({'AppService': 'https://example.org/app'})\n"
          "for call in (lambda: client.download('https://example.org/file', max_bytes=0),\n"
          "             lambda: client.task_info('a/b', 'stdout'),\n"
          "             lambda: client.upload('https://example.org/n', 'text', filename='a.txt')):\n"
          '    try:\n'
          '        call()\n'
          '    except ValueError:\n'
          '        pass\n'
          '    else:\n'
          "        raise AssertionError('refused before any send')",
 'runs': 'python',
 'seen_in': (('acquisition/bvbrc_analysis_protocol.py',
              'prepare_rpc_request is what rpc runs a prepared request through again and compares'),
             ('jobs/bvbrc_job_route.py',
              'the route prepares each request with prepare_rpc_request, sends it with rpc, and calls '
              'download with max_bytes from the size the service listed')),
 'leads_to': (('acquisition/lessons/bvbrc_analysis_transport/BVBRCAnalysisClient/what_a_call_keeps_of_what_came_back.py',
               'what the transport keeps of a request that did go out and of the reply that came back'),
              ('acquisition/lessons/bvbrc_analysis_protocol/prepare_rpc_request/check_before_send_and_read_against_sent.py',
               'the pure check rpc runs a prepared request through again, and the rest of the protocol path '
               'that reads the reply'))}
