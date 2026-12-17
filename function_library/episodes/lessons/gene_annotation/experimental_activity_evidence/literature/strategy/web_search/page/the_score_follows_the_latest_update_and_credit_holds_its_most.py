LESSON = {'topic': "The claim's score follows the latest sheet update and may fall; credit, a measure of progress, is "
          'held at the most it has reached',
 'use_when': "deciding what an Episode's credit follows when one recomputed sheet gives both a task score "
             'that may move down and a measure of what has been learned',
 'files': ('credit.py', 'messages/final_to_parent.py', 'messages/internal_summary.py'),
 'says': "One sheet update gives two things that never mix. The claim's score is the task's answer: support, "
         'opposition, net and tanh(net / 2), from the weights of the results on its rows. It follows the '
         'latest update, so the finding and the sheet states the page hands up are always the latest, and '
         'the score may go down when a later passage brings contrary evidence or regroups what was held. '
         "Credit is progress: how much more resolved the claim's open questions are, which counts a definite "
         'negative as resolved, and it is held at the most any update has reached. So the most taken is '
         'taken over a measure of progress, never over the score, and the page never keeps an older, higher '
         'score as its answer. This fits a sheet that is recomputed whole from everything held, where a '
         'later passage can change how earlier results group or pool and so lower a row: the row and the '
         'score follow that change, the credit does not fall with it. Where whole answers replace one '
         'another and each is handed in and judged (the answer_question example), credit moves only when an '
         'answer beats the best handed in, and a worse one takes nothing away; where each piece only adds, '
         'credit counts what was added.',
 'leads_to': (('episodes/lessons/answer_question/progress_is_the_best_where_answers_replace_the_sum_where_work_adds.py',
               'the general rule with both cases worked through: where results replace what is held, credit '
               'is the best score; where they add, credit is their sum'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/credit_the_most_resolution_any_sheet_update_reached.py',
               "the credit's arithmetic in full: resolution averaged over the classes the claim needs, times "
               'the credit unit, held at the most any update reached'),
              ('literature/lessons/literature_axis_output/axis_output/one_bounded_signed_score_for_a_candidate_with_unknown_kept_apart_from_zero_and_its_credit_read_apart.py',
               "how the claim's score is made from the main sheet's rows, a class not yet measured left out "
               'of the score while it counts as unresolved in the credit'),
              ('literature/lessons/literature_resolution/criterion_resolution/one_verdict_read_as_weight_for_the_score_and_as_resolution_for_credit.py',
               'how one set of verdicts gives both the weight in the score and the resolution in the credit, '
               'and why a failing check lowers the one and counts toward the other'))}
