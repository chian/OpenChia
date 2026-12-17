LESSON = {'topic': "A detached job's exit event, bound to who it is for: the exit committed once as a file, exported "
          'to the event ledger by a step that may be repeated, its outcome kept as a disposition, and the '
          "binding in the job's own handle compared by every later reader",
 'use_when': 'a job runs detached from the Episode that started it (a background service, a long local '
             'process) and its end must become an event Episodes can wait on, never lost when the event '
             'store is briefly unavailable or the export runs twice; recording which Episode, run and '
             'machine a detached job belongs to so that a restart, a recovery or another run sharing the '
             'same directory reads it back exactly and touches only its own jobs',
 'files': ('task.py',),
 'says': "A detached job's end reaches the event ledger in two steps kept apart, and who the event is for "
         'travels with the job itself. The exit is the fact, committed once as a file where it happens; the '
         'export is only a copy of that file into the ledger, which anything may run again at any time; what '
         'the export came to is kept beside the job as a small disposition. Which Episode, run and resource '
         "the event is for is written into the job's own handle when the job is reserved, and everyone who "
         'touches the job later compares what they hold against it instead of trusting what they are handed. '
         'The bridge selects no work, polls nothing, composes no report and assigns no credit. THE BINDING. '
         'NativeEventBinding names the execution directory (absolute and resolved; the ledger lives there), '
         'the run, the owner Episode that selected the job, the job, the registry the job is in and the '
         'resource it ran on. It is frozen, each text must be non-empty and free of the null character, and '
         "a bad binding is refused when it is built. It is stored as the native_events entry of the job's "
         'handle by prepare_job, which refuses any value that is not a NativeEventBinding; from_record reads '
         'it back only from exactly its seven fields with the version name native_event_binding, so what is '
         'read is what was written. The binding enters only through a detached start: run_blocking takes no '
         "native_events, so a job started by run_blocking gets no event. THE COMMIT. The job's exit hook "
         '(report, in the job-exit script) calls commit_service_exit_receipt when the handle carries a '
         'binding. Under a lock on the status file it writes the receipt once, atomically: the service '
         "result, exit code and exit status, the job's identity, and the moment it ended (a UTC time, a "
         'monotonic reading and the boot id). If the file is already there it only checks that it is a valid '
         'receipt of this same job and returns, so a replay keeps the first file bytes. A job with no '
         'binding gets the plain status file in its original form instead. THE IDENTITY CHECK. Before '
         "anything is registered, committed or exported, the job's identity is read from the handle (the "
         'systemd user service it names and the sha256 of its request) and checked against the request file '
         "on disk: the file's sha256 as it is now must equal the recorded one, and its command and working "
         "directory must equal the handle's. So this bridge is for local jobs run as such services. THE "
         "REGISTRATION. ensure_native_event_target registers the job's target in the ledger; the lifecycle "
         'calls it in resume_start after the service is submitted and before the job is released, so a wait '
         'may name the job before it can end (the ledger refuses a wait on a target not registered), and a '
         'failure there stops the start with a coded refusal (native_event_identity_conflict or '
         "native_event_storage_unavailable). If a bound job's start fails while it is still only prepared, "
         'start_job leaves the reservation as it is instead of cancelling it (no command runs before '
         'release), so it can be started again with the same binding. THE EXPORT. publish_native_events '
         'reads the committed bytes back and gives them to the ledger, with a record reference made from the '
         'first 24 characters of their sha256, so the same receipt always publishes as the same record; the '
         'ledger accepts an identical repeat. Before it publishes it registers the target again (the ledger '
         'accepts an identical registration), so an export does not depend on the registration at start '
         'having happened. The exit hook runs it after the commit and after the statistics export, each in '
         'its own try; a recovery may run it again; it never calls the exit hook. It runs under its own lock '
         'on the disposition file, apart from the receipt lock. THE DISPOSITION. The export never raises: it '
         'returns a disposition (state, code, target handle, cursor, record reference) and writes it beside '
         'the job. not_configured: the job has no binding (returned only, nothing is written). pending: '
         "bound, no receipt yet, the job has not ended. recorded: with the ledger's handle, cursor and "
         'record reference. unavailable with a code: native_event_identity_conflict (the ledger holds a '
         'different registration or a different publication for this job, or the request, command or working '
         'directory no longer match the handle),native_event_storage_unavailable (the database or the file '
         'system failed; also when the disposition file cannot be written after a successful export, though '
         'the ledger then already holds the event), native_event_receipt_invalid (the receipt is not exactly '
         "its six fields with this job's identity, or any other ValueError, KeyError, TypeError or "
         'AttributeError, such as a handle missing a key). An unavailable disposition is written too when '
         'its path is known; a second failed write is passed over. The disposition is read back by the '
         "lifecycle's status as native_events_export, beside the job's state, and its lock and the receipt "
         'lock are removed when the job is released (release). WHO COMPARES THE BINDING LATER. The job '
         "service refuses a binding whose job or registry is not this job's and refuses to change the "
         'binding of a job whose handle exists (prepared_native_event_binding_is_immutable); '
         'native_event_binding reads the stored one back and checks job and registry again; '
         'native_event_targets rebuilds the registration the binding and handle imply and raises if the '
         'ledger holds a different one, and only reads: it never registers, exports or polls. THE VARIATION: '
         'A RUN THAT REPAIRS ITS OWN EXPORTS. Three of the six fields of a binding (directory, run, '
         'resource) are the same for every job one run starts. NativeEventProvider holds those three, and '
         "for_job adds the job's owner Episode, job and registry. Given the original binding of a job "
         'already reserved, for_job returns that original after checking that its directory, run, job, '
         'registry and resource equal what it would make (native_event_binding_identity_conflict otherwise); '
         "the owner Episode is not compared, so the owner recorded at reservation stays. The job service's "
         'recover_native_events takes a provider and exports again only the jobs whose stored binding has '
         "the provider's directory, run and resource; a job whose binding cannot be read, one with none, and "
         'one of another run or resource is passed over before anything of it is written, neither to the '
         "ledger nor to the job's diagnostic files. It yields one disposition for each job it exports. The "
         'evolutionary history and sequence homology copies carry the provider and a job service with this '
         "recovery; they differ from each other only in which kind's job-exit script and lifecycle they "
         'import. The experimental activity copy has no provider, and its kind has no job service: a binding '
         'is built directly by whoever calls start_job or prepare_job, its export runs in the exit hook, and '
         'nothing in that copy repeats a missed export (publish_native_events on the handle still may). A '
         'designer wants the provider and the recovery when jobs outlive the process that started them, a '
         'later process must finish exports that were missed, and the execution directory is shared with '
         'other runs or machines whose jobs must stay untouched; where no export ever needs repairing, the '
         'binding alone will do. No Episode of the library binds a job to the ledger yet: a binding enters '
         'only through the native_events argument of the job service or the lifecycle. Numbers: the 24 '
         'characters of the record reference and the 64 hex digits of a sha256 are sizes of names and '
         'digests; no decision of an Episode turns on either.',
 'shows': 'from function_library.records.evolutionary_history_evidence_native_events import '
          'NativeEventBinding, NativeEventProvider\n'
          "run = NativeEventProvider('/srv/run', run_id='run-1', resource_id='host-a')\n"
          "binding = run.for_job(owner_episode_id='episode-7', job_ref='job-3', registry_ref='registry-1')\n"
          'print(binding.as_record())\n'
          'print(NativeEventBinding.from_record(binding.as_record()) == binding)\n'
          "kept = run.for_job(owner_episode_id='episode-9', job_ref='job-3', registry_ref='registry-1', "
          'original_binding=binding)\n'
          'print(kept.owner_episode_id)  # the owner recorded at reservation stays\n'
          "other_run = NativeEventProvider('/srv/run', run_id='run-2', resource_id='host-a')\n"
          'try:\n'
          "    other_run.for_job(owner_episode_id='episode-7', job_ref='job-3', registry_ref='registry-1', "
          'original_binding=binding)\n'
          'except ValueError as error:\n'
          '    print(error)\n',
 'runs': 'python',
 'with': ('NativeEventBinding',
          'NativeEventProvider',
          'commit_service_exit_receipt',
          'ensure_native_event_target',
          'disposition',
          'NativeEventDisposition'),
 'seen_in': (('records/evolutionary_history_evidence_native_events.py',
              'the whole bridge: binding, provider, identity check, commit, registration, export and '
              'disposition'),
             ('records/sequence_homology_evidence_native_events.py',
              "the same code, importing the sequence homology kind's job-exit script and lifecycle"),
             ('records/experimental_activity_evidence_native_events.py',
              'the same bridge without NativeEventProvider: the binding is built directly by the caller and '
              'no run-level recovery is limited by a provider'),
             ('jobs/*_evidence_local_job_w*.py',
              'report: commits the exit first (the plain status file for an unbound job), then tries the '
              'statistics export and the event export each on its own, printing a coded line to stderr '
              'instead of raising'),
             ('jobs/*_evidence_native_lifecycle.py',
              'prepare_job stores the binding and the disposition path in the handle; resume_start registers '
              'the target before release; start_job leaves a bound, still prepared job in place on failure; '
              'status reads the disposition back as native_events_export; release removes its locks; '
              'run_blocking takes no binding'),
             ('jobs/evolutionary_history_evidence_homology_jobs.py',
              'HomologyJobs: _validate_native_event_binding, native_event_binding and native_event_targets '
              "compare the stored binding; recover_native_events repeats the export for this provider's jobs "
              'only'),
             ('jobs/sequence_homology_evidence_homology_jobs.py',
              'the same comparisons and recovery for the sequence homology kind')),
 'leads_to': (('jobs/lessons/job_wait/wait_for_job/waiting_on_a_job_one_read_by_time_or_by_its_exit_event.py',
               'how an Episode waits on the exit event this bridge publishes, and what the ledger does with '
               'it: the stable handle, an identical repeat accepted, a different one refused, what a parent '
               'may be shown'),
              ('records/lessons/sequence_homology_evidence_execution_recording/publish_native_statistics/a_finished_slow_run_is_written_once_into_the_shared_timings_by_one_export_that_the_exit_hook_and_recovery_share.py',
               "the other export the exit hook tries beside this one: the job's timing written once into "
               'shared stores, with its own retry'),
              ('jobs/lessons/sequence_homology_evidence_native_lifecycle/prepare_job/pathway_a_protected_local_run_from_its_reservation_to_its_collected_outcome.py',
               'the reservation the binding is written into, and why the handle is published last, so a '
               'visible handle always has its whole request on disk'),
              ('records/lessons/native_storage/retain_input/an_outside_program_runs_once_in_its_own_directory_on_measured_input_and_leaves_one_record_published_once.py',
               'how the receipt and the disposition are written whole, under a lock where two writers can '
               'meet, so that no reader sees half a file'))}
