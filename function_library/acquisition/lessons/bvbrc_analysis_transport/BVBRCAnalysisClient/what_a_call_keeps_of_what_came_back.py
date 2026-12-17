LESSON = {'topic': 'Keeping what an outside service sent as the bytes it sent, with the request that was sent, before '
          'anyone reads or judges it',
 'use_when': 'fetching from or calling an outside service whose reply will be decoded, graded or relied on '
             'later, and the reply, its headers, how complete it is and how long it took must stay available '
             'as they were; or deciding whether a transport should decode, retry or interpret what it '
             'fetches',
 'files': ('task.py',),
 'says': 'A transport that only moves bytes keeps them: every operation of BVBRCAnalysisClient (rpc, '
         'task_log, task_info, download, upload) returns one SourceSnapshot holding the address, what was '
         'asked (operands naming the kind of operation and its arguments), the time, the content exactly as '
         'received, its media type, and a transport record: the status, the headers (both by lower-cased '
         'name and in the order they came; the secret ones redacted, see the lesson on the login), the '
         'address finally reached, the request as sent (method, address, headers, body length and sha-256 of '
         'the body), whether the body is complete, how many bytes arrived and the seconds from sending to '
         "the end of the body, labelled as the client's own turnaround. It does not decode the reply, judge "
         'it, retry or poll: decoding the native reply, knowing which task or object is meant and grading '
         'belong to the caller. What went wrong is kept in the same form. An HTTP error status still has its '
         'body kept, with http_error_response true, and travels on the AcquisitionError that is raised (code '
         'bvbrc_http_<status>, snapshot attached). A redirect is never followed, so a 3xx reply is kept as '
         'it is and raised as bvbrc_redirect_not_followed; the caller sees where it pointed and decides. A '
         'body that could not be read to its end (the connection broke, the bytes received differ from a '
         'Content-Length that no Transfer-Encoding explains, or more bytes came than the byte limit allows) '
         'keeps the bytes that did arrive (at most the byte limit, when one was given), sets body_complete '
         'false with the reason, and raises bvbrc_response_body_incomplete (bvbrc_response_byte_limit for '
         'the limit). Completeness is therefore a recorded fact of the snapshot and is never assumed from '
         'the absence of an error. The fixed number here is the default timeout of 90 seconds, a guard on '
         'one request that the caller replaces through the constructor (finite and positive, or ValueError); '
         'no Episode decision turns on it. The byte limit of a download is not fixed here: the caller must '
         'give it (see the lesson on requests that are checked before anything is sent).',
 'shows': 'from function_library.acquisition.bvbrc_analysis_transport import BVBRCAnalysisClient\n'
          '\n'
          "client = BVBRCAnalysisClient({'Workspace': 'https://example.org/ws'})\n"
          'try:\n'
          "    client.task_log('task1', 'stdout')\n"
          'except Exception as error:\n'
          "    assert error.code == 'bvbrc_native_endpoint_unconfigured' and error.snapshot is None",
 'runs': 'python',
 'seen_in': (('acquisition/gene_context_evidence_acquisition.py',
              'SourceSnapshot and AcquisitionError are the forms the transport fills; '
              'PublicClients._read_bounded_response is the bounded read it uses for a download and keeps '
              'what was observed'),
             ('jobs/bvbrc_job_route.py',
              'the route calls rpc and download and decodes the content itself (decode_rpc_response); '
              'refusal() reads the kept error body of an HTTP failure')),
 'leads_to': (('acquisition/lessons/bvbrc_analysis_transport/BVBRCAnalysisClient/a_send_that_got_no_answer_is_unknown.py',
               'what the transport says of a request whose answer never came, which no snapshot can hold'),
              ('acquisition/lessons/bvbrc_analysis_protocol/decode_rpc_response/accept_a_reply_only_when_it_answers_the_request.py',
               'how the caller decodes the kept bytes, the work this transport leaves to it, into a value '
               'only when the reply answers the request'),
              ('acquisition/lessons/evolutionary_history_evidence_acquisition/SourceSnapshot/a_lookup_hands_back_what_was_asked_and_the_bytes_as_they_came_read_under_the_callers_limit_with_their_completeness_recorded.py',
               'the same record made by the public clients, with the bounded read and each of its byte '
               'counts explained in full'))}
