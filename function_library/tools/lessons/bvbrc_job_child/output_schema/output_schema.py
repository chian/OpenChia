LESSON = {'topic': "The schema of the model's one answer, offering only the steps the state allows",
 'use_when': 'constraining a deciding model to the one action its job state permits, with the fields of each '
             'controlled',
 'files': ('task.py',),
 'says': 'output_schema(binding, state) gives a JSON schema for one action: no_estimate offers estimate; estimated, '
         'estimate or launch; launched, monitor; finished, extract; failed, fix; extracted, none. The fields are the '
         "binding's own schemas, the basis one of ESTIMATE_BASES and the seconds in ESTIMATE_RANGE; the model "
         'chooses no wait. The checks still run on the answer, so the schema narrows what is offered and the checks '
         'say what cannot be run.'}
