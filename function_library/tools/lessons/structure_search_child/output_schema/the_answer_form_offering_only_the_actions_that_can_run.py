LESSON = {'topic': 'The answer form, offering only the actions that can run',
 'use_when': 'running one job on a remote web service from an Episode that estimates, launches, waits and fetches, '
             'possibly across several visits: giving the deciding model exactly the actions its present state allows, '
             'with controlled fields',
 'files': ('task.py', 'messages/msg_to_child.py'),
 'says': "output_schema(binding, state, sources) gives the schema of the model's answer: one action with its fields, "
         "from get_model (only when sources holds a source to try), estimate (the binding's estimate fields, expected "
         "seconds between 1 and 604800, and a basis from ESTIMATE_BASES), launch (the binding's request fields), "
         'monitor (a handoff reference, a wait of 0 to WAIT_RANGE_MAX seconds, a revised expected remaining time) and '
         'extract, and fix only while the state is failed (the failure code and the request field to change). No '
         'action ends the Episode: the stop belongs to the yield controller. The ranges are bounds the units '
         'themselves can carry out.'}
