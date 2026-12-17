LESSON = {'topic': 'The one check of a prepare_database call',
 'use_when': "validating a model's request to start a job on a local resource before anything is fetched or run, "
             'returning every thing to fix at once',
 'files': ('task.py',),
 'says': 'check_prepare(call, *, commission, per_candidate, reader, resources, blast_directory, python) returns a '
         'list of problems, each {code, field} (with a detail for a missing program); an empty list means the call '
         "can run. The problems: resource_not_bound or resource_not_local (the call's resource_id must be one of the "
         "run's bound resources and a local one), set_needs_two_sequences (the commission's set has fewer than two "
         'members), program_missing for each of makeblastdb and blastdbcmd that is not executable in the BLAST '
         "directory, and python_missing. It runs no job and fetches nothing, so the model's answer is corrected "
         'cheaply and a job that could not start never costs a unit. Use one such check, returning all the problems '
         'together, for each tool whose call the model fills out; the problems are what the model is shown to fix.'}
