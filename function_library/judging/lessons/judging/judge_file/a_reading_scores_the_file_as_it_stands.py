LESSON = {'topic': "A stand-in judge's reading scores the file as it stands: a task score that may fall, or credit "
          'kept at the best handed in',
 'use_when': "deciding how a stand-in judge's score of a handed-in file is used: as a task score of the "
             'answer as it now stands, which can fall when the file gets worse, or as part of a credit that '
             'counts only the best version handed in and never falls',
 'files': ('credit.py', 'task.py'),
 'says': 'Each call of judge_file scores the content it is given and nothing earlier: the sheet is of the '
         'file as it stands. What a design does with it depends on what the score is for. Credit is related '
         'to progress, and a task score to the final answer. As a task score of the final answer: an Episode '
         'whose measure is held by the hidden judge makes one row from each reading, on that measure, and '
         'only the rows of the latest reading made stand, so the measure is of the file as it is now and '
         'falls when the file gets worse; what the file holds when the run ends is the answer the hidden '
         'judge scores. As part of credit that never falls: the answer_question example counts only the best '
         "report handed in (half its credit is the stand-in judge's value, 0.5 by its own JUDGE_HALF), "
         'judges a report that earns less, and then writes the best back into the answer file; its own '
         'comment says why: "Progress is the best handed in: a report that earns less leaves the best as the '
         'answer, written back." There the file and the credit both stay at the best. Either way, judge only '
         'content not judged yet (by its hash, or by its text) and keep the versions for the whole run, so '
         'every reading is made by the same questions and two readings can be compared.',
 'leads_to': (('episodes/lessons/answer_question/credit_for_the_best_handed_in.py',
               "the credit kept at the best in full, with lines that run it: the report's score with the "
               "judge's half, the best kept, and a worse report that changes nothing"),
              ('episodes/lessons/answer_question/progress_is_the_best_where_answers_replace_the_sum_where_work_adds.py',
               'why credit stays at the best where whole versions of an answer replace each other while the '
               'task score may fall, and when a sum of what was added is right instead'),
              ('judging/lessons/judging/certainty_of_judging/one_certainty_read_as_every_test_reads_it.py',
               'how the row a reading makes is given its certainty, and how far the measure counts as '
               'established from that certainty times its progress'))}
