LESSON = {'topic': 'The command line of the driver: exactly one plan file, a one-line summary, an exit code',
 'use_when': 'starting one selected native paired BLAST attempt as a separate process under a durable local or batch '
             'lifecycle, which names the plan file as the only argument',
 'says': 'main(argv=None) takes exactly one argument, the path of a plan file (otherwise it raises '
         "'native_blast_exact_plan_file_operand_required'), reads it, calls run_native_blast and prints one JSON "
         "line with the bundle's version, return code, number of failures and the bundle.json path. It returns 0 "
         'when the bundle holds no failures and 1 otherwise, so the lifecycle can tell a clean attempt from one with '
         'recorded failures, and the recorded failures are in bundle.json. It chooses nothing: the plan, with its '
         "policy, is the caller's.",
 'files': ('task.py',)}
