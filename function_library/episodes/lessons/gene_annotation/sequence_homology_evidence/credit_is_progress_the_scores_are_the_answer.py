LESSON = {'topic': 'Credit counts progress in telling candidates apart; the score of each candidate is the answer '
          'handed up, and the two are kept apart',
 'use_when': 'deciding whether credit should follow the best answer so far or every piece of continual '
             'progress, and keeping the score of the final answer apart from the credit that steers and '
             'stops the work',
 'files': ('credit.py', 'messages/final_to_parent.py'),
 'says': 'The annotation scores and the credit come from the same sheets and are never mixed. The scores, '
         'one per possible annotation, are the answer handed up: the ranked candidates with their scores. '
         'The credit is progress in lessening uncertainty, telling the candidates apart; it steers the next '
         'go and stops the run. Here the credit is a sum of continual progress, so it does NOT follow the '
         "leader's score: a candidate that falls back, or a leader that rises alone, can leave it unchanged. "
         'Best-of sits inside the sum only where the same evidence could be paid twice (the tests of one '
         'dataset; the readings under joinings). Where an Episode hands in one answer that later versions '
         'may replace, credit that follows the best answer handed in is the other circumstance (the '
         'answer_question example).',
 'leads_to': (('episodes/lessons/answer_question/progress_is_the_best_where_answers_replace_the_sum_where_work_adds.py',
               'The whole choice this Episode takes one side of: when progress is the rise of the best and '
               'when the sum of what was added, with the replacing case worked through.'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/graders_add_into_subscoring_sheets_that_add_into_the_score.py',
               'How the scores handed up are built: a graded sheet per run, a subscoring sheet per kind of '
               'test, and a weighted scoring sheet.'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/credit_for_admitting_and_separating_the_leading_two.py',
               'How the credit is built from the same sheets: an entry for each candidate admitted on '
               'positive evidence and one differential per test.'))}
