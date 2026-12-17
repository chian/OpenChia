LESSON = {'topic': 'Credit is fixed units for the steps of the job reached anew in this commission; it says the job '
          'was done, never what the result showed',
 'use_when': "an Episode's work is a known, finite sequence of steps toward one result that its parent "
             'judges, so its progress is which steps are reached and not how good the result is; deciding '
             "whether a step Episode's credit should measure its result or only the reaching of it",
 'files': ('credit.py', 'messages/read_from_parent.py', 'yield_estimator.py'),
 'says': 'The credit is four terms, each worth a unit the parent sets and each earned once: an estimate held '
         '(the information unit: a completed estimate unit), the job launched (the handoff unit: a completed '
         'launch, once however many launches a fix needed), the job known ended (the information unit: the '
         'first status record not passed in by the parent that shows the job finished, failed or lost) and '
         "the graded result (the graded unit: this Episode's own completed extract unit). The first two "
         'count only when the commission does not continue a job launched earlier; the last two only when '
         'the commission runs until extracted, and the ended term not when the parent already knew the job '
         'ended. A status that shows the job still running, a fix, a failed unit and a repeat earn nothing. '
         'An estimate earns for being held; how close it came to the measured duration earns nothing here: '
         'the measured duration goes to the ledger the next estimate is taken from. The credit is a function '
         'of the unit rows and the held status rows only; every term reads something that stays held, so it '
         "never falls, and each term is counted exactly where the commission's target counts its unit, so it "
         "reaches the target and no more. The graded term counts the Episode's own extract unit, not any "
         'held graded report: the parent passes its held graded sources in custody so that annotations can '
         'be settled over them, earlier reports among them, and a graded analysis the parent passed is not '
         "this Episode's result. The shared form of this credit (bounded_credit) counts any held source of "
         'the provider, which fits only where the parent passes none. Its circumstance: credit is progress '
         'on the work, and here the work is getting one job from estimate to graded result, a finite list of '
         'steps, so progress is which steps are newly reached, and a credit with a known target stops by a '
         "completion rule. What the report shows is not in it: the parent's code reads the graded sheet into "
         "its candidates' scores (the task score, which ranks the possible answers), and the parent's own "
         'credit pays the report by the target positions its confirmed stretches newly cover. So the credits '
         "around it differ by circumstance: the parent's is open progress in telling candidates apart, "
         "stopped by a forecast; this one is bounded and stops at its target; and this child's credit is not "
         "added into its parent's, which reads it only as whether commissioning the child again pays. The "
         "units are 1 each, as the tree's root sets them for these job steps; they set only the scale of the "
         "target and of the stop rule's cost.",
 'leads_to': (('episodes/lessons/gene_annotation/sequence_homology_evidence/bvbrc_metacats/stops_at_its_target_or_when_status_checks_stop_paying.py',
               'the stop rule whose target is read unit by unit where this credit counts each term, and how '
               'goes that earn nothing end a visit before the target is reached'),
              ('tools/lessons/bvbrc_job_child/bounded_credit/bounded_credit.py',
               'the shared form of this credit, which counts any held graded source of the provider as the '
               'result and so fits a job Episode whose parent passes it none'),
              ('jobs/lessons/job_records/outstanding_jobs/a_job_is_known_by_the_rows_held_and_handed_on_with_what_they_name.py',
               'how a status the parent passed back is told from a new one, so that the job known ended is '
               'paid once across commissions'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/its_credit_beside_its_children_and_parent.py',
               'the credits above this one, open progress in the parent and a product at the root, and how '
               'this bounded credit is read there without being added'))}
