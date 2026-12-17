LESSON = {'topic': 'check_kraken2_request: the things to fix in a Kraken 2 request, found before anything runs',
 'use_when': 'a tool of an Episode runs a classifier on one held DNA sequence on a local machine, and a request that '
             'cannot run should be turned back before a job is made',
 'files': ('task.py',),
 'says': 'check_kraken2_request(request, *, sequences, scope_subjects, resources) returns a list of problems, one '
         'for each condition that fails, and an empty list when the request can run. The conditions are three: the '
         "query is a subject of the Episode's scope; the query is DNA (the indexes hold nucleotide k-mers); the "
         'resource is a local one. Each problem names the field, a code and what to choose from, so the model that '
         "filled the request can mend it. It reads the request and the Episode's own tables and runs nothing. Where "
         "the request's fields are already drawn from fixed sets (the DNA sequences of the scope, the bound local "
         'resources), as the organism identification Episode offers them, these conditions hold by construction; use '
         'the check where a request can name something outside those sets. It indexes sequences by the query, so a '
         'query that is not a held sequence raises KeyError rather than being listed as a problem.'}
