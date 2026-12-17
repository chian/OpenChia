LESSON = {'topic': 'Talking to a service that speaks its own native calls: check the request before it is sent, read '
          'the reply against what was sent, and keep every native value as it came',
 'use_when': 'building the exchange with an outside service that takes native calls (a remote procedure call '
             'over HTTP) for starting analyses, polling tasks and moving files, where a wrong operand, a '
             'mismatched reply or a guessed field would be taken for a real result; deciding what code may '
             'check and fill in and what must be left to the service',
 'files': ('task.py',),
 'says': 'The point: put the whole protocol in pure functions that do no I/O and decide nothing about what '
         'to run. One function checks a request and returns it exactly as it will be sent; one decodes a '
         'reply that is handed to it as bytes or text; two read the record shapes inside a reply. The '
         'transport, which owns the network and keeps the bytes it sent and received, and the caller, which '
         'owns what to run and when, stay outside. Nothing here fetches, waits, retries or reads a clock, so '
         'every path can be tried on made-up input and a reply can be decoded again later from what was '
         'kept.\n'
         '\n'
         'The path. A caller builds the operands and calls prepare_rpc_request, which raises '
         'RPCValidationError for a request the service would not take and otherwise returns a detached copy '
         '{version, method, params, id}. The transport calls prepare_rpc_request on that request again and '
         'refuses to send one that differs from what the caller prepared, so what was checked is what goes '
         'out. The reply is kept as bytes and handed to decode_rpc_response together with the method, the id '
         'that was sent and the HTTP status; only status "ok" gives a value. The value goes to '
         'parse_task_records or parse_workspace_records, which give rows. The reader of a kept request '
         '(readers/*_bvbrc_minhash_views.py) calls prepare_rpc_request again on the recorded operands and '
         'requires the recorded request to equal it, so a record whose request was altered is refused.\n'
         '\n'
         'Why it is built so: the checks are of form and of association, never of meaning. Nothing is '
         'defaulted or converted (a Python boolean or a string is not accepted where the service wants the '
         'integer 0 or 1; an absent field, a null and a zero stay different), no credential is added, and '
         'whether an object exists, a type is available or the login may do the thing cannot be known from '
         'here and is left to the service. Everything that is read keeps the complete native value beside '
         'the projection, so a field that is absent can be told from one that is null and nothing the '
         'service said is lost. What cannot be read becomes a diagnostic with a code and a JSON path, never '
         'a guess; a reply that is invalid still returns its whole parsed document in native, with value '
         'None.\n'
         '\n'
         'When to use it: an Episode that sends calls it cannot take back (starting a job, creating objects) '
         'and reads what comes back as evidence. Use it where a request that was accepted but meant '
         'something other than intended would cost a long job. Where the outside program takes free text or '
         'a command line, there is no protocol to check and a reader of its output (readers/) is the piece '
         'that fits instead.\n'
         '\n'
         'Fixed numbers: each is a fact of the service, taken from its implementation, not a choice an '
         'Episode makes. The nine methods of RPC_METHODS are the only operations selected; a method outside '
         'them is "unsupported_rpc_method". The parameter count is 0 for enumerate_apps, 3 for start_app2, 1 '
         'for query_tasks and each Workspace method, and 8 for the two MinHash methods; the two MinHash '
         'thresholds must lie between 0 and 1; a creation tuple holds 2 to 5 entries; a metadata tuple holds '
         '12 entries, or 13 when the service adds its error field. None of these takes a decision from an '
         'Episode: they say what the service accepts.\n'
         '\n'
         'What it raises: prepare_rpc_request raises RPCValidationError listing every problem found, so one '
         'call shows all of them. The decoder and the two readers never raise for bad input; they return a '
         'status and diagnostics.',
 'shows': 'from function_library.acquisition.bvbrc_analysis_protocol import RPCValidationError, '
          'decode_rpc_response, parse_task_records, prepare_rpc_request\n'
          '\n'
          "request = prepare_rpc_request('AppService.query_tasks', [[5]], request_id='r1')\n"
          'reply = \'{"version": "1.1", "id": "r1", "result": [{"5": {"id": 5, "app": "A", "status": '
          '"queued", "parameters": {}}}]}\'\n'
          "decoded = decode_rpc_response(reply, method=request['method'], request_id=request['id'], "
          'http_status=200)\n'
          "parsed = parse_task_records(decoded['value'], operation='query_tasks', requested_task_ids=[5])\n"
          "assert decoded['status'] == 'ok' and parsed['status'] == 'ok'\n"
          "assert parsed['records'][0]['native_state'] == 'queued' and parsed['records'][0]['start_time'] is "
          'None\n'
          'try:\n'
          "    prepare_rpc_request('AppService.query_tasks', [[True]], request_id='r1')\n"
          'except RPCValidationError as error:\n'
          "    assert error.code == 'invalid_task_id'",
 'runs': 'python',
 'seen_in': (('acquisition/bvbrc_analysis_protocol.py',
              'all the pure functions of the path are here; nothing in it touches the network'),
             ('acquisition/bvbrc_analysis_transport.py',
              'rpc() checks the prepared request again and sends only one equal to what the caller prepared; '
              'the sent and received bytes are kept there'),
             ('jobs/bvbrc_job_route.py',
              '_request() prepares, sends, decodes, and turns any status other than ok into a refusal that '
              'carries the diagnostics; submit() and status() read the value with the task parser, _home() '
              'with the Workspace parser'),
             ('readers/sequence_homology_evidence_bvbrc_minhash_views.py',
              'a kept request is prepared again from its recorded operands and must equal the recorded one'),
             ('readers/gene_context_evidence_bvbrc_minhash_views.py',
              'the same check for the other kind of evidence'),
             ('acquisition/bvbrc_application_definitions.py',
              'validate_start_parameters is called here on the parameters an application builds')),
 'leads_to': (('acquisition/lessons/bvbrc_analysis_protocol/decode_rpc_response/accept_a_reply_only_when_it_answers_the_request.py',
               'the step that accepts a reply only when its envelope, id, status and result agree with what '
               'was asked'),
              ('acquisition/lessons/bvbrc_analysis_protocol/parse_task_records/two_shapes_one_projection_and_missing_is_unknown.py',
               'the step that reads task records of a receipt and of a status reply into one set of fields'),
              ('acquisition/lessons/bvbrc_analysis_protocol/parse_workspace_records/tie_each_row_to_what_was_asked_by_identity_not_order.py',
               'the step that ties each file-store row to the path or identifier asked, never to its place '
               'in the reply'),
              ('acquisition/lessons/bvbrc_analysis_protocol/RPCValidationError/a_refusal_names_each_problem_by_a_stable_code_and_a_path_and_repeats_nothing_it_refused.py',
               'what a refusal holds: a short fixed code and a JSON path for each problem, and none of what '
               'was refused'),
              ('acquisition/lessons/bvbrc_analysis_transport/BVBRCAnalysisClient/requests_checked_before_anything_is_sent.py',
               "the transport's side: it prepares the request again, sends only one equal to it, and keeps "
               'the bytes it sent and received'))}
