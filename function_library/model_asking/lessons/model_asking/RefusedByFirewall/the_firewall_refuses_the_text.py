LESSON = {'topic': 'Something in front of the model service refuses the request for what its text holds: '
          'RefusedByFirewall',
 'use_when': 'a go sends text that includes code or markup to the model and the ask is refused with an HTTP '
             '403 page, however often it is sent',
 'files': ('task.py',),
 'says': 'RefusedByFirewall is a RequestRefused that ask_model raises when a firewall in front of the '
         "service answered HTTP 403 with a page of its own, because the request's text matches one of its "
         'patterns for attacks on web sites; ordinary code can match one. The same text is refused however '
         'often it is sent, so stop sending it: leave it out of what is sent next. Its words say what '
         "refused the request and never hold the request's text, so it is safe to put in a summary. Catch it "
         'before RequestRefused when the Episode has something different to do for it.',
 'leads_to': (('model_asking/lessons/model_asking/firewall_refusal/telling_a_firewall_refusal.py',
               "how ask_model tells a firewall's refusal page from the service's own 403, and why a 403 with "
               'nothing said is not taken as a firewall'),
              ('model_asking/lessons/model_asking/RequestRefused/three_refusals_in_a_go_that_shows_a_long_view.py',
               'the order a go catches it in, before RequestRefused, and what the example returns: '
               'request_refused with what it said, and nothing cut'),
              ('yield_estimators/lessons/stop_rules/observations/which_goes_task_py_marks_nothing_done.py',
               'why the go a firewall refused is not marked nothing_done, so the stop rule counts it'))}
