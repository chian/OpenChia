LESSON = {'topic': 'A registry on disk through which one Episode orders and launches a slow search and other Episodes '
          "monitor and read it by reference; where the CPU count is the Episode's choice and where it is "
          'bounded',
 'use_when': 'a slow search or other long program that one Episode starts and others check on or read later, '
             'possibly after a restart or a replayed call; making a launch safe to repeat by an operation '
             'key; handing a running job to another Episode with nothing of the launcher needed; reporting a '
             'job whose progress cannot be measured; splitting what the caller fixes for a job from what the '
             'Episode picks',
 'files': ('task.py', 'messages/final_to_parent.py', 'messages/read_from_parent.py'),
 'says': 'HomologyJobs carries one query against one reference set from a choice to a running job and back, '
         'in separate steps that are each safe to repeat, and lets other Episodes reach the job only through '
         'references. It serves the tools of launching, monitoring and reading results and chooses none of '
         'them: it does not prescribe their order, score work, estimate yield, interpret a match, or call '
         'the end of a process a scientific completion. The registry is a directory: configuration.json (a '
         'registry reference, the executable and the reference database each with its sha256, the job '
         'limits, the CPU setting, and the search modes when the caller gave any), a SQLite file of orders, '
         'handoff receipts and monitoring samples, and one folder per job.\n'
         '\n'
         'WHAT THE CALLER FIXES AND WHAT THE EPISODE PICKS. The caller fixes, when it creates the registry, '
         'the executable and the reference database (each by digest), the job limits (a LocalJobPolicy), '
         'max_cpu and, optionally, the search modes on offer; there are no defaults, and create refuses a '
         'max_cpu that is not a positive int, a policy of another type, and a mode list that is empty, '
         'repeats a mode or names one the code does not know. SEARCH_MODES is a closed table from a mode to '
         'command-line flags: native_defaults adds none, maximum_sensitivity adds --max. The Episode picks, '
         'at order, the CPU count and, when the registry lists modes, one of them. Both become part of the '
         'job and cannot change afterwards: configure accepts only the stored count '
         '(selected_job_cpu_is_immutable), and the same operation key with another count or mode is a '
         'conflict. With no mode list the registry runs native defaults and its orders carry no mode '
         'column.\n'
         '\n'
         'THE PATH OF ONE JOB. (1) order(query_ref, query_fasta, cpu, operation_key, search_mode) only '
         'records the choice; it stages and submits nothing. The job reference is made from the registry, '
         'the key, the query reference, the normalised query, the count and (with modes) the mode, so the '
         'same key with the same operands gives back the same job and a replayed launch can never make a '
         'second one; the same key with other operands raises homology_order_identity_conflict. (2) '
         'environment(job_ref) shows the facts a launching Episode has before it commits time and resources: '
         'whether the executable and the database are there, the CPU setting, the chosen count, whether '
         'inputs are staged, whether submission was requested, the job limits and, when modes are on offer, '
         'the mode. configure checks that the executable is still executable and still has its digest. (3) '
         "stage copies the reference database and writes the query into the job's own folder, checks the "
         "copy's digest, and checks the scratch room before the copy (counting the bytes about to be "
         "written) and after. The code's comment gives the reason for the copy: a private snapshot means the "
         'job shares no mutable input bytes with anyone, the original stays reusable, and no network fetch '
         'happens. Valid files already there are kept, a missing query can be restored while the job is only '
         'reserved, and once it is submitted its inputs are immutable (submitted_job_inputs_are_immutable). '
         '(4) submit takes a kernel file lock on the job, which disappears with its process, so no '
         'stale-process rule or retry count decides whether another launch may go on; it requires staged '
         'inputs, checks by digest that the program and the database snapshot, and by its text that the '
         'query, are exactly those registered, builds the command with the one constructor that is also used '
         "to check every later read of the job's handle (native_handle_does_not_describe_registered_job), "
         'reserves the job in full on disk (prepare_job), only then marks submission_requested, and then '
         'dispatches (start_prepared). Because the complete reservation comes before the marker, a crash on '
         'either side of it is repaired by finishing dispatch of exactly that never-dispatched job '
         '(resume_start does this under the same lock). A second submit returns new_submission False and the '
         'current status. A request marked with no reservation on disk is never run: absence does not '
         'authorise execution, and the job reports submission_unconfirmed. A statistics binding and an event '
         'binding given at submit are stored in the reservation and cannot be changed for that job '
         'afterwards.\n'
         '\n'
         'WHAT A MONITOR IS SHOWN. status(job_ref) gives the state (not_submitted, prepared, '
         'submission_unconfirmed, starting, running, returned, execution_unknown), an outcome in four words '
         '(pending, succeeded, failed, unknown), the elapsed seconds and how they were measured, the native '
         'return code, a failure code and the resource that ran out when there is one, and for each declared '
         'output (native_text, native_stderr, hit_table, domain_table) whether it exists, its bytes, and '
         'writer_closed. A returned job is succeeded with return code 0, failed with native_nonzero_exit '
         "otherwise, or failed with the typed error's code when collecting it raised; a job whose execution "
         'or submission cannot be established is unknown, which is not failure and is never turned into one. '
         'progress_kind says outright that what is reported is execution state and output bytes and not a '
         'fraction of the search: no percentage is given, because none can be measured. writer_closed means '
         'only that the job is terminal and the file exists, not that the file is complete or right, and the '
         'outputs are listed for a failed job as for any other. This is the shape to copy where the thing '
         'waited on has no honest progress measure: give the Episode the facts that exist, in a fixed '
         'vocabulary, and let it decide from them how long to wait.\n'
         '\n'
         'WHAT CROSSES TO ANOTHER EPISODE. handoff(job_ref) exists only once the job is truly dispatched (a '
         'recorded request with a reservation past prepared; otherwise job_submission_handoff_unresolved), '
         'so a job that is only reserved gives the parent nothing usable. It is a closed form '
         '(HANDOFF_SCHEMA) of six fields: the job reference, the registry reference, the backend name and '
         'the names of three interfaces (status, progress, results); it holds no output, count or state, and '
         'its references must resolve in this registry (resolve). receive(handoff) checks the form, requires '
         "it to equal the registry's own handoff for that job, and returns the status checked against "
         'STATUS_SCHEMA. check_handoff proves the handoff the way a monitor would use it: it opens a new '
         "registry object on a new connection to the same directory, so that, in the code's words, no "
         "launching object's process, database connection or memory is needed, and it keeps the first check "
         'as a receipt (the handoff, the first sample and when it was taken); later checks still exercise '
         "the receiver but add no second receipt. sample(handoff, operation_key) is a monitor's look made "
         'repeatable: the first call under a key stores the status with its time, a replay under the same '
         'key returns the stored sample and does not read the clock again as if it were new, and the same '
         'key for another job is a conflict. result_file(handoff, role) receives first, then gives the path '
         "of one declared output that exists. Use this where the parent's next decision (look again, wait, "
         'read the results) needs only the state, outcome, elapsed time and which outputs exist.\n'
         '\n'
         'WHAT IS RETRIED AFTER THE JOB. recover_statistics(job_ref=None) goes over submitted jobs that have '
         'a reservation and calls the statistics export again; it runs nothing and decides nothing for an '
         'Episode, and the export is safe to repeat (one writer holds its disposition file and the shared '
         'history drops a repeat of one physical run). If the receipt cannot be read, it reports unavailable '
         'with statistics_receipt_unreadable and keeps that in statistics_recovery.json in the job folder, '
         'outside the native outputs; if even that cannot be written it says diagnostic_persisted False; on '
         'success it removes a stale diagnostic, and a failure to remove it is reported as '
         'diagnostic_cleanup_failed, a different thing from a failed export. Optional statistics never erase '
         'work that already returned. recover_native_events does the same for exit events, but first '
         "compares the binding stored in the job's reservation with the provider's execution directory, run "
         'id and resource id, and leaves foreign or unbound jobs untouched; native_event_targets only reads '
         'an existing registration and never registers, exports or polls.\n'
         '\n'
         "The command is the configured executable with --cpu N, the mode's flags, the two table outputs, "
         'the query file and the reference file. The registry is the shape for one query against one '
         'reference set, run on this machine and left running; a command with nothing else to wait for is '
         'run_local_job instead. execution_expectations opens a registry to rebuild the class of an assigned '
         "job; the launching, monitoring and results tools that the handoff's interface names stand for are "
         'ordinary tools of a go, built over these methods.\n'
         '\n'
         'THE VARIATION: WHAT max_cpu MEANS. The two copies differ in this alone (apart from their imports '
         'and the version mark of the configuration, which keeps a registry made by one copy from being '
         'opened by the other). In the evolutionary-history copy max_cpu is an admission bound: order and '
         'configure refuse a count above it (cpu_outside_caller_allocation), environment shows it, and that '
         "copy's execution class is built only for counts within it. In the sequence-homology copy any "
         'positive count is accepted; max_cpu is kept under historical_forecast_configuration, and its '
         'docstring says it is no admission bound: it only lists the counts a duration forecast can be asked '
         'about (configured_cpu_forecasts, 1 to max_cpu), to which cpu_forecast_choices adds every count '
         'already chosen in this registry, and environment shows both for an ordered job. Since environment '
         'needs a job that is already ordered, and the count is fixed at order, the forecast for a count not '
         'yet chosen comes from the class HomologyStatistics.execution_class_for_query builds, which needs '
         "no registry row. In both copies the run itself is held to the environment's CPU quota by its "
         'systemd unit whatever count was picked. A designer takes the bound where the number is the '
         'allocation the caller really grants and an order beyond it should be refused before anything is '
         'staged; and takes the forecast-only form where the number would otherwise decide for the Episode '
         'how many threads to spend on a search, which an Episode that sees the forecasts for its situation '
         'should decide. A fixed number is fine when it does not take away such a decision.\n'
         '\n'
         "Fixed numbers: none are the registry's to choose; the CPU setting, the job limits and the modes "
         "are the caller's. The output file names are fixed names of files, and no decision turns on them.",
 'seen_in': (('jobs/sequence_homology_evidence_homology_jobs.py',
              'HomologyJobs whole: order, environment, configure, stage, submit, status, handoff, receive, '
              'check_handoff, sample, result_file, the two recoveries; configured_cpu_forecasts and '
              'cpu_forecast_choices are particular to this copy, and order and configure accept any positive '
              'count'),
             ('jobs/evolutionary_history_evidence_homology_jobs.py',
              'the same registry; order and configure refuse a count above max_cpu, which sits at the top of '
              'the configuration and is what environment shows'),
             ('jobs/sequence_homology_evidence_native_lifecycle.py',
              'prepare_job, start_prepared, resume_start, status and collect: the reservation submit makes, '
              'the dispatch it finishes, and the view a status is made from'),
             ('jobs/evolutionary_history_evidence_native_lifecycle.py',
              'the same lifecycle for the other copy'),
             ('jobs/sequence_homology_evidence_local_jobs.py',
              "LocalJobPolicy, the caller's limits; check_scratch_budget, called around the copies stage "
              'makes'),
             ('forms/sequence_homology_evidence_communication.py',
              'validate_form: the closed-form check the handoff and the status pass through'),
             ('records/sequence_homology_evidence_execution_recording.py',
              'HomologyStatistics: the optional recorder submit binds to the job, built from the same '
              'normalised query and configuration; accepts any positive count; publish_native_statistics is '
              'the export recover_statistics retries'),
             ('records/evolutionary_history_evidence_execution_recording.py',
              "the same recorder; execution_class_for_query refuses a count above the registry's max_cpu"),
             ('records/sequence_homology_evidence_native_events.py',
              'NativeEventBinding and publish_native_events: the binding submit stores and the export '
              'recover_native_events repeats'),
             ('jobs/sequence_homology_evidence_local_job_w*.py',
              'report: the exit hook whose missed or failed exports the recoveries repeat'),
             ('jobs/evolutionary_history_evidence_local_job_w*.py', 'the same exit hook for the other copy'),
             ('jobs/execution_expectations.py',
              'for_homology and _assigned_class: open the sequence-homology registry, require its '
              "configuration unchanged and the assignment to match a job's row, and rebuild that job's "
              'class')),
 'leads_to': (('jobs/lessons/sequence_homology_evidence_homology_jobs/ref/a_thing_is_named_by_the_hash_of_a_fixed_form_of_what_identifies_it.py',
               'how the job, the receipt and the sample get the names that make each step safe to repeat, '
               'and how the program and the database are pinned by digest'),
              ('jobs/lessons/sequence_homology_evidence_native_lifecycle/prepare_job/pathway_a_protected_local_run_from_its_reservation_to_its_collected_outcome.py',
               'the reservation that submit makes before it marks the request'),
              ('jobs/lessons/sequence_homology_evidence_native_lifecycle/status/a_job_is_read_without_acting_on_it_and_what_was_not_seen_stays_unknown.py',
               'the view under status: the states, the elapsed time, and what stays unknown'),
              ('jobs/lessons/sequence_homology_evidence_local_jobs/run_local_job/a_step_with_no_wait_blocks_and_one_with_a_real_wait_is_handed_off_through_the_same_job.py',
               'the other shape: a command with nothing else to wait for runs and blocks inside one call '
               'through the same protected job'),
              ('records/lessons/sequence_homology_evidence_execution_recording/publish_native_statistics/a_finished_slow_run_is_written_once_into_the_shared_timings_by_one_export_that_the_exit_hook_and_recovery_share.py',
               'the export recover_statistics repeats, and the class of a search built before it is ordered '
               'from the same query and configuration, which the forecasts for a CPU count come from'))}
