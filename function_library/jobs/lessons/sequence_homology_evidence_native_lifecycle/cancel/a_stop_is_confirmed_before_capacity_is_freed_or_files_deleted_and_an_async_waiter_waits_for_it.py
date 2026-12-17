LESSON = {'topic': 'Stopping a job is confirmed before its capacity is freed or its files deleted, and an async '
          'waiter that is cancelled waits for the process tree to be gone',
 'use_when': 'cancelling or abandoning a job that runs in its own process tree; writing the wait of a '
             'blocking call and the cleanup after it; awaiting a blocking native call from async code that '
             'may itself be cancelled',
 'files': ('task.py',),
 'with': ('release', 'wait_job', 'run_blocking'),
 'shows': 'import asyncio\n'
          'from function_library.jobs.sequence_homology_evidence_local_jobs import run_cancellable_native\n'
          '\n'
          'def adapter(value, cancel_event=None):\n'
          '    return value + 1\n'
          '\n'
          'assert asyncio.run(run_cancellable_native(adapter, 1)) == 2\n'
          'try:\n'
          '    asyncio.run(run_cancellable_native(adapter, 1, cancel_event=None))\n'
          'except ValueError as error:\n'
          "    assert str(error) == 'async_local_job_owns_cancel_event'\n"
          'else:\n'
          "    raise AssertionError('the waiter owns the cancel event')\n",
 'runs': 'python',
 'says': 'Wherever one process owns files another may still be writing, the order is: stop, confirm, then '
         'free and delete.\n'
         '\n'
         "cancel(handle) kills every process of the job's control group and stops the unit, without trusting "
         'the exit codes of those two calls, then reads the unit again: only if it is inactive, failed or '
         'not found is the capacity reservation given back; otherwise it raises local_job_stop_unconfirmed '
         'and keeps it. Stopping is a fact about processes, not a verdict on the work. The job is a unit '
         'apart from its launcher, so any process that holds the handle can cancel it.\n'
         '\n'
         'release(handle) deletes the control files (request, ready, release, status, result, launcher, '
         "export files, their '.writing' and lock files, and the handle last) and clears the unit's failed "
         'state, only when status says the unit is quiescent (else '
         'local_job_cleanup_requires_quiescent_unit). stdout and stderr are not among them, so the output '
         'and the returned metadata stay. A detached caller that still wants the handle and receipts does '
         'not call release.\n'
         '\n'
         "wait_job(handle) only looks, every 0.05 s, and never submits: a terminal job returns collect's "
         'result; a set cancel_event raises local_job_cancelled; execution_unknown raises at once '
         '(local_job_execution_unknown) rather than wait for an outcome that will not come. On any '
         'exception, a cancellation included, a unit still live is cancelled, and a quiescent one only has '
         'its reservation freed: a missing outcome stays an error, but a stopped unit proves the capacity '
         'can go back. run_blocking ends in a finally that cancels a unit not yet quiescent and then '
         'releases, so a blocking call leaves no running process and no control files whatever went wrong; '
         'an OSError or a subprocess error becomes local_job_boundary_unavailable. start_job, if starting '
         'raises, cancels the unit it may have made instead of submitting another (unless events are bound '
         'and the job is still only prepared, when nothing was submitted).\n'
         '\n'
         'From async code, run_cancellable_native(function, ...) runs the blocking function in a thread with '
         'a cancel_event of its own (a caller may not pass one). When the awaiting task is cancelled it sets '
         'the event and keeps waiting, through any further cancellations, until the function has returned, '
         "and then re-raises: the code's reason is that a repeated cancellation must not let the caller "
         'delete live scratch. It does not make an arbitrary function stoppable: the function must read '
         'cancel_event and reap its jobs before returning, as run_local_job does, and a function that '
         'ignores the event is simply waited for.\n'
         '\n'
         'Fixed numbers: 0.05 s is the pace of the wait inside one blocking call, a cadence of the machine; '
         'a detached job is looked at with status at the pace the Episode chooses. No decision of an Episode '
         'turns on it.',
 'seen_in': (('jobs/sequence_homology_evidence_native_lifecycle.py',
              'cancel, release, wait_job, run_blocking and the cancel in start_job'),
             ('jobs/evolutionary_history_evidence_native_lifecycle.py', 'the same code'),
             ('jobs/experimental_activity_evidence_native_lifecycle.py', 'the same code'),
             ('jobs/sequence_homology_evidence_local_jobs.py',
              'run_cancellable_native, and run_local_job_async, which is run_local_job awaited through it'),
             ('jobs/evolutionary_history_evidence_local_jobs.py', 'the same two'),
             ('jobs/experimental_activity_evidence_local_jobs.py',
              'run_cancellable_native only; there is no run_local_job_async, and the tool awaits its PDF '
              'calls through run_cancellable_native itself'),
             ('tools/sequence_homology_evidence_tools.py',
              '_native_thread_async awaits every native adapter through run_cancellable_native'),
             ('tools/experimental_activity_evidence_tools.py',
              'awaits pdf_native through run_cancellable_native')),
 'leads_to': (('jobs/lessons/sequence_homology_evidence_native_lifecycle/prepare_job/pathway_a_protected_local_run_from_its_reservation_to_its_collected_outcome.py',
               'the life of the job this stops and cleans up'),
              ('jobs/lessons/sequence_homology_evidence_native_lifecycle/status/a_job_is_read_without_acting_on_it_and_what_was_not_seen_stays_unknown.py',
               'the states a job is read in, what terminal needs, and why a job whose end was not seen keeps '
               'its capacity until a stop is confirmed'),
              ('jobs/lessons/sequence_homology_evidence_local_jobs/run_local_job/a_step_with_no_wait_blocks_and_one_with_a_real_wait_is_handed_off_through_the_same_job.py',
               'the blocking call whose wait and cleanup these are'))}
