LESSON = {'topic': 'Running one selected paired BLAST command once, with its inputs checked and its outputs sealed in a '
          'manifest',
 'use_when': 'carrying out one already selected native paired-sequence BLAST command inside the resource boundary a '
             "caller's lifecycle provides, so that the command runs at most once for one attempt and everything of "
             'it is retained as one sealed manifest',
 'says': 'run_native_blast(plan) carries out one selected native paired BLAST command once and seals everything of '
         'it as bundle.json. It makes the attempt directory exclusively, stages each operand (size and sha256 '
         'checked against the request, scratch allowance watched), checks that each is one ungapped FASTA record of '
         'the molecule the program and role need, and only when no failure is recorded makes one subprocess call '
         "with no timeout of its own: the caller's lifecycle owns the process and hard limits, and the supplied "
         'memory and scratch policy is validated, never replaced. Failures (software digest, inputs, scratch limit, '
         'non-zero return code, missing output) are recorded in the bundle with stage and code, not raised. The same '
         'plan given to an existing attempt never runs the command again: a sealed attempt is validated and '
         "returned, an unsealed one raises 'native_blast_unsealed_attempt_execution_uncertain' since a killed "
         'producer leaves one and that uncertainty does not permit another invocation. It has no model, retry, '
         'polling or resource choice and grades nothing.',
 'files': ('task.py',)}
