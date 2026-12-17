LESSON = {'topic': 'Recording one timed attempt of a run once: a replay does nothing, a different measurement under '
          'the same identity is refused, a missing or cut-short time stays unknown, and the condition is the '
          'one reported before the run began',
 'use_when': 'the time a slow run took is measured by infrastructure and kept for later expectations, runs '
             'may fail, be cancelled, run out of resource or be seen only part way, and the same measurement '
             'can be exported by more than one route (an exit hook and a recovery pass, a retry after a '
             'failed export)',
 'files': ('task.py',),
 'with': ('RunHistory',),
 'says': 'A RunStatistic is one timing receipt of one physical attempt, and RunHistory.record appends it to '
         'the shared history once. Three things are kept honest by it.\n'
         '\n'
         'Once. The attempt digest identifies the physical attempt, apart from its inputs: exporting the '
         'same receipt again, or polling the same run, is the same attempt; a retry is another attempt with '
         'a new digest and adds a sample. record looks the digest up and appends in one serialized '
         'transaction: the same class and the same measurement returns the digest and writes nothing; a '
         'different class or measurement raises execution_attempt_measurement_conflict and the first stays, '
         'unknowns included. The source digest binds the receipt the time came from. Keep this shape '
         'wherever evidence reaches a store by more than one route: an identity of the physical event, '
         'check-then-append in one transaction, same content quiet, different content a loud conflict. In '
         'the library the exit hook (publish_native_statistics) and the recovery of a kept receipt '
         '(recover_native_measurement) both end in this call, which is why a replay must be harmless; the '
         'attempt digest there is made from the service unit, the boot and the start on the monotonic clock, '
         'never from a rounded duration or a role, and a conflict is reported up as '
         'statistics_identity_conflict.\n'
         '\n'
         "Unknowns stay unknown. The duration kind says what the number is: complete is a finished attempt's "
         'time; lower_bound is a censored time, at least this long; unmeasured has no number, and the record '
         'refuses one. A complete time needs an observed outcome (succeeded, failed, cancelled or '
         'resource_limit, never unknown), and a number must be finite and not negative. The reason is the '
         "module's own: censored or missing times cannot masquerade as completed jobs of no length. Failed "
         'and resource-limited attempts are kept with their outcome, so they are counted in a group of their '
         "own and not in the mean of successes. The library's recorder writes complete when the start and "
         'the end were read on the same boot and unmeasured otherwise, so no recorder in the library writes '
         'a lower_bound; it takes the outcome from the service result and the native receipt (a kill for '
         'memory is resource_limit; a missing receipt is otherwise a failure, and no return code is made '
         'up); its observed time is when the attempt was seen to end, not when it was exported. The second '
         'store fed by the same export keeps a lower_bound as censored and an unknown outcome as no success '
         'value.\n'
         '\n'
         'The condition is the one reported before the run. condition_ref names the report of the resource '
         'that stood when the attempt began; it is captured before the run is released and never worked out '
         'when the statistic is ingested, so a later outage notice cannot relabel an earlier attempt and a '
         "late export does not take today's label. record copies that report's state onto the row, and "
         'refuses a reference that names another resource or none it holds '
         '(execution_condition_resource_mismatch). An attempt whose condition could not be read before the '
         'run carries no reference and is grouped as unspecified, which is not normal; the run itself went '
         'ahead.\n'
         '\n'
         'Only typed fields cross: record takes an ExecutionClass and a RunStatistic and nothing else, with '
         'no free text and no dictionary of numbers.\n'
         '\n'
         'Fixed numbers: none. The outcomes, duration kinds and the digest and time formats are closed '
         'values of the form.',
 'shows': 'import os, tempfile\n'
          'from function_library.calculations.run_statistics import ExecutionClass, RunStatistic, '
          'RunHistory\n'
          '\n'
          "scope = ExecutionClass(phase='pairwise_sequence_alignment', backend='local', "
          "resource_id='local-development',\n"
          "                       implementation_sha256=None, parameters_sha256='0' * 64, memory_bytes=1, "
          'scratch_bytes=1,\n'
          '                       cpu_threads=None, query_residues=10, reference_residues=10, '
          'reference_records=1,\n'
          "                       reference_state='available')\n"
          '\n'
          "def stat(n, kind, seconds, outcome='succeeded', condition=None):\n"
          "    return RunStatistic(attempt_sha256=str(n) * 64, source_sha256='a' * 64,\n"
          "                        observed_at='2026-01-01T00:00:00+00:00', outcome=outcome, "
          'duration_kind=kind,\n'
          '                        elapsed_seconds=seconds, condition_ref=condition)\n'
          '\n'
          "for refused in (lambda: stat(1, 'unmeasured', 0.0, 'unknown'), lambda: stat(1, 'complete', 4.0, "
          "'unknown')):\n"
          '    try:\n'
          '        refused()\n'
          '    except ValueError:\n'
          '        pass\n'
          '    else:\n'
          '        raise AssertionError\n'
          '\n'
          'directory = tempfile.TemporaryDirectory()\n'
          "history = RunHistory(os.path.join(directory.name, 'history.sqlite'))\n"
          "degraded = history.set_condition(operation_sha256='3' * 64, resource_id='local-development', "
          "state='degraded',\n"
          "                                 reason='maintenance', reported_at='2026-01-01T00:00:00+00:00')\n"
          "first = history.record(scope, stat(1, 'complete', 40.0, condition=degraded))\n"
          "assert history.record(scope, stat(1, 'complete', 40.0, condition=degraded)) == first\n"
          'try:\n'
          "    history.record(scope, stat(1, 'complete', 41.0, condition=degraded))\n"
          'except ValueError as error:\n'
          "    assert str(error) == 'execution_attempt_measurement_conflict'\n"
          "history.set_condition(operation_sha256='4' * 64, resource_id='local-development', "
          "state='normal',\n"
          "                      reason='recovered', reported_at='2026-01-01T01:00:00+00:00')\n"
          'reader = history.reader(history.capture(scope))\n'
          'snapshot = reader.get(next(iter(reader.snapshot_refs)))\n'
          "assert [group['condition_state'] for group in snapshot['statistics']] == ['degraded']\n"
          'reader.close()\n'
          'history.close()',
 'runs': 'python',
 'seen_in': [('calculations/run_statistics.py',
              'RunStatistic refuses a number on an unmeasured time and a complete time of unknown outcome; '
              'RunHistory.record is the check-then-append, and copies the state of the condition the '
              'statistic names'),
             ('records/sequence_homology_evidence_execution_recording.py',
              'publish_native_statistics makes the attempt and source digests and the RunStatistic from the '
              'receipts; _measurement decides complete or unmeasured and the outcome; _export_measurement is '
              'the one write path and reports a conflict as statistics_identity_conflict; '
              'recover_native_measurement replays a kept receipt into the same call'),
             ('records/*_evidence_execution_recording.py',
              'the copies for the other kinds of evidence record the same way; the experimental activity '
              'copy has no recover_native_measurement, so only its exit hook reaches this call'),
             ('records/*_evidence_execution_memory.py',
              'import_native_statistic takes the same attempt into the second store, a lower_bound as '
              'censored'),
             ('jobs/ordinary_execution.py',
              'recover_pending_statistics replays kept receipts through the same export before a new '
              'expectation is captured')],
 'leads_to': (('calculations/lessons/run_statistics/RunHistory/a_shared_history_of_how_long_runs_take_written_by_infrastructure_and_read_as_frozen_snapshots.py',
               'the whole path this write is one step of: the key, the condition, the frozen snapshot and '
               'the read-only window'),
              ('records/lessons/sequence_homology_evidence_execution_recording/publish_native_statistics/a_finished_slow_run_is_written_once_into_the_shared_timings_by_one_export_that_the_exit_hook_and_recovery_share.py',
               'how the outcome and the duration kind are worked out from a native receipt, where the '
               'condition reference is captured before the run, and the two routes that meet at this call'),
              ('jobs/lessons/native_timing_information/record_native_measurement/a_received_run_time_is_kept_read_and_shown_as_a_typed_receipt_apart_from_the_science.py',
               'the other record of the same run: the receipt the Episode keeps in its own store, is shown '
               'in closed fields and is credited for once'))}
