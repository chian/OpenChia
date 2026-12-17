LESSON = {'topic': 'Credit is four fixed units, each earned once for a step of the job reached anew in this '
          'commission: an estimate held, the job launched, the job known ended, the graded result from its '
          'own extract',
 'use_when': "a child's work is a known sequence of steps toward one result, and its credit should count "
             'each step reached once, never fall, never pass a finite target, and not count what its parent '
             'handed it',
 'files': ('credit.py', 'messages/read_from_parent.py'),
 'says': 'The credit is a sum of four terms, each worth a unit the parent sets, each counted once: an '
         'estimate held (information_unit), the job launched (handoff_unit: once, however many launches a '
         'fix needed), the job known ended (information_unit: the first status record not passed in by the '
         'parent that shows the job finished, failed or lost) and the graded alignment (graded_unit). A go '
         'earns a unit only when it completes the first such step; a status that shows the job still '
         'running, a fix, a repeat estimate, a failed unit and a rejected answer earn nothing. Each term is '
         "an 'any' over the units and job records held, which only grow, so the credit never falls. It is a "
         'function of which steps were reached, never of what the alignment shows. Each term counts only '
         "where read_from_parent put its unit into the commission's target: a commission that continues a "
         'job launched earlier earns no estimate and no launch; one with until launched earns only those '
         'two; the ended term is not counted when the passed-in records already show the end. So the credit '
         "never passes the target whatever path the job takes. The graded term is read from this Episode's "
         "own completed extract unit, not from any held source of the alignment's provider as the shared "
         'bounded credit reads it, because the parent passes its held graded records down for the '
         "annotations to be settled from, and a graded alignment the parent passed is not this Episode's "
         'result. The circumstance: finishing the job and estimating how long it will take are progress, the '
         'end of the work is known before it starts, and the worth of what the job found is measured '
         "elsewhere (see the lesson on the credit beside the parent's). max_potential gives, for each "
         "action, the most it can still add: its term's unit when it can newly earn it in the present state, "
         'and 0 for fix and for every action outside that state.',
 'leads_to': (('tools/lessons/bvbrc_job_child/bounded_credit/bounded_credit.py',
               'the shared job credit this one is adjusted from: it counts any held graded source of the '
               'provider, where this Episode counts only its own extract unit'),
              ('tools/lessons/bvbrc_job_child/read_common/read_common.py',
               'how the target is summed from the units, until and the records passed back, so that this '
               'credit can reach exactly the target and no more'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/bvbrc_msa/its_credit_counts_the_job_the_parent_scores_the_alignment.py',
               'why the credit counts the steps of the job and not what the alignment shows, and where the '
               'alignment is scored instead'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/bvbrc_msa/stopped_by_a_completion_controller_at_the_commissions_target.py',
               'the stop rule that reads this credit against the target and ends the Episode the moment the '
               'target is reached'),
              ('jobs/lessons/job_records/outstanding_jobs/a_job_is_known_by_the_rows_held_and_handed_on_with_what_they_name.py',
               "how the job's rows are read, and why a status the parent passed back earns nothing again: "
               'the known-ended term counts only a check row not among the passed-back references'))}
