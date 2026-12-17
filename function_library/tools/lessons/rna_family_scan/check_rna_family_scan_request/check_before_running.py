LESSON = {'topic': 'Check a family-scan request before anything runs, and say what to choose instead',
 'use_when': 'an Episode lets its model choose a sequence, a family database and a resource for one scan and the '
             'request must be refused with a fix list before a job is made',
 'files': ('task.py',),
 'says': 'check_rna_family_scan_request(request, sequences=, scope_subjects=, resources=, scanned=, databases=, '
         "executable_directory=, molecules=('rna',)) gives back a list of problems, each with a field, a code and, "
         'where there is a choice, choose_from; an empty list means the request can run. It refuses a query that is '
         'not a sequence of the scope or not of the allowed molecules, a target already scanned (a repeat of the '
         'same scan adds nothing, so the model is offered the sequences not yet scanned), a database not among the '
         'configured ones, a resource that is not local, and a manifest or program file that is not present or not '
         "readable and executable (these are reported with the field 'settings', since the model cannot fix them). A "
         "caller that scans DNA names molecules=('dna',) or both: the scan is the same, because the program reads T "
         'as U, searches both strands, and the database size counts the letters searched whatever the molecule. Use '
         'it as the one check of a scan tool so that a bad request makes no unit. The database names the model may '
         "choose from are the keys of databases, so the choice is the Episode's configuration, not a fixed list in "
         'the code.'}
