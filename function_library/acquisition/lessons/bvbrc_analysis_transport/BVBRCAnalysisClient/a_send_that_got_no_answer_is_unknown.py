LESSON = {'topic': 'A request that may have reached the service and got no usable answer is recorded as unknown, '
          'never as failed, and nothing is sent again on a guess',
 'use_when': 'calling an outside service that creates, uploads or submits something, where sending twice '
             'could do the work twice; deciding what a transport reports when the connection drops, the '
             'service answers with an error, or the reply is cut short; deciding who owns recovery',
 'files': ('task.py',),
 'says': 'Every failure of a send, and of the configuration it needs at send time, is raised as an '
         'AcquisitionError that says which phase it came in (configuration, http_request or http_response) '
         'and a submission_outcome; a request whose operands are invalid is refused earlier with ValueError '
         "(the lesson on requests checked before they are sent). 'not_sent' is given only where the code "
         'itself knows nothing left the machine: an endpoint not configured for the namespace, a credential '
         'origin not configured, a credential variable empty or holding a line break. Once a request has '
         "been sent, every failure is 'unknown': a connection error or timeout "
         "(bvbrc_native_transport_failed, with only the exception's type name as diagnostic), an HTTP error "
         "status, a redirect, a cut-off body. The code's comment gives the reason: the absence of a response "
         'does not establish whether a remote create, upload or submission ran, so the caller chooses the '
         'recovery. The transport therefore has no retry, no polling and no second attempt; it hands the '
         'caller the snapshot (when a reply arrived) and the outcome, and Retry-After is passed on as '
         'retry_after only when it is a whole number of seconds. The pathway: the caller that owns the work '
         'decides, from the outcome, whether to send again. The BV-BRC job route writes an intent file '
         'before its first request, and when it finds an intent with no recorded answer it raises '
         'submission_outcome_unknown and sends nothing; the provider-job code that wraps public services '
         "marks a job not_submitted only when the outcome is 'not_sent' and submission_uncertain otherwise, "
         'with the comment that only an explicit preflight can establish not sent, and statuses and '
         'exception classes alone never establish rejection. No number here takes a decision from an '
         'Episode.',
 'shows': 'from function_library.acquisition.bvbrc_analysis_transport import BVBRCAnalysisClient\n'
          '\n'
          "client = BVBRCAnalysisClient({'Workspace': 'https://example.org/ws'})\n"
          'try:\n'
          "    client.task_info('task1', 'stdout')\n"
          'except Exception as error:\n'
          "    assert error.submission_outcome == 'not_sent' and error.phase == 'configuration'",
 'runs': 'python',
 'seen_in': (('jobs/bvbrc_job_route.py',
              'submit(): the intent file is written before the first request and an intent without an answer '
              "raises submission_outcome_unknown; refusal() turns the transport's codes into the route's "
              'failures'),
             ('jobs/provider_jobs.py',
              '_record_failure and the submission handler: not_sent gives state not_submitted, any other '
              'outcome submission_uncertain, and a failed post is never retried automatically'),
             ('jobs/api_job_route.py',
              'the route for services that answer anyone keeps the same rule: an intent without an answer is '
              'submission_outcome_unknown'),
             ('acquisition/gene_context_evidence_acquisition.py',
              'AcquisitionError holds phase, submission_outcome, retry_after and diagnostic')),
 'leads_to': [('acquisition/lessons/bvbrc_analysis_transport/BVBRCAnalysisClient/what_a_call_keeps_of_what_came_back.py',
               'the snapshot that travels on the error when a reply did arrive, with whether its body came '
               'whole'),
              ('jobs/lessons/api_job_route/ApiJobRoute/a_job_at_an_outside_service_is_sent_once_asked_at_its_pace_and_fetched_once.py',
               'the route that owns recovery for this transport: the intent written before the first request '
               'and nothing sent again on an intent with no answer'),
              ('acquisition/lessons/api_error_feedback/api_error_feedback/a_failed_call_hands_back_the_failure_itself_whole_and_the_tool_adds_what_it_made_of_it_beside.py',
               'how whether anything was sent reaches the model that chooses the next try'),
              ('acquisition/lessons/api_bvbrc/BVBRCDataService/a_search_service_that_answers_at_once_is_one_fixed_path_prepared_whole_sent_as_saved_kept_as_it_came_and_never_asked_twice_for_the_same_page.py',
               'the design for a service whose requests change nothing remote, where a request that got no '
               'answer is a coded failure the caller may ask again')]}
