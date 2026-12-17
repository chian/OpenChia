LESSON = {'topic': "The alignment's scores are task scores the parent ranks candidates by; this Episode's credit is "
          'progress of the job alone and does not scale with them',
 'use_when': 'deciding whether a child that runs one job should earn by how good its result is or by the '
             'steps of the job it completes, when the result is scored against other evidence its parent '
             'holds',
 'files': ('credit.py', 'messages/final_to_parent.py'),
 'says': 'Credit is for progress and task score is for the final answer, and here they sit in different '
         "Episodes. The alignment's grading gives, per candidate group, the target's score against the "
         "group: that is task score, read by the parent's code into its candidates' scores, which rank the "
         "possible annotations and can rise or fall as evidence comes in. This Episode's credit is progress "
         'of the job: an estimate, a launch, the known end, the graded result. It does not scale with the '
         "scores: the graded records go up, and the parent's own credit measures what they show, against "
         'every other test it holds. There an alignment earns one differential between the two leading '
         'candidates it measures, and the alignments of one search earn together only their best (a later '
         'one earns what it adds above the best, the same set of candidates again nothing). So what the '
         "alignment shows is progress in the parent's credit, and progress of the job is this Episode's. The "
         "parent keeps this Episode's returned credit as its productivity, whether to commission it again, "
         'and never adds it into its own. This Episode ranks no answers of its own: it hands up a job done '
         'and the records of what it found.',
 'leads_to': (('episodes/lessons/gene_annotation/sequence_homology_evidence/its_credit_beside_its_children_and_parent.py',
               'the credit of every level of the tree side by side, and which circumstance calls for each'),
              ('grading/lessons/differential_credit/differential_credit/credit_for_new_candidates_and_the_separation_of_the_two_leaders.py',
               "the parent's credit, in which what the alignment shows earns: each new candidate's entry and "
               'one differential of the two leaders'),
              ('grading/lessons/differential_credit/differential_credit/re_analyses_of_held_data_earn_only_what_they_add.py',
               'why the alignments of one search earn together only their best, so a later one earns only '
               'what it adds'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/bvbrc_msa/credit_one_unit_per_step_reached_new_in_this_commission.py',
               "this Episode's four terms in full, and how each counts only where the commission's target "
               'puts it'))}
