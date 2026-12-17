LESSON = {'topic': 'Reading a job without acting on it: five states, a finish that needs both the exit receipt and a '
          'stopped unit, a time given only within one boot, and unknown kept as unknown',
 'use_when': 'reporting the state of a running or finished job to a monitoring Episode or a parent; timing a '
             'job whose start and end are recorded by different processes or may lie on both sides of a '
             'reboot; any job whose end can be missed (a crash, a reboot, a unit that vanished)',
 'files': ('task.py',),
 'says': "status(handle) answers from the handle, the unit's properties and the two receipts, and submits, "
         "signals or resubmits nothing. It gives one of five states: 'prepared' (the handle only; no unit "
         "exists), 'starting' (the unit is live but not released), 'running' (live and released), 'returned' "
         "(the exit hook's receipt is there and the unit is no longer live: inactive, failed or not found), "
         "and 'execution_unknown' (anything else, such as a unit that is gone with no exit receipt). "
         "'terminal' needs both the receipt and the quiescent unit, because the exit hook writes its receipt "
         'while the service is still stopping. An unknown is never turned into success, failure or a zero '
         'duration: it reaches the parent as an answer it can act on.\n'
         '\n'
         "Times. Every time on this path is stamped with the UTC time, the monotonic clock and the kernel's "
         'boot id: the start in the handle, when dispatch begins, and, by event_time in the program the unit '
         "runs, the ready file, the receipt's start and end and the exit hook's end. Elapsed seconds are the "
         'monotonic difference between the recorded start and the end the exit hook stamped, or now for a '
         'live job, and are given only when both readings belong to the same boot; otherwise elapsed is '
         'None, never a guess. The monotonic clock does not move when the wall clock is set, but it restarts '
         'at boot, which is why the boot travels with each reading. Since the end is stamped when the '
         'service ends, the time a finished job waits before anyone looks is never counted as its run. The '
         'measure is named in the result (systemd_service_wall_seconds).\n'
         '\n'
         "The view also holds the service's exit, the native receipt (return code, scratch peak), any "
         "published exports, and for stdout and stderr whether each exists and its size. It can say 'running "
         "for so many seconds, so many bytes written', and nothing of how far the program has got.\n"
         '\n'
         "One effect beyond reading: when status sees the job terminal it gives back the job's capacity "
         'reservation, so capacity returns as soon as anyone sees the end, even if no one ever collects. '
         'status never gives back the reservation of a job whose execution is unknown: that is done only by '
         'a call that confirms the unit stopped (wait_job as it raises on a quiescent unit, cancel, or '
         'release).\n'
         '\n'
         'Use it for a detached job that an Episode looks at at its own pace (the homology registry maps '
         'these states to an outcome of pending, succeeded, failed or unknown); a blocking call reads the '
         'same view in wait_job. The three copies of the lifecycle hold the same status.',
 'seen_in': (('jobs/sequence_homology_evidence_native_lifecycle.py',
              'status: the five states, terminal, elapsed time within one boot, and the reservation given '
              'back'),
             ('jobs/evolutionary_history_evidence_native_lifecycle.py', 'the same status'),
             ('jobs/experimental_activity_evidence_native_lifecycle.py', 'the same status'),
             ('jobs/*_evidence_local_job_w*.py',
              'event_time stamps the start and end; report writes the end this view reads; main writes the '
              'native receipt'),
             ('jobs/sequence_homology_evidence_homology_jobs.py',
              'HomologyJobs.status turns this view into the state, outcome and per-output availability a '
              'monitor is shown'),
             ('jobs/evolutionary_history_evidence_homology_jobs.py',
              'the same, for its own kind of evidence')),
 'leads_to': (('jobs/lessons/sequence_homology_evidence_native_lifecycle/prepare_job/pathway_a_protected_local_run_from_its_reservation_to_its_collected_outcome.py',
               'the whole life of the job this reads'),
              ('jobs/lessons/sequence_homology_evidence_native_lifecycle/cancel/a_stop_is_confirmed_before_capacity_is_freed_or_files_deleted_and_an_async_waiter_waits_for_it.py',
               'the calls that confirm a unit has stopped, the only ones that give back the capacity of a '
               'job whose end was not seen'),
              ('jobs/lessons/sequence_homology_evidence_homology_jobs/HomologyJobs/a_registry_of_slow_searches_that_episodes_share_by_reference.py',
               'what a registry makes of this view for the Episode that monitors the job: an outcome in four '
               'words and which outputs exist'),
              ('jobs/lessons/job_wait/wait_for_job/waiting_on_a_job_one_read_by_time_or_by_its_exit_event.py',
               'how an Episode waits on a detached job before such a read: a set time then one status, or a '
               'wake on the exit event of the job'))}
