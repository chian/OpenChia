LESSON = {'topic': 'Judging a handed-in file with a stand-in judge when the real judge is hidden',
 'use_when': 'a task scores a file by a judge the run never meets, and the Episode needs a score and what is '
             'missing, each time the file changes',
 'files': ('task.py', 'episode.py'),
 'with': ('typed_in', 'read_whole'),
 'says': 'judge_file(statement, judge, content, versions, read, ask) is the one call for judging. judge '
         'names who judges, the file, and how it is known (who, file, said, quoted_from_task); content is '
         'the file as read_whole gave it. Pass versions=None the first time: it returns {"versions", '
         '"sheet"}, and you keep versions for the whole run and pass them back later, so readings of '
         'different contents of the file use the same questions. A later call returns {"sheet"} alone. When '
         'an ask fails or answers what cannot be used it raises nothing; it returns {"failed": why} (with '
         'versions when they were made), and the content is judged again when the file next changes. Judge '
         "only content not judged yet. The sheet's value is the mean share of yes with its range; the "
         "sheet's answered_no says what to add to the file.",
 'leads_to': (('judging/lessons/judging/judge_file/when_a_stand_in_judge_is_the_right_measure.py',
               'whether a stand-in judge is the right measure at all, what each part of the judge argument '
               "says, and why the call is made by code and never by a model's choice"),
              ('judging/lessons/judging/versions_of/what_the_judge_would_check.py',
               'the first step inside the call: what the ask that writes the questions is shown, and why its '
               'versions are made once for the run'),
              ('judging/lessons/judging/answers_to/answering_the_questions_of_the_whole_file.py',
               'the second step: how every question is answered of the whole file, read in windows when it '
               'is too long for one ask'),
              ('judging/lessons/judging/sheet_of/the_stand_in_judges_sheet.py',
               'what the returned sheet holds beside the value: its range, what is missing with one version, '
               'every answer and the questions answered no'),
              ('episodes/lessons/answer_question/grading_and_handing_in_done_by_code.py',
               'an Episode that makes this call by code on the go after a report is written, and reports a '
               'judging that failed as a need rather than dropping it'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/a_tool_called_in_the_go_or_put_in_a_child_for_its_iterating.py',
               'why this call, though it makes many model asks, is a tool called as one step of a go and not '
               'a child Episode of its own: nothing about it is tried several ways and summed up'),
              ('episodes/lessons/choose_columns/work_out_what_the_answer_is_for_and_score_from_that.py',
               "Checks written from what the answer is for, each yes shown by a source's own words, when "
               'there are sources to show it by.'))}
