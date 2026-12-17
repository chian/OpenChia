LESSON = {'topic': "One quote-checked record per method per window, each window's records its own; the parent's code "
          'joins them into graders and scores them on its next go, with no model asked',
 'use_when': 'an experiment or fact may be reported in pieces across a long text, read piece by piece by a '
             'reader that judges nothing; deciding how records from many pieces are kept apart and later '
             "joined, and who grades them and when, so that nothing waits on a model's choice to be graded",
 'files': ('credit.py', 'task.py', 'messages/final_to_parent.py'),
 'says': "Each method a window names gives one record: that method's grader input form with an identity "
         'block, filled from the window, every stated value with a quote that code checks occurs exactly '
         'once in the window before the record is held. The call that fills the form sits in credit.py, '
         "since filling the scoring form is the start of credit assignment. A record's reference is the "
         "method, the source and the window's byte range, so the records of two windows never replace each "
         'other, and a window that reports two or three methods gives two or three records, with no cap on '
         'how many.\n'
         'The reader grades and judges nothing. What one experiment reports may be spread over several '
         'windows, chunks and tables, and several readers may each fill part of one grading sheet: the '
         'grader is filled continuously as information comes in, and the joining is done above, by code. '
         "When this Episode ends, its parent's next go is not a choice: while it holds records not yet "
         'grouped, the only action its code offers is its sheet update. That update takes every record of '
         'every reader of the paper, merges records of one paper and one method into one grader by default '
         'and splits them only where a stated identity conflicts, then grades, converts, checks relevance '
         "and who was measured, and updates the subscoring rows, the main sheet, the claim's scores and the "
         "parent's credit in that one step. The grader holds what the paper reports; the subscoring sheet "
         'judges how good it is. So in this circumstance the one reader of the running text can hand up an '
         'experiment in pieces, one record per window, and nothing it reported is lost for want of a judge.\n'
         'What the parent counts as read follows the records: the prose chunks lying inside a window that '
         "gave a record are taken off the parent's list of unread pieces. A refused quote fails the go: that "
         'window gives no record.',
 'leads_to': (('literature/lessons/literature_leaf_extraction/keep_leaf_record/every_stated_value_is_quoted_and_the_quote_is_found_once_by_code.py',
               'What the quote check refuses, what it keeps with a weaker support word instead, and that a '
               'refused form ends the go with no record for the window, not even for another method named in '
               'it.'),
              ('literature/lessons/literature_identity/group_leaf_records/records_of_one_experiment_are_grouped_by_what_both_state_and_merged_without_picking.py',
               'The code that joins the records of many windows: which stated identity features split a '
               'group, how a value two windows state differently is held as conflicting, and how one merged '
               'record is made for the grader.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/graded_by_code_on_the_go_after_records_return.py',
               "The parent's side: why its next go is the sheet update with no model asked, and how its stop "
               'rule is kept from ending it while returned records wait.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/from_a_raw_result_to_a_score_grader_subscoring_sheet_scoring_sheet.py',
               'The path the records take once grouped: a grader that states facts, a subscoring sheet that '
               'judges them on one scale, and a scoring sheet in which a kind not measured erases nothing.'))}
