LESSON = {'topic': 'command_line_entry_for_a_run_plan',
 'use_when': 'starting one retained run from a plan file as a separate process, as a launcher that submits jobs does',
 'files': ('task.py',),
 'says': 'main(argv) takes exactly one operand, the path of a plan file, runs the plan with '
         "run_native_hmmer_preparation, prints one line of JSON (the record's version, its return code, the number "
         'of failures and the path of the bundle) and returns 0 when the run recorded no failure and 1 otherwise. A '
         'different number of operands raises. The launcher in the library starts it as "python -m" on this module '
         'with the plan file, so the run is a process of its own that a job system can own and measure; call '
         'run_native_hmmer_preparation directly when no such separate process is wanted.'}
