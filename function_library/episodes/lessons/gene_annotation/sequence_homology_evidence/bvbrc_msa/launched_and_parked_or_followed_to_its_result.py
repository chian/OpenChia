LESSON = {'topic': 'The commission says where it ends: launched (estimate, launch, hand the running job back parked '
          'with a wait notice) or extracted (follow it to its graded result, also how a parked job is '
          'continued)',
 'use_when': 'a parent should be free to launch a long job, go on with other work while it runs, and send a '
             'later commission to collect it, without the job being submitted twice',
 'files': ('messages/read_from_parent.py',
           'messages/final_to_parent.py',
           'messages/internal_summary.py',
           'credit.py'),
 'says': 'A job that is launched and checked on later is not waited for in full: the child hands back a '
         'waiting notice with about how long to expect, and the parent chooses what to do next, wait, do '
         "other work, or pass the notice further up. until is the parent's choice of where this commission "
         "ends. With launched the commission's target is the estimate and the launch, so the stop rule ends "
         'the Episode the moment the launch completes; the job keeps running at the service. With extracted '
         'the target adds the known end and the graded result. A commission that continues a job carries the '
         "job's handoff, status and closure records back in custody, with whether a status already showed it "
         'ended: the Episode then reads its state from them (their estimate, launch and latest status stand '
         'as unit rows), its target is only what is still to earn, and it monitors and extracts and submits '
         'nothing. A continuation with until launched is refused at read. A status that shows the job still '
         'running earns nothing, so when the job outlasts the commission the forecast falls, the stop rule '
         'ends it, and the job goes back parked. Either way the return says parked with the seconds since '
         'the launch and the seconds still expected (the estimate less the elapsed, not below 0, or the '
         "model's revised figure from its latest status request), and the parent selects every kind of "
         'record of the job in return, so it holds them and can pass them back. Use this where a service has '
         'a wait; a service that answers at once runs and blocks inside one step.',
 'leads_to': (('episodes/lessons/gene_annotation/feature_calling/running_slow_work_launched_held_and_learned.py',
               "the whole path a job with a wait takes, in order: the parent's decision, the child's "
               "estimate and launch, the parent's hold, the continuation and the measured duration that "
               'teaches the next estimate'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/long_jobs_launched_parked_and_always_finished.py',
               "the parent's side of a parked job: what it may do meanwhile, when the job is due, and why it "
               'never stops before collecting it'),
              ('jobs/lessons/job_records/outstanding_jobs/a_job_is_known_by_the_rows_held_and_handed_on_with_what_they_name.py',
               'how a parked job exists only as the rows the Episode holds, and how those rows are handed on '
               'with everything they name so the continuing commission finds the job'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/bvbrc_msa/stopped_by_a_completion_controller_at_the_commissions_target.py',
               'how the stop ends the commission at its target, or winds it down when status requests stop '
               'earning and the job goes back parked'))}
