LESSON = {'topic': 'Telling a request too long, a request a firewall refused and a refused answer apart, in a go that '
          'shows a long view',
 'use_when': 'a go shows the model a view that may grow past what the service takes, and must act '
             'differently on each kind of refusal',
 'files': ('task.py', 'messages/internal_summary.py', 'messages/final_to_parent.py'),
 'with': ('RefusedByFirewall', 'Rejection'),
 'says': 'ask_model raises RequestRefused when the service refuses the request itself (it answers 400, 413 '
         'or 422, which the transport names in its route); RefusedByFirewall, a kind of it, for an HTTP 403 '
         "that came with a page and not the service's own JSON error; ModelUnavailable for any other failure "
         "to reach the model, the service's own 403 among them; and Rejection for an answer the check "
         "refused. The library's example Episodes that read a long view in windows catch them in this order. "
         'RefusedByFirewall first: the go returns request_refused with what it said (in the Episode that '
         "reads pages, when a part of a page was shown, that part's read as failed with what it said) and "
         "cuts nothing, since, as their code says, 'the same text is refused however often it is sent, so it "
         "is not cut'. Then RequestRefused, read as the view being too long: while halves of the window "
         'shown is not None the go returns nothing_done with cut, the summary adds one to depth, and the '
         'next go shows the window cut again from the same place; a window down to one character returns '
         'request_refused (the Episode that reads pages first chooses which of two texts shown to cut: '
         "halves' lesson). Then Rejection, returning rejected. Each cut goes up in the report under needs "
         'with what the service said.',
 'leads_to': (('model_asking/lessons/windows/window_at/the_window_holding_a_place.py',
               'the cut step: depth and at kept in the summary, so the window refused is shown again cut, '
               'from the same place'),
              ('model_asking/lessons/windows/halves/cutting_the_larger_of_two_texts.py',
               'the cut in the Episode that reads pages, which first chooses which of the two texts shown to '
               'cut, and when neither can be cut'),
              ('model_asking/lessons/model_asking/Rejection/a_refused_answer_is_a_go_spent.py',
               'the refused answer: what the go returns and why it counts for the stop rule though it '
               'brought nothing'),
              ('yield_estimators/lessons/stop_rules/observations/which_goes_task_py_marks_nothing_done.py',
               'why the cut is marked nothing_done and the firewall refusal and the refused answer are not, '
               'and how a series of marked goes still ends'))}
