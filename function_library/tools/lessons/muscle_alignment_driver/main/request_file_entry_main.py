LESSON = {'files': ('task.py',),
 'says': 'main(argv=None) takes two paths, a request file and a result file, as a command line. The request file is '
         'JSON holding operation "protein_conservation_native" and arguments holding only request; the result path '
         'must sit in the same folder as the request, must not be named muscle-alignment-native, and must not '
         'already exist (not even as a link). It runs run_muscle_alignment_native with that folder as the output '
         'directory and writes the manifest as compact sorted JSON to the result path, which cannot be written '
         'twice, then returns 0. Every refusal is a ValueError beginning muscle_alignment_, so a process started '
         'this way ends with a failure and no result file; a run that made a record of problems still ends normally, '
         "because the problems are in the record. Use it when the alignment must run apart from the Episode's own "
         'process; call run_muscle_alignment_native directly when it need not.',
 'topic': 'Running one alignment from a request file and writing the record beside it',
 'use_when': 'an outer runner starts the alignment as its own process from a request file and expects a record file '
             'next to it'}
