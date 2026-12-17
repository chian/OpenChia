LESSON = {'topic': "Telling a firewall's refusal page from the service's own 403",
 'use_when': 'a message from a failed model call must be read for whether a firewall in front of the service '
             'refused it, outside ask_model',
 'files': ('task.py',),
 'says': 'firewall_refusal(message) returns the reason in plain words when the message says HTTP 403 and '
         "what came with it is a page, and None otherwise. A 403 whose reply is the service's own JSON "
         "object (a token not allowed, say) is not a firewall's, and a 403 with nothing said cannot be told "
         'either way, so both give None. This is plumbing that ask_model calls on a failed call to decide '
         'between RefusedByFirewall and the other refusals; an Episode asks with ask_model and catches '
         'RefusedByFirewall, and does not call this itself.',
 'shows': 'from function_library.model_asking.model_asking import firewall_refusal\n'
          '\n'
          'blocked = firewall_refusal("model replied HTTP 403: <html><title>Request '
          'Blocked</title></html>")\n'
          'assert "Request Blocked" in blocked\n'
          'assert firewall_refusal(\'model replied HTTP 403: {"error": "token not allowed"}\') is None\n'
          'assert firewall_refusal("model replied HTTP 403:") is None\n'
          'assert firewall_refusal("model replied HTTP 500: <html>oops</html>") is None',
 'runs': 'python',
 'leads_to': (('model_asking/lessons/model_asking/RefusedByFirewall/the_firewall_refuses_the_text.py',
               'what an Episode does when ask_model raises RefusedByFirewall: stop sending that text, and '
               'put the refusal in a summary since its words never hold the text'),
              ('model_asking/lessons/model_asking/RequestRefused/three_refusals_in_a_go_that_shows_a_long_view.py',
               'where the firewall refusal is caught in a go, before the request too long and the refused '
               'answer, and what the go returns for it'))}
