LESSON = {'topic': 'Verifying a sealed BLAST attempt manifest against its directory without capturing anything again',
 'use_when': 'trusting a sealed native BLAST attempt (reading it back, or finding it already done) only after the '
             'manifest, the original plan and the files on disk are shown to agree',
 'says': 'validate_native_blast_bundle_files(bundle, directory) checks that a sealed attempt manifest agrees with '
         "the attempt's owner record and with the files on disk, and gives back the bundle, recapturing nothing. It "
         'requires the identity, request, program, mode, bindings, software record and outcome rows to be of the '
         'sealed shape and to match the plan; each input and artifact to be a regular file inside the directory with '
         'the recorded size and sha256; and the realized command and environment to equal what the request compiles '
         'to now. A bundle with return code 0 and no failures must hold every declared output. Any disagreement '
         'raises ValueError with a code naming it. Use it before trusting a sealed attempt, on every read.',
 'files': ('task.py',)}
