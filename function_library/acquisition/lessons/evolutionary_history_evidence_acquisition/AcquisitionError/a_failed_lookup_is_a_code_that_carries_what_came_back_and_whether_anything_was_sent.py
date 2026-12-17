LESSON = {'topic': 'A failed lookup is raised as one coded error that carries the reply that did arrive, the phase it '
          'failed in, and whether anything was sent',
 'use_when': 'deciding what an outside lookup raises when the service refuses, drops the connection, answers '
             'too slowly, answers too much, or is not set up; deciding what a caller can tell from a failure '
             'so that it can wait, go elsewhere, or never send twice',
 'files': ('task.py',),
 'says': 'AcquisitionError is a RuntimeError whose message is its code, a short fixed text such as '
         'provider_http_503, provider_connection_failed, provider_request_timeout, '
         'provider_redirect_not_followed, provider_response_byte_limit, provider_body_capture_failed, '
         'ncbi_contact_not_configured or provider_spacing_required. It carries eight things: code; '
         'retry_after (seconds, taken from a Retry-After header only when that is a whole number); snapshot '
         '(the reply that did arrive: an error status keeps its body, a body that fell short keeps the bytes '
         'that came); phase (local_preflight, client_request, client_response, http_request or '
         'http_response: where the failure happened); submission_outcome; diagnostic (a small mapping, such '
         'as the exception type and message, or the error of an installed client); and job_ref and '
         'operational, which the code that owns a job fills in later to add the job and its state. '
         'submission_outcome is "not_sent" only where the client itself knows that nothing left the machine: '
         'a refusal made before any request (a missing contact, a missing directory for the shared request '
         'clock, a search algorithm that is not one of the two allowed, a search parameter that is not '
         'allowed, a request that comes too early). Every other failure, an error status or a dropped '
         'connection or a timeout, leaves it unset, which means the client does not know whether the service '
         'received the request. The caller that owns the work reads this to decide whether a send may be '
         'tried again; the client never retries. The callers branch on the code and on the other fields. A '
         'failure to acquire says nothing about the thing looked up: an answer that could not be had is not '
         'evidence that the answer is absent, so the error describes what happened to the request and '
         'concludes nothing about the subject. Four of the five copies define their own AcquisitionError '
         'with these eight fields; the experimental-activity copy imports the class of the older module in '
         'gene_annotation_episode/, which has the same fields, so an except clause catches only the errors '
         'of the copy whose class it names. There is no fixed number in it.',
 'shows': 'from function_library.acquisition.evolutionary_history_evidence_acquisition import '
          'AcquisitionError, PublicClients\n'
          '\n'
          'try:\n'
          '    PublicClients(ncbi_email="someone@example.org").blast("submit", query_fasta=">q\\nMK")\n'
          'except AcquisitionError as error:\n'
          '    assert error.code == "blast_rate_state_not_configured"\n'
          '    assert error.phase == "local_preflight" and error.submission_outcome == "not_sent"\n'
          '    assert error.snapshot is None and error.retry_after is None',
 'runs': 'python',
 'seen_in': (('acquisition/gene_context_evidence_acquisition.py',
              'the same class; api_bvbrc and the BV-BRC job route take their AcquisitionError and '
              'SourceSnapshot from this copy'),
             ('acquisition/sequence_homology_evidence_acquisition.py',
              'the same class; the search jobs, the native publication and the mapping reader take their '
              'AcquisitionError from this copy'),
             ('acquisition/structural_homology_evidence_acquisition.py', 'the same class'),
             ('acquisition/experimental_activity_evidence_acquisition.py',
              'imports the class from the older module in gene_annotation_episode/ and so does not define '
              'it'),
             ('jobs/provider_jobs.py',
              'the submission handler records the failure and sets the state of the job to not_submitted '
              'when the outcome is not_sent and to submission_uncertain otherwise'),
             ('acquisition/api_error_feedback.py', 'what a failed call hands to the deciding model')),
 'leads_to': (('acquisition/lessons/bvbrc_analysis_transport/BVBRCAnalysisClient/a_send_that_got_no_answer_is_unknown.py',
               'the same rule, that a send with no answer is unknown, in a transport that owns uploads and '
               'submissions'),
              ('jobs/lessons/api_job_route/ApiJobRoute/a_job_at_an_outside_service_is_sent_once_asked_at_its_pace_and_fetched_once.py',
               'what the code that owns a job does with submission_outcome, and where the waiting is done'),
              ('acquisition/lessons/api_error_feedback/api_error_feedback/a_failed_call_hands_back_the_failure_itself_whole_and_the_tool_adds_what_it_made_of_it_beside.py',
               'what of the error reaches the model that decides the next step, and what the tool adds '
               'beside it'),
              ('acquisition/lessons/evolutionary_history_evidence_acquisition/SourceSnapshot/a_lookup_hands_back_what_was_asked_and_the_bytes_as_they_came_read_under_the_callers_limit_with_their_completeness_recorded.py',
               'the snapshot the error carries when a reply arrived: what was asked and the bytes kept under '
               "the caller's limit"))}
