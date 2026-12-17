LESSON = {'topic': 'Asking a stand-in judge what the hidden judge would check, once for the run',
 'use_when': 'the task is scored by a judge the run never meets, and the Episode needs yes-or-no questions '
             'of what that judge would count',
 'files': ('task.py',),
 'says': 'versions_of(statement, judge, ask) is one ask, shown only the task statement and the judge named '
         "(a mapping with who, file, said and quoted_from_task), and never the asking Episode's reasoning. "
         'It returns a list of versions, each {"questions"}, every question given and none cut; how many '
         "versions there are is the model's own judgment. Make them once for the run and keep them, so that "
         'readings of different contents of the file use the same questions. An Episode usually calls '
         'judge_file, which makes the versions when none are handed in and hands them back to keep, and '
         'calls versions_of itself only when it wants the questions apart from any answers. ask defaults to '
         'ask_model; a binding of it that records each ask may be passed. It raises what ask_model raises '
         '(Rejection, RequestRefused, ModelUnavailable); judge_file turns those into a failure instead.',
 'leads_to': (('judging/lessons/judging/versions_of/versions_in_one_reply_as_many_as_judges_differ.py',
               "why every version comes in one ask, and why how many there are is the stand-in's to say and "
               "not code's"),
              ('judging/lessons/judging/judge_file/when_a_stand_in_judge_is_the_right_measure.py',
               'what each part of the judge mapping says (who, file, said, quoted_from_task), and how the '
               "stand-in is shown the task's words by it"),
              ('judging/lessons/judging/judge_file/judging_a_file_as_the_hidden_judge.py',
               'the call that makes the versions when none are handed in, hands them back to keep, and turns '
               'what this raises into a failure'))}
