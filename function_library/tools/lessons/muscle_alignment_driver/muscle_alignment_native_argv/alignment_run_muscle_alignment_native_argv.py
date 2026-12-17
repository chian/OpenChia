LESSON = {'files': ('task.py',),
 'says': 'muscle_alignment_native_argv(request) validates the request and gives the argument list: the program path, '
         'then -align input.fasta -output aligned.fasta, then -threads, -randseed, -perturb, -perm, -consiters and '
         "-refineiters with the request's values written as text. The file names are relative: the run is started "
         'inside its own directory with the input copied there as input.fasta, so the command never names the '
         "caller's path. The same function is used to start the run and, in "
         "validate_muscle_alignment_native_manifest, to check that a record's argv is the one its request produces, "
         'which is why a record cannot claim a command that its request would not give. The command is a list given '
         'to the process directly, never run through a shell.',
 'topic': 'The fixed command line of the alignment run',
 'use_when': 'a tool needs the exact argument list that an alignment run uses, so that the record of the run and the '
             'run itself cannot disagree'}
