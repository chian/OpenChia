LESSON = {'topic': 'The service refuses the request itself: RequestRefused',
 'use_when': 'a go asks the model and the service refuses what was sent, most often a form that is not a '
             'JSON schema it takes or a text too long to read',
 'files': ('task.py',),
 'says': 'RequestRefused is raised by ask_model when the model service refuses the request itself. Most '
         'often the form is not a JSON schema the service takes (an enum that is not a list, say), or the '
         'instructions and text together are longer than the model reads. The same ask is refused every '
         'time, so asking again with the same things is no use: change the form or shorten the text, or read '
         'a long text in windows. It is a ValueError, as a call made with wrong values raises, so the run '
         "counts it as the asking Episode's own doing: its run fails and its parent is told why, where "
         'ModelUnavailable stops every run. RefusedByFirewall is a kind of it, so catch the narrower one '
         'first.',
 'leads_to': (('model_asking/lessons/windows/windows/read_in_windows_never_cut.py',
               'how a text too long is read in windows, with depth counting the refusals, so nothing of it '
               'is cut away'),
              ('model_asking/lessons/model_asking/RequestRefused/three_refusals_in_a_go_that_shows_a_long_view.py',
               "how a go that shows a long view acts on this refusal, on a firewall's and on a refused "
               'answer, and when a window that cannot be cut more is said as refused'))}
