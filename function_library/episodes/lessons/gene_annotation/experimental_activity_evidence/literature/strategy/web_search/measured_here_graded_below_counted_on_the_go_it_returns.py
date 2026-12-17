LESSON = {'topic': "Measured here for planning, graded below by the child's own code, and counted here on the very go "
          'the child returns, with no model step anywhere between',
 'use_when': 'deciding which level grades what a chain of Episodes brings back, and making sure that a '
             "result picked, fetched, graded and counted never waits on a model's choice",
 'files': ('task.py', 'credit.py', 'messages/internal_summary.py', 'messages/read_from_child.py'),
 'says': "Every step between a pick and its credit is done by code, on the go it falls due. The query's "
         'results come back on the search go, and Jev measures them on the next go, or after the listing '
         'when there is one. That is a measurement for planning: it is shown to the model that picks, and '
         "nothing the credit reads comes from it. A picked hit's paper is fetched on the go the model picks "
         'it, and on the very next go code commissions the page on it, so a picked paper never waits on a '
         "second choice. Grading happens in the page, not here. Each time one of the page's leaves returns "
         "records, the page's next go is its sheet update, run by code. The update groups the records into "
         'one grader per experiment, converts each, checks it for relevance to the claim and for who was '
         'measured, and updates the subscoring rows (one sheet for each class of what experiments show) and '
         "the claim's scoring sheet. The claim's scores and the page's credit come out of that same step. "
         "This Episode computes none of that. On the go the page returns, its summary takes the page's sheet "
         'states as the current sheet and its credit reads them at once. The scores and sheet-row features '
         "it shows its model and passes up are the page's, unchanged. The reason is that in this chain "
         'credit is earned by filling out the grading sheet and nothing else. Whatever must be graded or '
         'handed in for credit to count, and for progress to be tracked, is done by code and never left to a '
         "model's choice. The split is fixed: the page updates the sheet, and the levels above it only "
         'receive the controlled results and pass them up.',
 'leads_to': (('episodes/lessons/gene_annotation/graded_or_handed_in_by_code_where_the_result_arrives.py',
               'The general rule this split is one case of: where the grading goes follows from where the '
               'result arrives, and how a stop rule is kept out of the gap between a result and its '
               'grading.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/graded_by_code_on_the_go_after_records_return.py',
               "The grading step itself, one level down: the sheet update the page's code takes while any "
               'returned record is ungrouped, before its model is asked.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/from_a_raw_result_to_a_score_grader_subscoring_sheet_scoring_sheet.py',
               'What that one update does inside: a grader that states facts, a subscoring sheet that judges '
               'them on one scale, and a scoring sheet that adds the kinds.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/graded_below_by_code_and_read_here_to_plan_the_next_query.py',
               'How the level above reads the same returned sheet: counted on the go it returns, and its '
               'scores and features used to write the next query.'))}
