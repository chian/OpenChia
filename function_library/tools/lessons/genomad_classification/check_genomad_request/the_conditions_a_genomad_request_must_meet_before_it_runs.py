LESSON = {'topic': 'check_genomad_request: the things to fix in a geNomad request, found before anything runs',
 'use_when': 'a tool of an Episode runs a classifier on one held DNA sequence on a local machine, and a request that '
             'cannot run should be turned back before a job is made',
 'files': ('task.py',),
 'says': 'check_genomad_request(request, *, sequences, scope_subjects, resources) returns a list of problems and an '
         'empty list when the request can run. The conditions are three: the query is a subject of the scope; the '
         'query is DNA; the resource is a local one. Each problem names the field, a code and what to choose from. '
         "It runs nothing. Where the request's fields are already drawn from fixed sets, as the organism "
         'identification Episode offers them, these conditions hold by construction; use the check where a request '
         'can name something outside those sets. A query that is not a held sequence raises KeyError rather than '
         'being listed.'}
