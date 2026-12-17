LESSON = {'topic': 'The command of one covariance-model scan as a list of arguments',
 'use_when': 'an Episode runs a structured RNA family search as a local job and needs the exact command, built from '
             'the database manifest and the query length',
 'files': ('task.py',),
 'says': 'job_argv(executable, manifest, length) gives the command cmscan -Z <megabases> --cut_ga --rfam --nohmmonly '
         '--cpu 1 --tblout cmscan.tblout --fmt 2 --clanin <clan file> -o cmscan.out <covariance database> query.fa. '
         "The database and clan file paths come from the manifest the Episode's settings name; the query and the "
         "outputs are files of the job's own directory. The options are those the family database documents for "
         "annotating a sequence: --cut_ga takes each family's own curated gathering threshold as the cut-off, --rfam "
         'and --nohmmonly are its fast and sensitive mode, and --cpu 1 keeps the job to one processor. None of these '
         'takes a decision from the model: the model chooses the query, the database and the resource, and the '
         "command follows. A manifest without 'files' with 'clan_file' and 'covariance_database' paths raises "
         'KeyError.'}
