LESSON = {'topic': 'A slow remote search given to a child that may return as soon as it launches, and a parent that '
          'must finish what it started',
 'use_when': 'some steps are remote jobs taking minutes and others are quick local runs; the parent should '
             'be able to launch a job, take other steps and come back, without a launch being counted as '
             'what the job earned',
 'files': ('task.py', 'credit.py', 'messages/msg_to_child.py'),
 'says': 'A remote search that takes minutes is a child Episode so that its time is managed apart: following '
         'it takes goes chosen in the light of the earlier ones (estimate, launch, monitor after a wait the '
         'model chooses, fix after a failure, extract), and the parent can leave it running. Quick local '
         'runs are tools of the parent, run, graded and kept inside one go. The model chooses until: '
         'extracted follows the search to its graded result; launched returns as soon as it is launched, so '
         'the parent can take other steps. A parent must finish what it started: while a search runs the '
         'Episode does not stop, and once the seconds estimated at launch have passed its continuation '
         '(resume_action: the same commission, until extracted) is taken without asking the model, the '
         'earliest launched first, which only orders what is already started. outcome_pending keeps the '
         'forecast from learning from a commission that came back launched only: its rise measures nothing '
         'and its seconds cover only the launch; the continuation is the observation. The model is shown '
         "each running search's seconds since launch and still expected, as facts, never as a deadline.",
 'leads_to': (('episodes/lessons/gene_annotation/feature_calling/running_slow_work_launched_held_and_learned.py',
               'The whole path this point is one step of, from the estimate made before the launch, through '
               'the hold on the stop, to the measured duration that teaches the next estimate.'),
              ('episodes/lessons/gene_annotation/feature_calling/feature_calling_bvbrc_blast/the_commission_sets_the_target_and_where_it_ends.py',
               'How the child turns until launched or extracted, and the records passed back, into the '
               'finite target it stops at, so one Episode both parks a search and resumes it.'),
              ('yield_estimators/lessons/yield_control/ForecastYieldController/started_work_pending_units_refusals_and_outages.py',
               'How the forecast controller holds the stop while a return is owed, takes the continuation '
               'itself when it is due, and learns nothing from a pending unit.'))}
