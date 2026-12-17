LESSON = {'topic': 'Where the library catches ModelUnavailable: the judging of a handed-in file says it as a failure',
 'use_when': 'a step that asks the model judges work already made, and a model out of reach should leave '
             'that judgement undone rather than end the go',
 'files': ('task.py',),
 'says': 'Uncaught, ModelUnavailable is a failure of what the run is supplied, and the whole run stops. The '
         "library's judge_file catches it, with Rejection and RequestRefused, and returns {'failed': why} in "
         "place of a sheet; its docstring: 'Nothing raised by an ask ends the caller's go: a model that "
         "cannot be reached is said as a failure here too.' A model out of reach is not asked again inside "
         'judge_file (only an ask refused or answered unusably is made again, over each half of its '
         'questions). The example Episode that hands in a report keeps such a reading as one that could not '
         "be judged, tells its model 'the next report written is handed in and judged', and does not hand "
         'the same report in again. Outside such a judgement, a go that asks with ask_model leaves '
         "ModelUnavailable uncaught, as the library's example tasks do.",
 'leads_to': (('judging/lessons/judging/judge_file/judging_a_file_as_the_hidden_judge.py',
               'the judging call itself: what it is given, the versions kept for the run, and the failed '
               'reading it returns in place of a sheet'),
              ('episodes/lessons/answer_question/grading_and_handing_in_done_by_code.py',
               'the example Episode that hands in and has judged by code, and reports a judging that failed '
               'under needs and to its model, going on to the next report'),
              ('model_asking/lessons/model_asking/ModelUnavailable/the_model_cannot_be_reached.py',
               'the rule everywhere outside such a judgement: ModelUnavailable is left uncaught and ends the '
               'run'))}
