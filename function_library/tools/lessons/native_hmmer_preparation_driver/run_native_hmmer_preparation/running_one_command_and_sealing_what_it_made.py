LESSON = {'topic': 'running_one_command_and_sealing_what_it_made',
 'use_when': 'running one external command once on copies of its inputs and keeping a sealed record of the bytes it '
             'read and made, with no interpretation of the output and no retry',
 'files': ('task.py',),
 'says': "run_native_hmmer_preparation(plan) makes the attempt folder exclusively, records the program's digest, "
         'copies every operand in (and the working copies the command may change), checks the dangerous '
         'preconditions from the copied bytes, runs the command once with no input, and then measures every input, '
         'working copy and output again, checks the folder against the allocation, and seals the whole in '
         'bundle.json. Every shortfall is a coded failure in the bundle (a missing or changed input, a size over the '
         'scratch bound, a nonzero return code, a missing output) and the run goes on to record what it can; it is '
         'the record that is kept, and nothing is judged scientifically, retried or followed up. The preflight '
         'refuses, before the command runs, inputs that would make the native program misbehave: a model file whose '
         'first bytes are not a model signature, an alignment-to-model request whose range lies past the last '
         'matching column, queries that are empty, over 254 symbols, not plain DNA letters or lack the final '
         'newline, and a database made on a different byte order or integer width; these are limits of the native '
         'programs, not choices of an Episode. The 1 MiB copy block is only the unit of copying, and the scratch '
         'bound is re-checked after each block so a copy that outgrows the allocation stops at once. Called again on '
         'an attempt already sealed, it returns the sealed record after validating it again; on a folder it does not '
         'own, or one begun but never sealed, it raises rather than run twice. Use it for a command whose result '
         'must be retained exactly as it came from the machine, where a second run could differ; the caller owns the '
         'job and the allocation.'}
