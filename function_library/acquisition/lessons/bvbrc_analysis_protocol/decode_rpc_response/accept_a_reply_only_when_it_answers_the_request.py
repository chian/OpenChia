LESSON = {'topic': 'Decoding a reply from a service: it yields a value only when the envelope, the id, the HTTP '
          'status and the result all agree with what was asked',
 'use_when': 'reading a response that was kept as bytes, where a gateway error page, a reply to another '
             'request, a native error or a number that cannot be held exactly could otherwise pass as an '
             'answer',
 'files': ('task.py',),
 'says': 'The point: decode_rpc_response takes the kept content (bytes or text, never a URL or an already '
         'parsed value), the method and id that were sent and the HTTP status, and returns exactly {status, '
         'value, native, diagnostics}. The status is "ok" only when no diagnostic was raised; the value is '
         'then the single item of the result list, and in every other case the value is None. native always '
         'holds the whole parsed document when the content was JSON, error object included, so nothing the '
         'service said is dropped.\n'
         '\n'
         'What makes a reply unusable, each as its own code: an HTTP status outside 200 to 299 '
         '("http_error", kept apart from "native_rpc_error" so a gateway page is not read as the service '
         'refusing the method); content that is not JSON; a number the float type cannot hold, such as an '
         'overflow or a nonzero value that would shrink to zero ("unrepresentable_json_number", so no '
         'invented measurement); a constant like NaN; a duplicated member of an object; an envelope with '
         'neither or both of the version "1.1" and the "jsonrpc" 2.0 markers; an id that is absent or '
         'differs from the one sent in value or in type (the string "1", the number 1, true and null are '
         'never interchanged); a method named in the reply that differs; a result and an error both present; '
         'neither present; or a result that is not a list of exactly one item. A version 1.1 reply may carry '
         'error: null beside a result; in version 2.0 the two are exclusive.\n'
         '\n'
         'What the caller does with it: a reply that is not "ok" carries its diagnostics, and the caller '
         'turns them into its own failure. A gateway page that answers with HTTP 403 is the case the HTTP '
         'check is for: the reply then yields http_error and invalid_json and never native_rpc_error, so the '
         'reply establishes nothing about the login or the application. A parsed reply also does not prove '
         'that the request that was sent was the one prepared, or that the whole body arrived: the transport '
         'keeps those.\n'
         '\n'
         'When to use it: any exchange where a kept reply is judged later, or where the same reply may be '
         'decoded again. Where the service gives a plain file or a streamed body and no envelope, there is '
         'nothing to correlate and it does not fit.\n'
         '\n'
         'Fixed numbers: HTTP status must lie between 100 and 599 to be a status at all and between 200 and '
         "299 to be success; they are the definition of HTTP, not an Episode's choice.",
 'shows': 'from function_library.acquisition.bvbrc_analysis_protocol import decode_rpc_response\n'
          '\n'
          "page = decode_rpc_response('<html>denied</html>', method='AppService.query_tasks', "
          "request_id='a', http_status=403)\n"
          "assert page['status'] == 'invalid' and page['value'] is None\n"
          "assert [item['code'] for item in page['diagnostics']] == ['http_error', 'invalid_json']\n"
          'wrong = decode_rpc_response(\'{"version": "1.1", "id": "b", "result": [1]}\', '
          "method='AppService.query_tasks', request_id='a', http_status=200)\n"
          "assert wrong['status'] == 'invalid' and wrong['diagnostics'][0]['code'] == 'response_id_mismatch'",
 'runs': 'python',
 'seen_in': (('jobs/bvbrc_job_route.py',
              '_request(): any status but ok becomes a refusal carrying the diagnostics; the value is read '
              'only from an ok decode'),),
 'leads_to': (('acquisition/lessons/bvbrc_analysis_protocol/prepare_rpc_request/check_before_send_and_read_against_sent.py',
               'the whole protocol path this decoding is one step of, from the checked request to the rows '
               'read from the reply'),
              ('acquisition/lessons/bvbrc_analysis_protocol/parse_task_records/two_shapes_one_projection_and_missing_is_unknown.py',
               'what is done with the value once the reply is accepted: task records of two shapes read into '
               'one set of fields'),
              ('acquisition/lessons/bvbrc_analysis_transport/BVBRCAnalysisClient/what_a_call_keeps_of_what_came_back.py',
               'where what a decoded reply cannot prove is kept: the bytes as received, the request as sent '
               'and whether the body came whole'))}
