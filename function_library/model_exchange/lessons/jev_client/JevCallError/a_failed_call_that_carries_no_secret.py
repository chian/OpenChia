LESSON = {'topic': 'JevCallError: the error of a Jev call that failed, which never holds the key',
 'use_when': 'telling a failed call to the measuring model apart from a request the caller packed too large',
 'files': ('task.py',),
 'says': 'JevCallError, a RuntimeError, is raised when the key cannot be read or is empty, when the request '
         'cannot be sent, when the provider answers with an HTTP error, or when the answer is not JSON, '
         'lacks an asked answer or holds a probability outside [0, 1]. Its message names what failed and '
         "never the key. A request over Jev's token budgets is a ValueError instead, raised before sending: "
         'the caller packed it too large. The Episodes that measure with Jev do not catch it, so the unit '
         'that called Jev fails.',
 'shows': 'from function_library.model_exchange.jev_client import JevCallError, JevDecisionClient\n'
          '\n'
          'try:\n'
          "    JevDecisionClient(api_key='')\n"
          "    raise AssertionError('not raised')\n"
          'except JevCallError as error:\n'
          "    assert str(error) == 'jev_api_key_empty' and isinstance(error, RuntimeError)\n",
 'runs': 'python',
 'leads_to': (('model_exchange/lessons/jev_client/JevDecisionClient/its_key_its_limits_and_its_failures.py',
               'where the key is read and the budgets past which a request is refused with ValueError, the '
               'other failure this lesson sets apart'),
              ('model_asking/lessons/model_asking/RequestRefused/three_refusals_in_a_go_that_shows_a_long_view.py',
               'the design for when a refused request should be acted on in the next go and not fail the '
               'unit: a request too long, a firewall refusal and a refused answer told apart'))}
