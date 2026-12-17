LESSON = {'files': ('task.py',),
 'says': 'validate_muscle_alignment_native_manifest(value) accepts a dict with exactly version, request, argv, '
         'returncode, files and issues, and gives back a copy. It checks the byte relationships only: the request is '
         'valid; argv is what muscle_alignment_native_argv gives for it; each file row names a known role (input, '
         "alignment, stdout, stderr), sits at its fixed path beneath the run's directory with its fixed format, "
         'carries a hash and size, appears once and in that role order; issues are known codes, none repeated. Then '
         'each problem must be present exactly when its cause is: the non-zero-exit issue exactly when the exit code '
         'is not 0; a "file unavailable" issue exactly when the file\'s row is missing (for the alignment, "missing" '
         'or "unavailable", one of the two); "alignment empty" exactly when the alignment has size 0; "staged input '
         'changed" exactly when the input row\'s hash or size differs from the request\'s. A record whose problems '
         'do not match its files raises a ValueError. It does not prove the record came from a real run, only that '
         'it is consistent, so who accepts a record must still trust whoever ran it. It reads no file.',
 'topic': 'Checking that the record of an alignment run agrees with itself',
 'use_when': 'a tool keeps a record of an external alignment run (files made, exit code, problems seen) and a reader '
             'must be able to trust that the problems listed are exactly the ones the files and exit code show'}
