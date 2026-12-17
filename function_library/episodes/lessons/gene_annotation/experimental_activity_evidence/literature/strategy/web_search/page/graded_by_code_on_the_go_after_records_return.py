LESSON = {'topic': 'When a child returns records, the next go is the grading itself, run by code with no model asked, '
          'and it updates sheets, scores and credit in one step',
 'use_when': 'what children bring back must be graded before it counts, and no model choice should stand '
             'between a result arriving and its being graded, scored and credited',
 'files': ('task.py', 'yield_estimator.py', 'messages/internal_summary.py'),
 'says': "While any record a child returned is not in the latest update's grouping, the only action offered "
         'is update_sheet, and decide returns that tool call itself: no model is asked. The same holds for '
         "the measuring of the paper before the first choice. The update reads the children's records and "
         'the sheet states the page was given, groups the records into graders, grades and converts each, '
         'checks it for relevance to the claim and for who was measured, and in the same step updates the '
         "subscoring rows, the claim's scoring sheet, its scores and the credit. The library functions it "
         'calls are pure; this one step writes, keeping each row state as a record addressed by its content, '
         'and its outcome holds only references, scores, the credit channel and the features. The stop rule '
         'is told no count of unread parts while records wait, so the count of the list cannot end the page '
         'while something returned waits to be graded; the flat-streak stop is not held back by this. The '
         'reason: what must be graded to earn credit and to track progress is graded automatically.All of it '
         'runs at the page because a page is one document and one experiment never spans documents, so the '
         'grader is finished where its document is held, and updating the subscoring sheet updates the '
         'scoring sheet, the scores and the credit at once; the levels above only receive the results.',
 'leads_to': (('episodes/lessons/gene_annotation/graded_or_handed_in_by_code_where_the_result_arrives.py',
               'the rule this go is one case of, and where grading goes instead when one step holds '
               'everything its grader reads'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/records_kept_unchanged_and_regrouped_into_one_grader_per_experiment.py',
               "the first part of the update: how the children's records are regrouped into one grader per "
               'experiment every time, merging by default and splitting only on a stated conflict'),
              ('literature/lessons/literature_page_update/page_update/from_finalized_graders_to_scores_in_one_awaited_call.py',
               'the one library call the update makes, from finalized graders to rows, main sheet, scores '
               'and credit, and why each update hands it the states the page was given rather than those its '
               'last update returned'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/stop_after_a_flat_streak_or_when_no_part_is_left.py',
               'the stop rule as a whole, and how being told no count while records wait keeps it from '
               'ending the page before what came back is graded'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/from_a_paper_to_a_score_one_sheet_filled_where_the_evidence_is_whole.py',
               "the whole path from a paper to a claim's score that this grading is one step of: why grading "
               'sits at the page, what each level hands down and up, and how each level reads its own credit '
               'from the sheet'))}
