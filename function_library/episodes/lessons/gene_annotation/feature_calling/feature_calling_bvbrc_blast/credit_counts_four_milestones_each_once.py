LESSON = {'topic': 'Credit as four milestones of one job, each worth a unit the parent sets, counted once and only '
          'when new in this commission: it never falls and says the job was done, not what it found',
 'use_when': 'the work of an Episode is a known short sequence of steps toward one result, so its progress '
             'is which steps are done, and the value of what the result shows is measured by someone else',
 'files': ('credit.py', 'messages/read_from_parent.py'),
 'says': 'The credit is the sum of four terms, each its unit once: an estimate held (information_unit); the '
         'search launched (handoff_unit, once however many launches a failure needed); the search first '
         'known to have ended (information_unit: the first status record, not among those passed back, that '
         'shows it finished, failed or lost); and the graded result (graded_unit). It is read from the '
         "Episode's completed units and the status records it holds, so it never falls, and a repeat, a fix, "
         'a failed unit and a status that shows the search queued or running earn nothing. Learning that the '
         'search failed earns as learning that it finished does: credit is for progress, and knowing a job '
         'ended is progress whatever its end. Nothing of the result enters it: not the hits, their scores or '
         "the claims. Those are what the parent's sheet scores, and the parent's own credit counts them from "
         'the graded records this Episode returns; it reads this credit only as information, never into its '
         'own. This is the circumstance of a completion credit: what is to be done is known before the work '
         'starts, so the credit is a finite list toward a target and the stop is a completion controller. '
         'Where what will be found is not known beforehand (what a text holds), credit accumulates and an '
         'accumulation controller stops it; where many candidates are told apart, as in the parent, credit '
         'counts open progress over the sheet; none of these is the rise of the best task score so far, '
         'which is the credit only where the work improves one answer. Each term is counted only where the '
         "commission's target put its unit (the estimate and the launch only when no handoff was passed "
         'back; the end and the graded result only when the commission runs to extracted, the end only when '
         'not already known), so the credit can never exceed the target. max_potential gives, for each '
         'action, the sum of the terms it can still newly earn, and 0 in a state where the action cannot '
         'run: estimate its term, launch the handoff, monitor the end, extract the graded result and the end '
         'if still unearned, fix nothing.',
 'leads_to': (('episodes/lessons/gene_annotation/feature_calling/feature_calling_bvbrc_blast/the_commission_sets_the_target_and_where_it_ends.py',
               'how the target that decides which terms can be counted is computed from until and from the '
               'records passed back'),
              ('episodes/lessons/gene_annotation/feature_calling/feature_calling_bvbrc_blast/stop_at_the_target_or_when_goes_stop_paying.py',
               'how the completion controller reads this credit: it stops at once at the target and winds '
               'the Episode down when goes earn nothing'),
              ('jobs/lessons/job_records/outstanding_jobs/a_job_is_known_by_the_rows_held_and_handed_on_with_what_they_name.py',
               'how the end of the search is counted only once: from a held status row that is not among '
               'those the parent passed back'),
              ('episodes/lessons/gene_annotation/feature_calling/credit_is_what_the_sheet_gained.py',
               "what the parent's credit counts of the graded result this credit leaves out: what each "
               'graded test added to its sheet of candidate feature calls'))}
