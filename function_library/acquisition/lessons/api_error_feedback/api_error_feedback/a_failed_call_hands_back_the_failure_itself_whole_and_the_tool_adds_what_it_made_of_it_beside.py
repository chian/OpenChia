LESSON = {'topic': 'A failed call to an outside service hands back the failure itself, whole: its own fields, its '
          'cause, the whole body the provider sent, the phase it failed in and whether anything was sent; '
          'what the tool made of it goes beside, never in its place',
 'use_when': 'a tool calls a public service, a remote job or an outside program that can fail, and the '
             'Episode that called it must choose its next try from what came back: what a failed or partial '
             "tool result holds, keeping a provider's own error message and error body, telling a failure "
             'that came back as data from a good return, saying whether a request may have reached the '
             'service, deciding whether a send may be tried again',
 'files': ('task.py',),
 'with': ('api_error_response', 'is_api_error_return'),
 'says': 'When a call fails, the Episode that made it is handed the failure as it was received, whole, and '
         "nothing in that part is the tool's own: no category, no advice, no guess at a fix. What the tool "
         'classed the failure as is put beside it under its own keys, so the model that chooses the next try '
         'can tell what the service said from what the tool made of it. The module says it in its first '
         'line: complete failure messages are kept in the feedback that is returned. A failed attempt is '
         'kept as a record of what happened to the request, not as a finding about the thing looked up (the '
         'code\'s comments: a failed send "is not a biological result"; failed attempts "are durable audit, '
         'not acquired scientific units"): an answer that could not be had is not evidence that it is '
         'absent.\n'
         'The raising side. A lookup of a public client raises AcquisitionError, a RuntimeError whose '
         'message is a short fixed code (provider_http_503, provider_connection_failed, '
         'provider_request_timeout, provider_redirect_not_followed, provider_response_byte_limit, '
         'ncbi_contact_not_configured, provider_spacing_required). It carries what a caller decides from: '
         'snapshot, the reply that did arrive (an error status keeps its body, a body that fell short keeps '
         'the bytes that came, read under the byte limit the caller gave); phase, where it failed '
         '(local_preflight, client_request, client_response, http_request, http_response); '
         'submission_outcome; retry_after, the seconds to wait, taken from a Retry-After header only when '
         "that is a whole number, or the client's own spacing when a request would come too early; "
         'diagnostic, a small mapping such as the type and message of the exception underneath; and job_ref '
         'and operational, which the code that owns a job fills in later. submission_outcome is "not_sent" '
         'only where the client itself knows nothing left the machine: a refusal before any request, always '
         'in phase local_preflight (no contact set, no directory for the shared request clock, the installed '
         'BLAST client missing, a search algorithm or parameter that is not allowed, a request that comes '
         'too early). Every failure after sending leaves it unset, which means the client does not know '
         'whether the service received the request. One refusal before sending also leaves both unset: an '
         'installed client missing for any other lookup (configured_skill_client_missing, '
         'skill_client_not_installed). The client never retries; the caller that owns the work decides from '
         'these fields whether a send may be tried again.\n'
         'The handing side, api_error_feedback(error, snapshot=None). It turns any exception into a plain '
         'mapping: the exception type and message (for AcquisitionError the message is the code); the '
         "error's own detail, diagnostic and operational when it carries them, deep-copied so later edits "
         'cannot reach them; the type and message of the exception that caused it; and, when a snapshot is '
         'known (the one the error carries first, else the argument), the whole response as '
         'api_error_response gives it. api_error_response(snapshot) returns the HTTP status as the '
         "snapshot's transport holds it at its top (a reply taken through an installed client holds its "
         'status one level down, under response, and so shows none), the media type and the complete body '
         'decoded as text, undecodable bytes replaced rather than refused, with no cap for presentation: '
         'nothing is cut to a length and nothing is picked out of the body. How much of a reply was kept at '
         'all was decided earlier, by the byte limit the caller gave the client.\n'
         'The division with the tool. Both evidence tools build the feedback of every branch that caught an '
         'exception as {**api_error_feedback(error), "category": ..., "code": ..., ...}: for an '
         'AcquisitionError they add the code, retry_after, job_ref, the phase when one is set, a reference '
         'to the stored reply or local exception (diagnostic_ref), and the operational mapping spread at the '
         'top; they set the status to unavailable when the code says something is not configured, not '
         'installed or missing, and to failed otherwise; and they class the failure as execution when it '
         "came in a local phase or its code is a local job's, and as provider otherwise. The same call is "
         'made for an argument or reference that was wrong, for an exception the tool did not expect, and '
         'for an error that interrupted a result already partly published (added to feedback that already '
         'lists the records kept). The module\'s docstring says "artifact handles do not replace the error": '
         'a reference to a stored copy of the failure stands beside the received message and body, never '
         'instead of them.\n'
         'Whether anything was sent reaches the model two ways. For a remote job, the code that owns the job '
         'records the failure with its submission_outcome (an unset outcome becomes remote_handle_returned '
         "when the service had given a handle, unknown otherwise), sets the job's state to not_submitted "
         'only for not_sent and to submission_uncertain otherwise, and raises again an AcquisitionError '
         "whose operational holds the job's state and that recorded failure; the feedback carries it, so the "
         'model sees whether the send may be repeated. For a direct lookup the outcome itself is not put in '
         'the feedback; the phase is, and local_preflight is the phase of every not_sent refusal.\n'
         'A failure that comes back as data, inside a value that did not raise, is passed on the same way. A '
         "listing of an article's files that could not be parsed, that does not hold the metadata file, or "
         'whose metadata file could not be fetched, is returned with an AcquisitionError held beside it; the '
         'tool marks the result partial and builds its feedback from api_error_feedback of that held error. '
         "A database search answered with the provider's own error response is kept as a source, and the "
         'tool puts api_error_response of it in feedback.response with a note to read the error list and the '
         'translated query, even when hits came back, before choosing a revised request. '
         'is_api_error_return(value) is the general test for such a return: true for a mapping whose own '
         'fields say it failed (a status, state or native response state of invalid, failed, interrupted, '
         'unavailable or error; an integer HTTP status of 400 or more, a bool not counting; a non-empty '
         'error, errors, failure, failure_code, projection_errors or feedback; or any of these inside a '
         'nested result, event or facts mapping, to any depth), false for anything else. It reads only what '
         'the value states, so a return that merely mentions a word is not a failure and an empty error list '
         'is not one. No file of the library calls it; the two tools test each kind of return in their own '
         'branches.\n'
         'The one place a failure is not handed on whole: a request that carries a credential. In a public '
         "client's request with a bearer token, the Authorization header is never kept; when the reply, its "
         "headers, the address reached or the error's message echoes the token, the client raises "
         'provider_authentication_echo_rejected holding only the status, the byte count and the digest of '
         'what was captured; a dropped connection, a timeout or any other exception of such a request keeps '
         "only the exception's type, not its message; and every failure of such a request is raised with no "
         'cause attached, so nothing of the token can reach the feedback. The BV-BRC transport makes a '
         'smaller cut: it writes <redacted> for the authorization, cookie and set-cookie headers it records '
         'and keeps the body and the cause. These are the cuts to copy where a tool sends a secret, and they '
         'are made only there.\n'
         'Fixed numbers: 400, the start of the HTTP error codes, is the standard meaning of the code, not a '
         'setting. The status words are those the test compares against. Nothing is cut and nothing is '
         'picked by position, so no decision of an Episode is taken by a length.',
 'shows': 'from function_library.acquisition.api_error_feedback import api_error_feedback, '
          'is_api_error_return\n'
          'from function_library.acquisition.sequence_homology_evidence_acquisition import AcquisitionError, '
          'SourceSnapshot\n'
          '\n'
          'reply = SourceSnapshot("search", "https://example.org/search", {"term": "x"}, '
          '"2000-01-01T00:00:00+00:00",\n'
          '                       b"<error>bad term</error>", "text/xml", {"status": 400})\n'
          'try:\n'
          '    try:\n'
          '        raise OSError("bad request")\n'
          '    except OSError as cause:\n'
          '        raise AcquisitionError("provider_http_400", snapshot=reply, phase="http_response") from '
          'cause\n'
          'except AcquisitionError as error:\n'
          '    feedback = api_error_feedback(error)\n'
          'assert feedback["message"] == "provider_http_400"\n'
          'assert feedback["response"] == {"http_status": 400, "media_type": "text/xml", "body": "<error>bad '
          'term</error>"}\n'
          'assert feedback["exception_cause"]["message"] == "bad request"\n'
          'assert "category" not in feedback and "phase" not in feedback\n'
          'assert is_api_error_return({"result": {"http_status": 503}})\n'
          'assert not is_api_error_return({"status": "completed", "errors": []})',
 'runs': 'python',
 'seen_in': (('acquisition/api_error_feedback.py',
              'the handing side, three functions: api_error_feedback builds the mapping, api_error_response '
              'gives the whole body uncut, is_api_error_return recognizes a failure that came back as data; '
              'none adds a word of its own'),
             ('acquisition/sequence_homology_evidence_acquisition.py',
              'the raising side: AcquisitionError and its eight fields; in the HTTP exchange, which failure '
              'keeps which reply, which phase each failure is given, not_sent only on the local_preflight '
              'refusals, retry_after from a whole-number Retry-After, and the credential echo raised with '
              'counts and a digest and no cause'),
             ('acquisition/evolutionary_history_evidence_acquisition.py',
              'the same class and the same raises'),
             ('acquisition/structural_homology_evidence_acquisition.py',
              'the same class and the same raises'),
             ('acquisition/gene_context_evidence_acquisition.py',
              "the same class and raises; its requests to three more services put the caller's own arguments "
              'into the snapshot of a failure before raising it again, two of them also the media type asked '
              "for, so the failure carries what was asked in the caller's terms and api_error_response then "
              'reports the media type asked for, not the one the provider sent; the BV-BRC transport takes '
              'its AcquisitionError from this copy'),
             ('acquisition/experimental_activity_evidence_acquisition.py',
              'defines no AcquisitionError: it imports the class of the older module, with the same fields, '
              'so an except clause catches only the errors of the copy whose class it names'),
             ('acquisition/bvbrc_analysis_transport.py',
              'a raiser that writes the outcome after sending as "unknown" in words, where the public '
              'clients leave it unset; phase configuration with not_sent for a refusal before any request; '
              'the secret headers it records are written <redacted>, and its failures keep the body and the '
              'cause'),
             ('tools/sequence_homology_evidence_tools.py',
              'every except branch builds feedback from api_error_feedback and adds category, code, phase '
              'and the stored reference beside it; a native error response of a database search gets '
              'feedback.response from api_error_response with where to look in it, beside the reference of '
              'the stored source and the tool to read it with (source.read, from offset 0); a listing '
              'returned with an error held beside it is made partial'),
             ('tools/experimental_activity_evidence_tools.py',
              'the same except branches and the same partial listing, with the same division between what '
              'was received and what the tool classed it as; it has no branch for a native error response'),
             ('jobs/provider_jobs.py',
              'the code that owns a remote job: _record_failure keeps the failure with its '
              'submission_outcome and sets the state to not_submitted or submission_uncertain; _job_error '
              "raises it again with the job's state and the recorded failure in operational, which the "
              'feedback carries')),
 'leads_to': (('acquisition/lessons/evolutionary_history_evidence_acquisition/SourceSnapshot/a_lookup_hands_back_what_was_asked_and_the_bytes_as_they_came_read_under_the_callers_limit_with_their_completeness_recorded.py',
               "what the reply a failure carries holds: the bytes kept under the caller's limit and whether "
               'they came whole'),
              ('jobs/lessons/api_job_route/ApiJobRoute/a_job_at_an_outside_service_is_sent_once_asked_at_its_pace_and_fetched_once.py',
               'what the code that owns a job does with submission_outcome: not_submitted only for not_sent, '
               'and an uncertain submission never sent twice'),
              ('outcome_words/lessons/outcome_words/outcome_words/the_four_outcome_words.py',
               'how a failed call is said in a report up: could_not_look, with what the failure said, never '
               'nothing_there'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/all_vs_all/a_failure_is_never_read_as_an_empty_result.py',
               'an Episode that reports a failed step by its code, never as an empty finding, and lets the '
               'stop rule end the run when goes add nothing'))}
