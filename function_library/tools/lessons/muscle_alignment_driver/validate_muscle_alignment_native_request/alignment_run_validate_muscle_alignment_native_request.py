LESSON = {'files': ('task.py',),
 'says': 'validate_muscle_alignment_native_request(value) accepts a dict with exactly version '
         '("muscle_alignment_native_request"), input, software and parameters, and gives back a clean copy. input '
         'holds the absolute path of the file to align, the description of the file the caller expects there '
         '(artifact_ref equal to "artifact_" followed by its sha256, sha256, size_bytes, format "fasta") and '
         'source_ref, which is None or "source_" followed by 24 to 64 hex digits. software and parameters are '
         'checked by validate_muscle_alignment_software and validate_muscle_alignment_parameters. The request names '
         'the exact bytes expected, so a run over a file that has changed since the caller looked at it is caught '
         'rather than aligned. Anything else raises a ValueError beginning muscle_alignment_.',
 'topic': 'The one request a single alignment run is made from',
 'use_when': 'a tool must run an alignment over one exact input file, with one pinned program and fully stated '
             'settings, and refuse anything that is not exactly that'}
