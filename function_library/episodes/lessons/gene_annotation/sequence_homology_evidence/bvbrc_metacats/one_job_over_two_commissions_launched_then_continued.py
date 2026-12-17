LESSON = {'topic': 'One job can span two commissions: one launches and hands the job back parked, a later one is '
          "passed the job's records and follows it to its graded result without submitting it again or "
          'paying twice',
 'use_when': 'a parent sends a long job to an outside service and should go on with other work while it '
             'runs, then come back for the result, with no second submission and no credit paid again for '
             'steps already taken',
 'files': ('messages/read_from_parent.py', 'messages/internal_summary.py', 'credit.py', 'task.py'),
 'says': "until is the parent's choice of where a commission ends: launched (estimate and launch, then end "
         'with the job running) or extracted (follow the job to its graded result). A commission that '
         "continues a job carries the job's handoff, status and closure records in custody and whether a "
         'status already showed it ended; such a commission must run until extracted, and one with until '
         'launched raises. The Episode reads its state from the records: the job passed back stands for a '
         'completed estimate and launch, and for its latest status when one is held, so the continuation '
         'starts at monitor, or at extract when the job is known finished, and nothing is submitted again. '
         'It earns only what is new: the job known ended (unless already known) and the graded result, never '
         'the estimate or the launch again. While the job is launched or finished and not extracted, the '
         'summary holds a wait notice (the seconds since the launch as of the latest status, the estimated '
         'seconds, and the expected remaining seconds: the estimate less the elapsed, not below zero, or the '
         "model's revised figure from its latest status check) and the return marks the job parked with it, "
         'so the parent can judge when to come back. The model is told these seconds as facts, never as a '
         'deadline, and there is no cancel. A job the service reports failed or lost is not parked: that '
         'status counts as the job known ended, and the state asks for a fix.',
 'leads_to': (('episodes/lessons/gene_annotation/sequence_homology_evidence/long_jobs_launched_parked_and_always_finished.py',
               "the parent's side: why it does not stop while the job is parked, and how the continuation is "
               'taken once the job is due'),
              ('jobs/lessons/job_records/outstanding_jobs/a_job_is_known_by_the_rows_held_and_handed_on_with_what_they_name.py',
               "how the job's handoff, status and closure rows are handed up and back closed under naming, "
               'so the continuation holds everything they name'),
              ('episodes/lessons/gene_annotation/feature_calling/running_slow_work_launched_held_and_learned.py',
               'the whole path of a slow job from estimate to learned duration, of which launching and '
               'continuing in two commissions is one part'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/bvbrc_metacats/stops_at_its_target_or_when_status_checks_stop_paying.py',
               'why a visit that should follow the job to its result can still end with the job parked: '
               'status checks that earn nothing bring the stop'))}
