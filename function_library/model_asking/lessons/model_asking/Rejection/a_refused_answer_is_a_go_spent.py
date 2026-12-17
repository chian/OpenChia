LESSON = {'topic': 'A refused answer as a go the run spent, which the stop rule counts',
 'use_when': "deciding what a go returns when the model's answer was refused by the check, and whether the "
             'stop rule should count that go',
 'files': ('task.py', 'messages/internal_summary.py', 'yield_estimator.py'),
 'says': "When ask_model raises Rejection, the go returns what was refused and why, {'rejected': {'gave': "
         "rejection.rejected, 'why': rejection.detail}}, and does nothing else (the thinking child also "
         "returns the outlines it made earlier in that go); nothing asks again inside the go. The library's "
         'example Episodes that answer a research question do not mark such a go nothing_done, and their '
         "code says why: 'A refused answer is a go the run spent: it counts, so a run whose every answer is "
         "refused still ends by its own stop rule.' The library's ready stop rules leave a go whose outcome "
         'says nothing_done out of everything they read, its seconds too, so marked that way such goes would '
         'not count. The same Episodes do mark nothing_done on a go that did nothing: the service refused '
         'the request as too long and the view is to be cut again, or the model chose read_on, to see the '
         'next part of a long view, and did nothing else. The summary keeps the last refused answer, and the '
         'next go shows the model what it gave and why it was refused.',
 'leads_to': (('yield_estimators/lessons/stop_rules/observations/which_goes_task_py_marks_nothing_done.py',
               'the mark itself: how the ready rules leave a nothing_done go out of all they read, and the '
               'whole list of which goes are marked and which are not'),
              ('model_exchange/lessons/validity_fix/valid_answer/a_validity_fix_is_not_a_gate.py',
               'the other design, for a go that must end in a command: the same model is asked for the same '
               'command in a valid form until it fits, and the choice is never judged'))}
