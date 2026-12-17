LESSON = {'topic': 'Launching a child on one item and going on: several items at work at once, returns collected by '
          'the runner, started work finished before the stop',
 'use_when': 'a parent commissions a slow child on each item of a long list and should not wait for one '
             'before starting the next, while every started item is still collected before the parent stops',
 'files': ('task.py', 'credit.py'),
 'says': 'A child named in `IN_FLIGHT_SLOTS` is launched, not waited on: it works on its one item while the '
         'parent decides again at once, so many items are at work together and each child still reasons '
         'about one item. The runner, not the model, collects returns: a child that has ended at once, '
         'earliest launched first, so the forecast learns what such a commission earns; otherwise the '
         'earliest launched when no step is worth its cost. The parent cannot stop while a child is in '
         'flight, because work it started must be finished. A child that left a job running is owed a return '
         '(`resume_action`, not due: other steps worth their cost come first), and `outcome_pending` keeps '
         'that commission out of the forecast. Feature calling and organism identification, which leave no '
         'job running, are commissioned and waited on.',
 'leads_to': (('yield_estimators/lessons/yield_control/ForecastYieldController/started_work_pending_units_refusals_and_outages.py',
               "the stop rule's side: how owed work and children in flight hold the stop, when the runner "
               'takes the return itself, and why a pending unit teaches the forecast nothing'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/long_jobs_launched_parked_and_always_finished.py',
               "the child's side: a job launched and left parked with a wait notice, and finished by a later "
               'commission'),
              ('jobs/lessons/job_records/outstanding_jobs/a_job_is_known_by_the_rows_held_and_handed_on_with_what_they_name.py',
               'how the jobs still out and owed a return are told from the rows held (a job the service '
               'ended as failed or lost owes none), and how their rows are passed back with what they name '
               'so a later commission continues the job'),
              ('episodes/lessons/gene_annotation/feature_calling/running_slow_work_launched_held_and_learned.py',
               'the whole path of slow work this hold is the upper level of: a job carried by a child from '
               'its estimate to its graded result, launched and left while the parent works on, held against '
               'the stop until collected, and its measured duration teaching the next estimate'))}
