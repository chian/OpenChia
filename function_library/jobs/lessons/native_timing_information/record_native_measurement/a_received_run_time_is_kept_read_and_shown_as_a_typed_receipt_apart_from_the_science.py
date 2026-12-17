LESSON = {'topic': 'A run time the Episode receives: kept as provenance apart from the science, read back through its '
          'type, shown in closed fields that say what kind of duration it is, and credited once',
 'use_when': 'an Episode runs slow programs whose host measures how long each took, and the Episode is to '
             'keep, see, report and be credited for those times without a timing being taken for a finding, '
             "a cut-short time being taken for a finished one, or a failed run's timing making the run look "
             'partly successful',
 'files': ('task.py', 'credit.py', 'messages/final_to_parent.py'),
 'with': ('read_measurement', 'measurement_fields'),
 'says': 'The point. A measured run time is a typed receipt from start to end of its path in the Episode: it '
         'is stored as provenance beside, never among, the records written as science; it is read back '
         'through its type, so what is shown is what was written; it is shown in closed fields whose '
         'duration_kind says whether the time is complete, a lower bound or unmeasured; and a newly received '
         'complete time earns monitoring credit once.\n'
         '\n'
         'The path.\n'
         '1. Kept. record_native_measurement(store, measurement, operation=, operands=) stores one typed '
         'NativeMeasurement (the execution class, the statistic and how the start condition was captured) as '
         'a canonical JSON artifact and one row of the table native_measurements (operation, operands, the '
         "artifact's reference), in one transaction, and returns the row's id. It refuses anything that is "
         'not a NativeMeasurement, runs no work and writes nothing to the shared history. In the example the '
         "native tool records it after a run that succeeded and, from the error's metadata, after one that "
         'failed, and keeps its reference apart from the records it wrote as science (with a comment: a '
         'timing receipt does not turn a failed scientific publication into a partly successful one), in the '
         'set of receipts the Episode has received.\n'
         '2. Read back. read_measurement(store, reference) reads the row, loads the artifact it names and '
         'rebuilds the NativeMeasurement with from_record, which checks the stored record against the type '
         "and refuses one that is not what was written. The tool's state query shows a 'native_execution' "
         'row with its measurement read so, and the credit reads every received receipt so: what an Episode '
         'is shown or paid for is the typed record, never a loose dictionary rebuilt by whoever reads it.\n'
         '3. Shown. measurement_fields lays one receipt out as MEASUREMENT_SCHEMA: receipt_ref, operation '
         'and phase (closed lists), outcome (succeeded, failed, cancelled, resource_limit, unknown), '
         'duration_kind (complete, lower_bound, unmeasured), duration_measure, elapsed_seconds, cpu_threads, '
         'the memory and scratch limits, and the query and reference residue counts. Every field is required '
         'and nothing else is allowed; elapsed_seconds, cpu_threads and the residue counts may be null. A '
         'lower bound (the run took at least this long) or an unmeasured time is neither a completed '
         'duration nor a zero, and an unknown CPU count stays null. The limits are the configured limits, '
         'not what the run used. The fields hold run characteristics only, no sequence, gene, annotation or '
         'result text, and an outcome or duration establishes no finding.\n'
         '4. Credited. NativeTimingInformation pays its information unit once for each physical attempt '
         '(told apart by its attempt digest) whose duration is complete and that the Episode did not '
         'inherit; its read_details pages the paid receipts in the fields of step 3, and report_sources '
         'names the two fields a report to the parent may draw from it (monitoring_information_credit, '
         'native_execution_measurements). That lesson says why learning a duration is progress of its own.\n'
         '\n'
         'Circumstance. Two records are made of one native run and they are not the same: this receipt in '
         "the Episode's own store, which the Episode received and is credited for, and the statistic the "
         "recording module's exporter writes into the shared history, from which later Episodes' "
         'expectations are drawn. Nothing on this path writes to the shared history. Keep the timing as '
         'provenance wherever a program can fail after running a long time: the time it took is still worth '
         'knowing, and kept apart from the science it cannot make a failed publication look like a partial '
         'success.\n'
         '\n'
         'Fixed numbers: none. The lists of operations, phases, outcomes, duration kinds and measures are '
         'the closed vocabulary of the form.',
 'seen_in': [('jobs/native_timing_information.py',
              'record_native_measurement, read_measurement, MEASUREMENT_SCHEMA with measurement_fields, and '
              'NativeTimingInformation: the four steps of the path'),
             ('tools/sequence_homology_evidence_tools.py',
              '_record_native_execution: kept after a run and after a failed run, the reference held apart '
              'from the written records; state.query: a native_execution row read back with its measurement'),
             ('records/sequence_homology_evidence_execution_recording.py',
              'NativeMeasurement: the typed receipt, and from_record, the check at every read'),
             ('records/sequence_homology_evidence_domain.py',
              'NATIVE_EXECUTION_OPERATIONS and the native_execution record schema'),
             ('calculations/run_statistics.py',
              'RunStatistic: a complete duration needs an observed outcome, an unmeasured one holds no '
              'seconds')],
 'leads_to': (('jobs/lessons/native_timing_information/NativeTimingInformation/monitoring_information_for_a_newly_received_duration.py',
               'step four whole: what is paid, once per attempt, and why it is kept apart from scientific '
               'credit'),
              ('records/lessons/sequence_homology_evidence_execution_recording/publish_native_statistics/a_finished_slow_run_is_written_once_into_the_shared_timings_by_one_export_that_the_exit_hook_and_recovery_share.py',
               'how the outcome and the duration kind of the receipt are worked out from what the run left, '
               'and the other record of the run written into the shared timings'),
              ('jobs/lessons/duration_curve/fitted/an_expected_duration_learned_from_the_jobs_measured_before.py',
               'how times measured before become what the next decision is shown to expect: a curve on a '
               'ledger, or the exact class in the shared history'))}
