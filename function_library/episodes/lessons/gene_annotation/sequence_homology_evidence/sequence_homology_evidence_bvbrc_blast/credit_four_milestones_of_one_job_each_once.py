LESSON = {'topic': 'Credit as four milestones of one job, each worth its unit once and only when new in this '
          'commission: an estimate held, the job launched, the job known to have ended, the result graded',
 'use_when': "an Episode's work is a known short list of steps toward one finished job, and its credit "
             'should check them off toward a finite target rather than measure how good the result is',
 'files': ('credit.py', 'messages/read_from_parent.py'),
 'says': 'credit(summary, records) is the sum of four terms, each worth a unit the parent sets, each counted '
         'once: an estimate held (information_unit: any completed estimate unit), the job launched '
         '(handoff_unit: any completed launch, once however many launches a fix needed), the job known to '
         'have ended (information_unit: the first status row not passed back that shows it finished, failed '
         'or lost) and the graded result (graded_unit: a completed extract). It is a function of the '
         "Episode's own unit rows, its status rows and three facts of the commission (until, whether a "
         'handoff was passed back, whether a passed-back status already shows the end). Each term counts '
         'only where read_from_parent put its unit into the target: the estimate and the launch only when no '
         'handoff was passed back, the ended job and the graded result only for until extracted, the ended '
         'job only when not already known; so whatever the path (a failed launch, a fix and a second launch) '
         'the credit never exceeds the target, and the controller raises if it did. Each term only turns on, '
         'so the credit never falls. A repeat, a fix, a failed unit and a status that shows the job queued '
         'or running earn nothing. A status that shows the job failed or lost earns the ended unit: knowing '
         'the job is over is progress even when it came to nothing. The estimate and the status earn because '
         'a good prediction and monitoring loop lets the parent splice other work in while the job runs, so '
         'they mean progress is being made faster. The circumstance is a finite list of requirements to '
         'check off, so the credit follows a completion curve and the Episode stops the moment the list is '
         'done. It scales neither with the task score of a best answer (no answer is handed in and replaced '
         'here) nor with open, continual progress (the list has an end). It is progress credit and nothing '
         "here ranks answers: the graded sheet is scored by the parent's code, and the parent's credit "
         '(entries and differentials between its leading candidates, which can grow without bound) reads '
         'those graded records, never this credit, which it takes only as whether commissioning this child '
         "pays. So the child's credit says the job was done and the parent's credit says what it showed. "
         "Where an Episode's own work is to find, separate or improve answers, its credit measures what was "
         "found or separated, as the parent's does, and this milestone credit is the wrong one. "
         'max_potential gives, for each action, the terms still unearned that it can newly earn from the '
         'state now (estimate: the estimate term; launch: the launch term; monitor: the ended term; extract: '
         'the graded term, and the ended term too while it is unearned, since the unit also reads the job; '
         "fix: 0); with this Episode's completion controller it is journaled beside each unit and changes "
         'neither what the model is shown nor the stop.',
 'leads_to': (('episodes/lessons/gene_annotation/sequence_homology_evidence/its_credit_beside_its_children_and_parent.py',
               "how this bounded credit sits beside the parent's open credit and the root's product, each "
               'level with the credit its circumstance needs'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/credit_for_admitting_and_separating_the_leading_two.py',
               'the credit that is right where the work is to tell answers apart: the parent credit that '
               'reads the graded records this Episode keeps'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/sequence_homology_evidence_bvbrc_blast/stop_at_the_target_or_wind_down_and_return_the_job_running.py',
               'how the target these milestones add up to becomes the stop, and how goes that earn nothing '
               'end the Episode short of it'))}
