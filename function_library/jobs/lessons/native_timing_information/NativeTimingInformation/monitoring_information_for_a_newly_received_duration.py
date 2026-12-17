LESSON = {'topic': 'Credit for monitoring that is paid once for each newly received complete duration, apart from '
          'scientific credit',
 'use_when': 'an Episode that follows slow native runs and learns, from their receipts, how long they take, '
             'where that knowledge is progress of its own but must not be counted as a finding',
 'files': ('credit.py',),
 'says': 'NativeTimingInformation(information_unit) is a credit projector for received timing: called with '
         'the store, the scope and what the Episode knows (known_execution_refs, the receipts it has '
         'received, and initial_execution_refs, those it inherited), it pays information_unit once for each '
         'physical attempt whose duration is complete and not already known: attempts are told apart by '
         "their attempt digest, so the same attempt read again, or inherited with the Episode's start, earns "
         'nothing. read_details returns the credit, the number of attempts paid (measured_attempt_count), '
         'the same number again as receipt_count (the rows there are to page through), and a page of the '
         'measurements (details_limit, details_offset, next_offset); calling the object gives the credit and '
         'counts with an empty page. report_sources states the two fields a report may draw from it: '
         'monitoring_information_credit and native_execution_measurements.\n'
         'Circumstance. Timing information earns monitoring credit, and it updates what later expectations '
         'know; it is not scientific progress, so its record says so (scientific_credit false, no write to '
         'the shared history, separate from scientific credit). A live status poll is not a completed '
         'duration and earns nothing, and a lower-bound or unmeasured outcome stays in its original receipt '
         'and earns no completed-duration credit. Execution outcomes and durations establish no biological '
         "finding. Use it where the Episode's work includes receiving measured durations. The job-following "
         'Episodes of the bvbrc tools pay a different credit: their information_unit is paid for an estimate '
         'held and for a status that shows a fact the earlier ones did not, not for a received measurement.\n'
         'Fixed numbers. information_unit must be given and be a finite number above 0; it is a setting that '
         'trades how much a newly learned duration is worth against the other credit the Episode earns, '
         'tuned per case. The result must be finite or it raises. A details_limit that is neither None '
         '(every row) nor a whole number of 0 or more, or a details_offset that is not a whole number of 0 '
         'or more, raises.',
 'seen_in': [('tools/sequence_homology_evidence_tools.py',
              "_record_native_execution keeps each measurement and puts its reference in the Episode's "
              'received set'),
             ('records/sequence_homology_evidence_execution_recording.py',
              'NativeMeasurement: the typed receipt whose attempt digest decides what is paid for once'),
             ('tools/bvbrc_job_child.py',
              'the credit of the job-following Episodes: an estimate held and a job known ended, a different '
              'credit'),
             ('findings/investigation_progress.py',
              'the same shape of projector (read_details, paging) for retained findings')],
 'leads_to': (('jobs/lessons/native_timing_information/record_native_measurement/a_received_run_time_is_kept_read_and_shown_as_a_typed_receipt_apart_from_the_science.py',
               'the path of the receipt this credit reads: kept apart from the science, read back through '
               'its type, and shown in closed fields that say what kind of duration it is'),
              ('records/lessons/sequence_homology_evidence_execution_recording/publish_native_statistics/a_finished_slow_run_is_written_once_into_the_shared_timings_by_one_export_that_the_exit_hook_and_recovery_share.py',
               'the other record of the same run, written once into the shared timings that later Episodes '
               'are shown, which is no credit'),
              ('episodes/lessons/gene_annotation/feature_calling/feature_calling_bvbrc_blast/credit_counts_four_milestones_each_once.py',
               "the other credit for learning about a job: a job's Episode paid once for an estimate held "
               'and once for the first status that shows the job ended'))}
