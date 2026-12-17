LESSON = {'topic': 'Nothing is graded here: the sheet comes back graded by code far below, is counted on the go it '
          'returns, and its scores and features steer the next query',
 'use_when': 'a planner must learn from graded results made by a chain of Episodes below it, without grading '
             'anything itself and without any model choice standing between a result arriving and its being '
             'counted',
 'files': ('messages/read_from_child.py', 'messages/internal_summary.py', 'task.py'),
 'says': 'The grading is done by code on the page Episode two levels down: when a reading leaf returns its '
         "records, the page's next go is the sheet update, run by code with no model asked, which groups the "
         'records into one grader per experiment, checks each for relevance to the claim and for who was '
         "measured, and updates the claim's subscoring row, its scores and the page's credit in that one "
         'step. The search child hands back the whole sheet as it stands after its pages, by the references '
         "of its persisted states, with its credit, the claim's per-annotation scores and the controlled "
         'features of the rows. This Episode grades and recomputes nothing. On the go a child returns, the '
         'states of that return become its current sheet: its credit reads them at once, and its next child '
         'is handed them, so every search continues one sheet. The scores and features it hands up are those '
         'of the latest return that carried features, since a child that changed nothing returns the sheet '
         "it was given and no finding; its own model is shown every child's return. What it does with the "
         "grading is plan: each child's objective, credit, scores and features sit in child_returns beside "
         'the queries already handed out, and the next query is written from them. What must be graded to '
         "earn credit and to track progress is graded automatically, so neither its credit nor its parent's "
         "view waits on a model's choice.",
 'leads_to': (('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/graded_by_code_on_the_go_after_records_return.py',
               "the grading itself: the page's go after a leaf returns is offered alone and run by code, and "
               'updates the sheets, the scores and the credit in one step'),
              ('episodes/lessons/gene_annotation/graded_or_handed_in_by_code_where_the_result_arrives.py',
               'the general rule of where grading goes, in the step that makes a result or in the parent on '
               "the next go, and why it is never a model's choice"),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/from_a_paper_to_a_score_one_sheet_filled_where_the_evidence_is_whole.py',
               "the whole chain from a paper to the claim's score, with why grading sits at the page and "
               'what each level hands up'),
              ('records/lessons/own_outcomes/outcome_page/what_a_deciding_episode_is_shown_of_its_own_record.py',
               'how child_returns and the page of its own outcomes, from which the next query is written, '
               'are built by code from the record each go'))}
