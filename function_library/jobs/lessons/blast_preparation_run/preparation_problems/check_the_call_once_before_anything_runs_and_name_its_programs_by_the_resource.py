LESSON = {'topic': 'One check by code of the call a model filled, made before anything runs, that returns every thing '
          "to fix at once; and the programs the job runs named by the resource's own configuration and the "
          'digest of the file',
 'use_when': 'an Episode lets a model fill a small call that starts a job on a resource, a bad call must '
             'come back with its reasons before any time or resource is spent on it, and the job must run '
             "programs chosen by the machine's own setup rather than by a path the commission or the model "
             'writes',
 'files': ('task.py',),
 'says': 'preparation_problems(call, fields=, records=, resources=, executable_directory=, python=) returns '
         "a list of {'code', 'field', 'detail'}, empty when the call can simply run. It is code, not a "
         'second model call: the model fills only the call (the resource it names and the kind it wants), '
         "and everything the call is compared with is already held: the commission's controlled fields, the "
         'records the Episode holds, the descriptions of the bound resources and the program directory the '
         'resource is configured with. Every condition is a plain fact of the situation, so each row says '
         'something that cannot run, never that a choice is unwise. In order: the resource is bound; it is '
         "local; the call's kind is the commission's; the commission is a valid job description; the input "
         "is held; it parses as a FASTA of the molecule; it is within the resource's own size bound "
         '(policy.scratch_bytes); each program the job runs is an executable file of the configured '
         "directory; the job's Python is executable; and, only when nothing above failed, the job compiles "
         '(which reads its kind again from the plan and compares it with the declared one). Faults are '
         'collected in one pass so that one answer fixes them all, except that an invalid commission returns '
         'at once with the faults found so far, since the tests after it read its fields. A fault of the '
         'commission or of compiling comes back as a code, never as an exception. PROBLEM_CODES lists the '
         'codes. The check launches nothing, so a call that could not start is answered before any job '
         'exists.\n'
         '\n'
         'What runs is named by the resource, not by the commission. '
         "software_identities(executable_directory, programs) returns {program: {'executable', 'sha256', "
         "'engine_version'}} for each program found in the directory the resource is configured with: the "
         "resolved path and the sha256 of the file's bytes (engine_version is None here). A commission "
         "carries no path, so what runs is decided by the machine's setup, and the plan records exactly "
         "which file it relied on; compile_preparation takes these identities as the job's software. It "
         'reads each file, so it raises OSError for a missing program; that is why the check tests that each '
         'program is executable before it compiles. A database build runs makeblastdb and blastdbcmd; any '
         'other kind runs the one program its fields name.\n'
         '\n'
         'The same check is built for other calls that start a local job. check_prepare and check_blast of '
         'the all-vs-all tool, and check_rna_family_scan_request of the RNA family scan, give rows for a '
         'resource that is not bound or not local and for a program or an interpreter that is not '
         'executable, and beside them what is particular to that call (a set of at least two sequences, a '
         'held database product; a query of the scope not already scanned, a configured database). '
         'preparation_problems alone also compiles the job, as its last test, so a commission that is valid '
         'field by field but does not compile is refused here too, as a row.\n'
         '\n'
         "No decision of an Episode turns on a number here: the size bound is the resource's own policy, and "
         'every other test is a fact.',
 'shows': 'from function_library.jobs.blast_preparation_run import preparation_problems\n'
          '\n'
          'class Records:\n'
          '    def holds(self, ref):\n'
          '        return False\n'
          '\n'
          "fields = {'kind': 'database_build', 'molecule': 'protein', 'input_ref': 'set', 'parse_seqids': "
          "False, 'hash_index': False, 'db_version': 5}\n"
          "resources = {'here': {'kind': 'local', 'policy': {'scratch_bytes': 10}}}\n"
          "rows = preparation_problems({'resource_id': 'here', 'kind': 'database_build'}, fields=fields, "
          'records=Records(),\n'
          "                            resources=resources, executable_directory='no_such_directory', "
          "python='no_such_python')\n"
          "assert [row['code'] for row in rows] == ['input_not_held', 'program_missing', 'program_missing', "
          "'python_missing']\n"
          "assert [row['detail'] for row in rows if row['code'] == 'program_missing'] == ['makeblastdb', "
          "'blastdbcmd']\n"
          '\n'
          "rows = preparation_problems({'resource_id': 'elsewhere', 'kind': 'database_build'}, "
          "fields={'kind': 'masking'},\n"
          "                            records=Records(), resources=resources, executable_directory='.', "
          "python='.')\n"
          "assert [row['code'] for row in rows] == ['resource_not_bound', 'kind_differs_from_commission', "
          "'commission_invalid']\n",
 'runs': 'python',
 'seen_in': (('jobs/blast_preparation_run.py',
              'preparation_problems, its order and PROBLEM_CODES; software_identities and PROGRAMS; '
              'prepare_locally is what runs a call the check let through'),
             ('forms/blast_preparation_job.py',
              'validate_commission, describe_fasta and compile_preparation are the checks it calls; '
              "compile_preparation takes the identities as the job's software"),
             ('tools/all_vs_all_run.py',
              'check_prepare and check_blast: the same rows for resource and programs, with what is '
              'particular to each call, and no compiling'),
             ('tools/rna_family_scan.py',
              'check_rna_family_scan_request: the same row for the program, one row (resource_is_not_local) '
              'for a resource that is not bound or not local, with what is particular to a scan (a query of '
              'the scope not already scanned, a configured database whose manifest is there), and no '
              'compiling')),
 'leads_to': (('jobs/lessons/blast_preparation_run/launch_preparation/launch_and_leave_or_wait_in_one_unit_come_back_once_record_what_it_built.py',
               'the path a call takes once the check finds nothing to fix: launched and left or run in one '
               'unit, then judged and recorded'),
              ('model_exchange/lessons/validity_fix/valid_answer/a_validity_fix_is_not_a_gate.py',
               'where rows of what cannot run go in an Episode: the same model asked for the same command '
               'repaired, which never judges the choice'),
              ('forms/lessons/blast_preparation_job/compile_preparation/what_is_known_before_launch_names_the_product_and_is_what_the_build_is_checked_against.py',
               'what compiling the job settles, which this check runs last: the input counted from its bytes '
               'and refused as the program would, and the product named by a digest'))}
