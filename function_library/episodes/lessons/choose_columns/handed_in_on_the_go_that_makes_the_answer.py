LESSON = {'topic': 'Handing in by code on the same go or on the next: the same go when this Episode puts the answer '
          'together itself, the next when a child writes it',
 'use_when': 'deciding when the answer is handed in, submitted or written to its file: an answer must be '
             'handed in for credit to count it, and it has to be settled on which go the code does so',
 'files': ('task.py', 'yield_estimator.py'),
 'says': 'Hand in by code on the first go that holds the new answer. Which go that is depends on who makes '
         "the answer. Here the Episode's own go puts the table together and scores it, so the same go hands "
         'it in when it beats every one handed in before. Credit holds the gain at once, no better answer '
         'waits outside it while the writing works, and the stop rule needs nothing added. Where a child '
         "writes the answer, the child runs after the parent's go has returned, so the next go is the first "
         'that holds it: the answer is handed in there before anything else is chosen, and the stop rule '
         'must count what waits, or the run could end between the two. In both, handing in is never a choice '
         'of the model. A write that failed is kept with what it said and shown to the model, and credit '
         'counts only a table whose write did not fail. The goes after it do not write again by themselves: '
         'the best is handed in again on the next go that puts a table together, the same table or another.',
 'seen_in': (('episodes/choose_columns/task.py', '_handed_in, called by go right after _assembled'),
             ('episodes/choose_columns/credit.py',
              'handed counts only tables whose write gave no error; best_worth is what the best would count'),
             ('episodes/choose_columns/yield_estimator.py',
              'the ready rule bound as it is, with nothing added for an answer that waits'),
             ('episodes/answer_question/task.py',
              'the other case: a go first hands in a report its child wrote on the go before'),
             ('episodes/answer_question/yield_estimator.py',
              'the amount added for a report that waits one go')),
 'leads_to': (('episodes/lessons/answer_question/grading_and_handing_in_done_by_code.py',
               'Why code hands in at all, and the case where a child writes the answer.'),
              ('episodes/lessons/answer_question/the_cost_of_one_more_go_and_the_go_a_written_report_waits.py',
               'What the stop rule adds when an answer waits a go.'))}
