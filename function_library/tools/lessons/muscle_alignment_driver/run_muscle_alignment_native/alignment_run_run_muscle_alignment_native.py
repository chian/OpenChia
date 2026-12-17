LESSON = {'files': ('task.py',),
 'says': 'run_muscle_alignment_native(request, *, output_directory) validates the request, then (1) checks the '
         'program at the pinned path has the pinned hash and size and can be run, (2) creates the directory '
         'muscle-alignment-native inside output_directory and raises muscle_alignment_native_attempt_exists if it is '
         'already there, so an attempt is made once and never overwritten or repeated, (3) copies the input into it '
         'as input.fasta, taking no more bytes than the request declares, and checks its hash and size, (4) makes '
         'tmp and cache folders there and starts the program inside the directory with no input, no shell, stdout '
         'and stderr written to new files, and a small environment (temporary and cache folders in the directory, '
         'OMP_NUM_THREADS equal to threads, language C), (5) waits, then checks the program was not changed during '
         'the run and looks at each of the four files. It gives back a manifest, validated by '
         'validate_muscle_alignment_native_manifest. A non-zero exit, a missing or empty alignment, a changed '
         'program or a changed copy of the input are not raised: each is a named code in issues of the record, so '
         'the Episode sees what went wrong and decides what to do. What it raises is a failure to begin: a program '
         'or input that is not what the request pinned, an existing attempt, a program that cannot be started (no '
         'exit code is invented then; the files made stay where they are). Files it makes are set read-only. It does '
         'not parse the alignment, judge it, or publish it: the next step reads aligned.fasta. The directory modes, '
         "the environment and the exclusive creation are the tool's own guards on its own files and take nothing "
         'from an Episode.',
 'topic': 'One recorded attempt at aligning a file with an external program, never repeated',
 'use_when': "an Episode's tool must align sequences with an installed program and hand back an exact, checkable "
             'record of that one attempt, with the files it left, instead of a bare success or failure'}
