LESSON = {'topic': 'A protected local run of an outside program: one job kept on disk, reserved in full, released '
          'only under limits read back from the kernel, its end recorded by the machine, and collected so '
          'that three kinds of ending stay apart',
 'use_when': 'running an outside program, or a program of your own, on the same machine under a memory and '
             'disk limit, so that the run outlives the Episode or process that launched it, can be resumed '
             'or replayed after a crash without running twice, and ends in a result that says whether the '
             'program answered, the machine stopped it, or it never started',
 'files': ('task.py',),
 'with': ('start_prepared', 'resume_start', 'collect', 'NativeJobHandle', 'start_job'),
 'says': 'A job is one handle file on disk, and every step of its life is a step any process can take from '
         "that file. NativeJobHandle holds only the file's path and rereads it on every operation (a handle "
         'of another version is refused), so nothing about the job lives in the memory of the process that '
         'launched it: the launching Episode can end, a monitoring Episode given the path finds exactly this '
         'job, and a replay after a crash finishes the same job instead of starting a second one.\n'
         '\n'
         'The path, in order.\n'
         '1. Reserve (prepare_job). Every check that needs no running service comes first: the command is a '
         "list of non-empty strings; stdout, stderr and the handle lie inside the job's own directory and "
         "differ; no handle is there yet; user systemd is present; the job fits the whole workflow's budget "
         "(its memory is not above the workflow's bound and its directory lies inside the workflow's run "
         'directory); the inputs already staged do not by themselves pass the scratch limit. Then the '
         'request the unit will run is written (command, directory, the per-file size limit, the paths of '
         'the handshake files, environment), its sha256 goes into the handle, and the handle is published '
         'last, by a write that is seen whole or not at all. A visible handle therefore always has its whole '
         'request on disk, and a crash before it appears cannot have dispatched anything, so the launch is '
         'simply made again. The control files carry a random token, so their names cannot collide with '
         "another job's files in the same directory. Timing starts at dispatch, so a reservation that waits "
         'is never counted as run time.\n'
         '2. Admit, then dispatch once (start_prepared). First the workflow budget is checked to be the one '
         'recorded at preparation (whole_workflow_budget_identity_conflict otherwise), so a job reserved '
         'under one workflow is never dispatched or resumed under another; resume_start makes the same '
         "check. The request's digest is checked again, and the job's memory and scratch bytes are reserved "
         "in the machine's shared capacity ledger before anything is submitted (the thread count is recorded "
         'but admits nothing: only bytes are capacity there). A full ledger refuses with '
         'local_resource_busy, which is retryable and keeps the prepared handle for the same job; a request '
         "larger than the whole ledger is refused for good. The handle is rewritten with stage 'submitting', "
         "the start time and the boot, and only then is systemd-run called: MemoryMax equal to the policy's "
         "memory, MemorySwapMax=0, KillMode=control-group, OOMPolicy=kill, the workflow's CPU quota, the "
         "workflow's slice and a binding to the workflow's unit, output to the two files, and an exit hook. "
         "If dispatch raises while the handle still says 'prepared', the reservation is given back, since "
         "nothing can have been submitted; once it says 'submitting' the reservation is kept, because a unit "
         "may exist. A handle past 'prepared' never reaches systemd-run again: it goes to resume_start, "
         'which returns a handle whose release file already exists as it is, so a replay after a crash '
         'completes the same unit.\n'
         "3. Verify, then release (resume_start). The program the unit runs checks the request's digest "
         "(exit 2 if it differs), sets the kernel's hard per-file size limit to the scratch limit and core "
         'dumps to none, writes a ready file carrying the digest, and waits. resume_start waits for that '
         "file (raising if the unit failed, went inactive or vanished first, or if the caller's cancel_event "
         'is set), then reads the limits back from the kernel (memory.max, memory.swap.max and cpu.max of '
         "the unit's own cgroup) and the unit's properties, and refuses unless every one equals what was "
         'asked (cgroup_limits_not_verified). There is no fallback to running unprotected. Only then is '
         "stage 'released' written, with the verified values, and the release file touched. No command runs "
         'before release, so a failed verification or a cancel before it costs nothing.\n'
         "4. Run under watch (main of the program the unit runs). The command starts with the request's "
         "environment and with TMPDIR, TMP and TEMP set to the job's directory, so its temporary files count "
         "too. Every 0.05 s the program measures the directory's allocated bytes, keeps the peak, and kills "
         'the command if the peak passes the scratch limit; it measures once more at the end. It writes a '
         "result receipt: start and end times, the command's own return code (a negative number is the "
         'signal that ended it), the scratch peak, a resource failure, and an execution failure (exit 127, '
         "with the exception type and errno) if the command could not start. The command's code stays in the "
         "receipt and is never relabelled as the program's own exit. The program is in the same control "
         'group as the command, so the watch outlives any Episode that launched or monitors it.\n'
         "5. Record the end (report, the unit's exit hook). The service's own result, exit code and exit "
         'status are committed to the status file first; only then are the optional exports (timings for a '
         'history, events for a ledger) tried, each on its own, a failure printing one line of JSON with a '
         "code and the exception's type and harming neither the exit already written nor the next export. "
         'The lifecycle passes the handle to the hook only when statistics or events are bound. A missed '
         'export can be made again later from the handle without running anything: the homology registries '
         'of the sequence-homology and evolutionary-history copies do this (recover_statistics, '
         'recover_native_events); the experimental-activity copy has no registry that does.\n'
         '6. Collect (collect). A job not yet terminal is refused (local_job_not_collectable). A finished '
         'one ended in one of three ways, and they are kept apart: the machine stopped it '
         '(local_job_resource_limit naming the resource, its limit and the evidence: a service result of '
         "'oom-kill' is memory, the receipt's own scratch failure is scratch, a return code of minus SIGXFSZ "
         'is one file over the per-file limit); it never ran (local_job_execution_error: no receipt, or a '
         'receipt saying the command did not start); or the program answered, and its return code comes back '
         'as a value in a LocalJobResult with the paths of stdout and stderr and the metadata of the run. A '
         "nonzero code is not an error here: whether it means 'no hits', 'bad input' or 'failed' is the "
         "caller's to read, and a failed run's output files may hold valid partial output. Memory is named "
         "only from the service manager's own result, never guessed from an exit code: when the memory limit "
         'kills the control group, the program dies with the command and leaves no receipt, and the service '
         'result is what tells.\n'
         '\n'
         'When to take this path: the run must outlive its launcher, be found again by another Episode, or '
         'survive a replay, and the limits are the point: there is no fallback to running unprotected. A '
         'detached registry (an order recorded, inputs staged, a submission made once, a status read at the '
         "Episode's pace) is built on these steps as they are; a short command awaited in one call goes "
         'through the very same steps by run_local_job.\n'
         '\n'
         'Fixed numbers: 0.01 s (the wait for the ready file), 0.05 s (the scratch watch), TimeoutStopSec=15 '
         'with SendSIGKILL (how long a stopping unit is given before it is killed), and the exit statuses 2 '
         'and 127 of the program are how the machine is driven; no decision of an Episode turns on any of '
         "them. The limits come from the caller's LocalJobPolicy and the CPU quota from the workflow's own "
         'bound (100 percent, one CPU); none is chosen here.',
 'seen_in': (('jobs/sequence_homology_evidence_native_lifecycle.py',
              'the plainest copy: prepare_job, start_prepared with _dispatch_prepared, resume_start and '
              "collect, in that order; a handle past 'prepared' must carry its capacity reservation"),
             ('jobs/evolutionary_history_evidence_native_lifecycle.py',
              'the same code apart from its imports, except that resume_start checks a capacity reservation '
              'only when the handle carries one'),
             ('jobs/experimental_activity_evidence_native_lifecycle.py',
              'the same lifecycle; resume_start likewise accepts a handle with no capacity reservation, and '
              'the check that the workflow budget is still the recorded one is written out inline in '
              'start_prepared and resume_start, and resume_start does not reopen the record of the local '
              'resources; its one caller is the blocking route of the PDF tools, which binds neither '
              'statistics nor events, so its exit hook writes only the plain status file'),
             ('jobs/sequence_homology_evidence_local_job_w*.py',
              'main: the digest check, the per-file limit, the ready and release handshake, the scratch '
              'watch and the result receipt; report: the exit committed first and each export after it on '
              'its own'),
             ('jobs/evolutionary_history_evidence_local_job_w*.py',
              'the same program; only the records modules its exit hook imports differ'),
             ('jobs/experimental_activity_evidence_local_job_w*.py',
              'the same program; only the records modules its exit hook imports differ'),
             ('jobs/sequence_homology_evidence_homology_jobs.py',
              'the detached registry on this path: _submit prepares the job, marks the submission in its own '
              'record, and only then calls start_prepared; its status turns status and collect into an '
              'outcome and a failure code'),
             ('jobs/evolutionary_history_evidence_homology_jobs.py',
              'the same registry for its own kind of evidence'),
             ('records/native_receipt_file.py',
              'atomic_json: the same text as the atomic_json of each program file, which the request, the '
              'handle and every receipt of this path are written with, whole or not at all')),
 'leads_to': (('jobs/lessons/sequence_homology_evidence_native_lifecycle/status/a_job_is_read_without_acting_on_it_and_what_was_not_seen_stays_unknown.py',
               'reading a job at any time without acting on it, and timing it only where the time is true'),
              ('jobs/lessons/sequence_homology_evidence_native_lifecycle/cancel/a_stop_is_confirmed_before_capacity_is_freed_or_files_deleted_and_an_async_waiter_waits_for_it.py',
               'stopping, waiting and cleaning up so that nothing is freed or deleted under a live process'),
              ('jobs/lessons/sequence_homology_evidence_local_jobs/run_local_job/a_step_with_no_wait_blocks_and_one_with_a_real_wait_is_handed_off_through_the_same_job.py',
               'when a step waits for this job in one call and when it is handed off'),
              ('jobs/lessons/sequence_homology_evidence_local_jobs/LocalJobPolicy/the_limits_are_the_callers_memory_and_scratch_and_a_variation_decides_whether_a_missing_one_is_filled.py',
               'where the memory and scratch limits come from and how scratch is measured'),
              ('jobs/lessons/sequence_homology_evidence_homology_jobs/HomologyJobs/a_registry_of_slow_searches_that_episodes_share_by_reference.py',
               'a registry that orders, stages and submits detached jobs on this path, each step safe to '
               'repeat'),
              ('records/lessons/sequence_homology_evidence_execution_recording/publish_native_statistics/a_finished_slow_run_is_written_once_into_the_shared_timings_by_one_export_that_the_exit_hook_and_recovery_share.py',
               'what the exit hook exports after the exit, and how a missed export is made again'),
              ('jobs/lessons/resource_local/execute_on_local_resource/where_a_job_runs.py',
               'the other places a job can be sent when it should not run on this machine, and what every '
               'route keeps the same'),
              ('jobs/lessons/native_blast_local/prepare_local_blast/pathway_one_attempt_from_its_reservation_to_graded_facts.py',
               'a whole attempt of an outside search built on this path, where the run is one step between a '
               'reservation of its own and the sealed capture, custody and grading of what it left'))}
