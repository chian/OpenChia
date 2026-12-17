LESSON = {'topic': "A job at an outside web service: sent at most once per job, asked at the provider's own pace with "
          'no deadline, fetched once, and a failed request returned as an outcome; the plain route and the '
          'two adjustments of it',
 'use_when': 'an Episode has work done by an outside service it does not run (submit a job, ask its status, '
             'fetch its results), the unit that sends it may be cut, resumed or run again, the service '
             'limits how often it may be contacted, and the job must never be sent twice or its result asked '
             'for again',
 'files': ('task.py', 'episode.py'),
 'says': 'The point: a job sent to an outside service is sent at most once, however often the unit that '
         'sends it runs again; its status is asked one request at a time at the spacing the provider '
         'documents, and the route sets no deadline and no retry count; what is known (a status that ended '
         'the job, the results) is kept and never asked again; and a request that fails comes back to the '
         'caller as a failed outcome with a code and the measures of the reply, never as a guess about the '
         'job. ApiJobRoute is the plain form. BvbrcJobRoute and RemoteSearches are the same act adjusted, '
         'and each adjustment is said below with the circumstance it answers.\n'
         '\n'
         'How the plain route does it. Sent once: the job lives in <workspace>/<handle>, and the handle is '
         "made from the unit's operation key, the resource and a name, so a unit that runs again names the "
         'same directory. submit writes its intent (the file `submitting`, with request.json beside it) '
         "before the one POST and the service's answer (submission.json) after it, each record written "
         'beside, flushed and renamed into place, whole or not at all. An answer on record is returned as it '
         'was (adopted true) and nothing is sent; a refusal on record (an error status, or a reply with no '
         'job id) is raised again and nothing is sent; an intent with no answer means the POST may have '
         'reached the service, and the request fails with submission_outcome_unknown and nothing is sent '
         "again on a guess. A timeout or lost connection during the POST leaves exactly that state ('sent': "
         "'unknown'). The Episode learns that the outcome is unknown and decides what to do about it. The "
         'records are found by the handle below the configured workspace, so a workspace moved or copied '
         'with its Store serves the jobs recorded in it and its submission.json keeps them from being sent '
         'again.\n'
         "The provider's pace: two minimums the provider documents, request_spacing_seconds between any two "
         'contacts and poll_spacing_seconds between two status requests of one job, kept in '
         '<workspace>/rate.json under a file lock, so every process using the workspace shares one '
         'allowance. A contact is made inside the lock and its end, not its start, is what the next one is '
         'spaced from. A request that would come too early is not sent: it fails with '
         'provider_spacing_required, retry_after_seconds and earliest_at, before any intent is written, so '
         'it is safe to try again; spacing(action) answers the same question without contacting anything. So '
         'the Episode that chooses when to look again is told how long it must wait, and nothing sleeps '
         'behind its back. Only wait sleeps, because it is the explicit wait of a unit that asked for one: '
         "its first status request is not made before the service's own estimate of the job's duration, "
         'counted from the submission (a service that gives none counts as zero), then one request at a time '
         'as the spacing allows (a spacing refusal because another user of the workspace came first is '
         'waited out again), until the job is finished or failed (then it sleeps the spacing of a fetch and '
         'returns) or the service no longer knows the job (job_state_unknown). How long the work is worth '
         'waiting for is decided by the Episode and its stop rule, not by the route.\n'
         'What is known is not asked again: a status that ended the job is recorded (status.json) and every '
         "later status is answered from it, marked from_record; the results are fetched once into the job's "
         'directory (results/ and a catalog of name, bytes and media type), and every later read is a window '
         'of the stored file by offset and limit. A job not seen finished is refused its results '
         "(results_not_available, with the state last seen). The service's own state is kept beside the "
         'state it is mapped to, and a state the protocol does not list is refused as an invalid status '
         'reply, never guessed at. The raw body of each contact is written as it came (submit.response, '
         "status.response, result.response) before it is read, and the job's native record carries the "
         'request without the staged query text, only its hash, title and length.\n'
         'A failure is RouteRequestError (a code and a detail): an error status is provider_http_<status> '
         "with the reply's status, media type, size and hash; a 3xx is provider_redirect_not_followed, "
         'because no redirect is followed; a timeout or lost connection is provider_request_timeout or '
         'provider_connection_failed. Job access returns it as the failed outcome of the tool unit, never as '
         'a state of the job; any other error ends the run. The route sends no credential of any kind '
         "(describe says authentication 'none'), names its client in the tool field and the User-Agent, and "
         'sends a contact address only if the caller gave one. A service with no cancel says so '
         '(cancel_offered False) and cancel fails with cancel_not_offered_by_the_service.\n'
         '\n'
         "Adjustment one, BvbrcJobRoute: a service that runs jobs on the caller's account. It inherits the "
         'job directory, the whole-or-nothing record, the spacing file and wait, and replaces every method '
         'that contacts the service. (a) A login: a different route, not a flag on the public one, so that '
         'the public one stays without credentials. The configuration names the environment variable '
         '(authorization_env), never the token; the transport reads it at send time and sends it only to the '
         'configured origins; describe names the variable; the inherited sender raises, so no request can '
         'leave by the public path. (b) One operation in several requests: a submission finds the home '
         'workspace once (the one folder named home that the login owns; any other count is a failure) and '
         "keeps it, creates the job's folder <home>/<root_folder>/<handle> (and the inputs an application "
         'takes as workspace paths), then starts the application; reading a file asks a download address and '
         'then downloads. Each request of one operation sleeps what the spacing needs, while a status '
         'request that comes too early is still refused. That sleep comes after the intent is written, so a '
         'spacing refusal there (another process contacted the service between the sleep and the request) '
         'leaves the intent, and the next submit gets submission_outcome_unknown; so does an error of the '
         "caller's own configuration raised there (the login unavailable), which ends the run. (c) Any other "
         "request failure of a submission's requests (a RouteRequestError), a timeout or lost connection "
         "included, is recorded as the job's refusal and raised with 'sent': True, then and on every later "
         'submit: nothing is sent again, but the record says refused where the plain route says unknown. (d) '
         "Results stay at the service until read: results lists the job's result folder (.<output_file> "
         "below the job's folder; files only; a listing with no file is refused), and the catalog gives each "
         "file's name, size, media type and workspace_path, so an Episode sees what exists before any file "
         'comes; read brings one file by a fresh download address, with its listed size as the bound, keeps '
         "it in the job's directory and never keeps the address; a file already kept is read from disk. Use "
         "this when the service writes its result files into a space of its own. (e) The transport's error "
         "is split (refusal): an error status keeps the service's own JSON-RPC error (name, code, message) "
         "beside the reply's measures, because that is what the service objects to; a redirect, a timeout "
         "and a lost connection get the plain route's codes, and a reply the transport found cut short or "
         'over its byte limit is provider_connection_failed; any other error (the login unavailable, an '
         "origin not configured) is the caller's configuration and is raised as it is, so it ends the run "
         'instead of becoming a failed job. Use this when one transport carries both what the service '
         "refused and the caller's own setting. (f) Of each reply it keeps the measures (HTTP status, media "
         "type, size, hash) and the decoded fields, not the bytes. The service gives no estimate of a job's "
         "duration, so the first status waits only for the spacing; a status keeps the service's submit, "
         'start, completed and elapsed times.\n'
         '\n'
         'Adjustment two, RemoteSearches: the whole of submitting, waiting and fetching is one ordinary '
         "action of the calling Episode, and the job is a row of the Episode's own declared work table "
         '(PROVIDER_JOBS), not a directory. Use this shape for a service the Episode blocks on until it '
         'returns; work that should keep running after the Episode that started it has returned goes through '
         'a route and job access, launched, left and checked back on. (a) The intent is a row (state '
         "submitting) committed in a transaction before the one submission. The job's reference is an "
         'identity of the operation key and the request: the same key with the same request finds the same '
         'row, and the same key with a different request is refused '
         '(provider_operation_reused_for_different_search). The routes make no such comparison: a rerun of a '
         "handle adopts the recorded submission whatever job it is given. The row's request holds the "
         "query's hashes and length, not the query. (b) Each submission and status reply is kept exactly, as "
         'an artifact, before its contents or handle are read, even a malformed body that came with a '
         'success status; a fetched result is kept once it has passed its check, or with the failure when it '
         'has not. (c) A failed or cancelled submission is recorded; the state becomes not_submitted only '
         "when the client's own check before sending established that nothing left (submission_outcome "
         'not_sent), and submission_uncertain otherwise, because an HTTP status or an exception class alone '
         'never establishes that the service rejected the request; a row with no handle is never submitted '
         'again; a cancellation or interrupt is raised again after it is recorded, any other failure as a '
         'coded error carrying the job reference, the phase, the retry-after and the kept reply. (d) '
         'Failures are kept apart from results: their own table (PROVIDER_JOB_FAILURES), one current cause '
         "per job (the code, the phase, the submission's outcome: not sent, a handle returned, or unknown; "
         'the retry-after, the reply and a diagnostic), never written over a result and cleared when a later '
         'status or result reads cleanly. (e) collect works from the row alone: a saved result is returned '
         'with no request; a row with no handle raises its recorded failure; otherwise it asks the status of '
         'the same handle, keeps each reply, and goes on (WAITING), ends (READY), fails with the reply kept '
         '(FAILED, UNKNOWN) or refuses a state it does not know. It polls inside the call: before each '
         "contact it sleeps what the client's spacing needs, the first status not before the larger of the "
         "service's estimate and 10 seconds, and between two asks it sleeps poll_interval_seconds. Polling "
         'chooses nothing, adds no Episode and makes no yield observation. Only a returned result is '
         'answered from the row: a job the service reported failed is asked again on the next collect. '
         "Network calls run off the thread that owns the store, and a job's state changes in short "
         "transactions around them, never inside one. describe and jobs give a job's handle, state, request "
         'and cause (jobs lists only unfinished jobs unless asked for all); collectable means a handle or a '
         'saved result can be addressed, not that the service still holds a result.\n'
         '\n'
         'Fixed numbers. In the two routes the spacings and the timeout of one request are configured for '
         "each service, each positive, with no defaults: the provider's stated limits and a setting of the "
         'transport. In RemoteSearches the spacing lives in the client (10 seconds between any two contacts, '
         '60 between two status requests of one job), the first status waits at least 10 seconds, the poll '
         'interval is 5 seconds unless set (it trades how soon a finished job is seen against how many '
         'requests are made), and jobs pages 100 rows by default. All are protocol waits inside one action '
         'or a page size; no decision of an Episode turns on them.',
 'shows': 'import tempfile\n'
          'from pathlib import Path\n'
          'from episode_runtime.job_access import RouteRequestError\n'
          'from function_library.jobs.api_job_route import ApiJobRoute\n'
          '\n'
          'with tempfile.TemporaryDirectory() as workspace:\n'
          "    route = ApiJobRoute({'service': 'ncbi_blast', 'base_url': 'https://search.example.org/api',\n"
          "                         'workspace': workspace, 'client_name': 'example-client', "
          "'contact_email': None,\n"
          "                         'request_spacing_seconds': 10, 'poll_spacing_seconds': 60,\n"
          "                         'transport_timeout_seconds': 30}, resource_id='remote_search')\n"
          "    print(route.describe()['authentication'], route.spacing('submit'))   # none 0.0\n"
          "    job = {'program': 'blastp', 'database': 'swissprot', 'hitlist_size': 5, 'query_file': "
          "'query'}\n"
          '    # A unit cut after its intent was written and before the answer came back: nothing is sent '
          'again.\n'
          "    (Path(workspace) / 'job_1').mkdir()\n"
          "    (Path(workspace) / 'job_1' / 'submitting').touch()\n"
          '    try:\n'
          "        route.submit('job_1', job, {'query': b'>q1\\nMKTAYIAKQR\\n'}, owner={})\n"
          '    except RouteRequestError as error:\n'
          "        print(error.failure['code'], error.failure['detail'])   # submission_outcome_unknown "
          "{'job': 'job_1', 'sent': 'unknown'}\n",
 'runs': 'python',
 'seen_in': (('jobs/api_job_route.py',
              'ApiJobRoute, the plain form: submit (intent, one POST, answer), _contact and spacing '
              '(rate.json under a lock), wait, status and results recorded once, read as a window, _send and '
              '_refusal (no credential, no redirect, the codes of a failure)'),
             ('jobs/bvbrc_job_route.py',
              'BvbrcJobRoute, adjustment one: __init__ builds the client from the named environment variable '
              'and _send raises; _request sleeps the spacing inside one operation and refuses an early '
              "status; submit records any request failure but a spacing refusal as the job's refusal; "
              'results lists the result folder and read downloads one file by a fresh address; refusal '
              "splits what the service refused from the caller's configuration"),
             ('jobs/provider_jobs.py',
              'RemoteSearches, adjustment two: search commits the row before the one submission and refuses '
              'a reused key with another request; collect polls inside one action and saves a checked '
              'result; _record_failure keeps one current cause per job apart from the result (PROVIDER_JOBS, '
              'PROVIDER_JOB_FAILURES)'),
             ('jobs/job_wait.py',
              "wait_for_job: the Episode's own wait, a set time and then one status request, which the "
              "routes' refusal of an early status answers"),
             ('tools/bvbrc_job_child.py',
              'seconds_until_allowed shows the deciding Episode the spacing as a fact before it checks; the '
              'Episodes that run one job of an application launch, check and fetch through job access and '
              'the route'),
             ('tools/sequence_homology_evidence_tools.py',
              'the search, collect, describe and jobs tools that call one RemoteSearches, with the poll '
              'interval as a setting'),
             ('acquisition/sequence_homology_evidence_acquisition.py',
              "PublicClients.blast_delay: RemoteSearches' spacing, 10 seconds between contacts and 60 "
              'between two status requests of one job, in a shared file under a lock; PublicClients.blast '
              'lets the installed client make one HTTP request and follow no redirect'),
             ('acquisition/bvbrc_analysis_transport.py',
              'BVBRCAnalysisClient: the login read at send time and sent only to configured origins; the '
              "errors refusal turns into the route's failures"),
             ('jobs/resource_local.py',
              'execute_on_local_resource: the same handle from the operation key and a name, so a local job '
              'is taken up again on a rerun')),
 'leads_to': (('jobs/lessons/resource_local/execute_on_local_resource/where_a_job_runs.py',
               'the five places a job can run, of which this route is one, and what holds whichever place '
               'carries the job'),
              ('jobs/lessons/api_job_route/NcbiBlastUrlApi/what_belongs_to_one_service_is_one_entry_and_a_reply_is_checked_against_what_was_asked.py',
               'what belongs to one service or one of its applications, kept as one entry the route looks up '
               'by name, and how a reply is checked to answer the job that was asked'),
              ('episodes/lessons/gene_annotation/feature_calling/running_slow_work_launched_held_and_learned.py',
               'an Episode that carries one job at such a service from its estimate to its graded result, '
               'launched and left while its parent does other work'),
              ('jobs/lessons/job_wait/wait_for_job/waiting_on_a_job_one_read_by_time_or_by_its_exit_event.py',
               "the wait between two status requests, sized by code or by the model, that the route's "
               'refusal of an early status leaves to the Episode'),
              ('jobs/lessons/native_blast_local/prepare_local_blast/run_an_outside_program_at_most_once_record_before_seal_after_and_never_rerun_what_is_uncertain.py',
               'the same rule as the one submission, held at every layer of a local run: a record before, a '
               'seal after, and anything begun but not sealed never run again'))}
