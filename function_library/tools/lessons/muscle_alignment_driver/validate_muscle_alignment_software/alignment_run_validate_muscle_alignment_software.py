LESSON = {'files': ('task.py',),
 'says': 'validate_muscle_alignment_software(value) accepts a dict with exactly path, sha256 and size_bytes and '
         'gives back a copy. The path must be absolute, written in its plain form (no "..", no doubled slash, no '
         'backslash or line break, not the root), the hash is 64 lowercase hex digits, the size a whole number of at '
         'least 0. It only checks the form: it does not open the path or look at the file, so whether the file '
         'really has that hash and size is settled later by run_muscle_alignment_native, before and after the run. '
         'Use it when the caller, not the tool, picks which program is run; the pin is what lets a later reader know '
         'which build made an alignment.',
 'topic': 'Pinning the alignment program by path, hash and size',
 'use_when': 'a tool runs an installed external program and the run must be tied to exactly one build of it, named '
             'by a path, a content hash and a size'}
