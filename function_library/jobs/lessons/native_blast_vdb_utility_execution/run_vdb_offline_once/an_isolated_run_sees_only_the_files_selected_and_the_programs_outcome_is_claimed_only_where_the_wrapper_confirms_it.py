LESSON = {'topic': 'Running an outside program isolated, seeing only files chosen beforehand: the selection checked '
          'before anything is built, the command built from the saved selection byte for byte, the files '
          "measured before and after, and the program's outcome claimed only where the wrapper confirms it",
 'use_when': 'an outside program must run with no network and only the exact files a saved job names, '
             "through a wrapper whose own failures could be mistaken for the program's, and the record of "
             'the attempt must later show what was run, on which files, and whether the program itself '
             'started and how it ended',
 'files': ('task.py',),
 'with': ('validate_vdb_offline_execution',
          'compile_vdb_offline_argv',
          'observe_vdb_offline_unstarted',
          'vdb_offline_native_outcome'),
 'says': 'The point: the wrapper (bwrap) gives the program its own filesystem, process and network '
         'namespace, and what the wrapper did is kept apart from what the program did. The record of the '
         'attempt (the receipt) says which command was run, the identity of every file it relied on before '
         "and after, and the wrapper's status; the program's start and exit code are claimed from it only "
         "when the wrapper's own records confirm them, and otherwise nothing is claimed. The status records "
         'qualify the attempted command; they are not a trace of what the program did and not a result.\n'
         '\n'
         'Five steps, one function each.\n'
         '1. Check the selection before a command is built (validate_vdb_offline_execution). The selection '
         'is a closed form: the launcher, the runtime files and their aliases, each file a path, a sha256 '
         'and a size, and one fixed profile of system interfaces. The environment is closed too: its fixed '
         'values switch usage reporting off and fix the locale, and its one configuration variable must be '
         "the path of the database's offline configuration. The job's executable must be exactly one of the "
         "runtime files, with the job's digest. No runtime or alias path is named twice; a database file "
         'named twice must have one identity; an alias points at a selected file and is not one. Every mount '
         'point is absolute, is not the root, lies outside /proc, /dev and /sys, and is neither equal to nor '
         'inside another. A selection that could be read two ways is refused (ContractError, the code for a '
         'configuration conflict) before it becomes a command.\n'
         '2. Build the command from the saved job alone (compile_vdb_offline_argv). Nothing is discovered on '
         "disk: only complete selected regular files (the runtime files, the database files and the job's "
         'inputs staged in the attempt folder) are bound, read-only, each at its own absolute path, listed '
         'once (a database that is a directory becomes its empty parent folders plus the exact file mounts); '
         'only tmp, cache and work inside the attempt folder are writable, no bound file or alias may '
         'overlap them, and no runtime file, database file or alias may overlap the attempt folder. The '
         "program's own command must equal what the job compiles to, so the wrapper cannot carry another. "
         'The environment variables are written sorted, because the order of keys in saved JSON is not part '
         'of the selection and a saved job must compile to the original command byte for byte. /proc, /dev '
         'and the root are remounted read-only, so device nodes stay usable while no regular file can be put '
         'there.\n'
         '3. Run once and measure (run_vdb_offline_once). It checks the selection again, makes the three '
         'writable folders (each a real folder, not a link) and measures every selected runtime file (size '
         'and sha256) before the run. A file that differs from its selected identity is a failure (the '
         "launcher's as launcher unavailable, any other as runtime identity mismatch) and the program is not "
         'started. The status file is opened exclusively whether or not the run goes on, so a second run in '
         'the same attempt folder fails on it. Then it runs the command with an empty environment, no '
         "standard input and the caller's output files; a refusal to start is a launcher failure. It reads "
         'the status records back (anything but one JSON object per line, or a number JSON cannot hold, is a '
         "status failure) and takes the child's pid and exit code only when each appears exactly once; it "
         "reads the wrapper's complaints from the standard-error file (which must be a real file, since it "
         'is read back by its name) to tell a failure to exec the program from a failure to set up; and it '
         "records status unavailable when the pid or the exit code is missing or the wrapper's return code "
         "differs from the child's. Last it measures the runtime files again, a change being an identity "
         'mismatch, and returns the receipt only after validate_vdb_offline_receipt has recomputed it from '
         'the job.\n'
         '4. An attempt stopped before execution still leaves its controls (observe_vdb_offline_unstarted): '
         'the same procedure with execution blocked. The receipt then shows which files were measured and '
         'that nothing ran (no command, no status records, no child), and it is checked like any other. It '
         'is the record of a failure found before the run, made without running the wrapper.\n'
         "5. Claim the program's outcome only where the wrapper confirms it (vdb_offline_native_outcome): "
         '(True, exit code) only when every runtime file matched before the run, a pid and an exit code are '
         "known, the wrapper's return code equals the child's exit code, and no failure says the launcher, "
         'the setup, the status, the exec or the configuration failed; otherwise (False, None): not claimed '
         'started, and no code. A file found changed after the run does not remove the observed outcome: it '
         'stays, qualified by its own failure. The raw facts of the wrapper stay in the receipt, separate.\n'
         '\n'
         'How the record is held together: the sealed record of the job carries the receipt, its started and '
         "return code are this function's answer, and the check of that record requires both to equal what "
         "the receipt gives and its offline failures to equal the receipt's, so the two records cannot "
         'disagree. Readers later fold the six offline failure codes into the closed vocabulary of how a job '
         "ended; a job not started that recorded the wrapper's status as unavailable and no setup, exec or "
         'launcher failure is said to have ended unknown, not failed.\n'
         '\n'
         'When to use it, and when not: use it when a program must see nothing but what was chosen and must '
         'not reach the network, and its evidence must stand later, because a wrapper that could not set up, '
         'could not exec the program or whose status could not be read would otherwise look like the '
         "program's own failure or success. Where a program needs no isolation the drivers of the library "
         "run it directly with the job's environment, and its start and return code are its own; none of "
         'this is needed there.\n'
         '\n'
         'Fixed values: the refused mount roots, the fixed environment values, the six offline failure codes '
         "and the name of the status file are the isolation's own contract; no decision of an Episode turns "
         'on them.',
 'seen_in': (('jobs/native_blast_vdb_utility_execution.py',
              'validate_vdb_offline_execution, compile_vdb_offline_argv, _run with run_vdb_offline_once and '
              'observe_vdb_offline_unstarted, vdb_offline_native_outcome; validate_vdb_offline_receipt '
              'closes the run'),
             ('forms/native_blast_utility_contracts.py',
              'compile_native_blast_utility_job, realized_path_maps, native_environment and '
              'database_file_selections, which the command is built from; the check of the sealed record '
              "that requires its started, return code and offline failures to equal the receipt's"),
             ('jobs/native_*_files.py',
              '_confined_file, _absolute_directory, _regular_reader and _digest_file: every file measured or '
              'read back stays inside its root and is a plain file'),
             ('jobs/native_blast_utility_*context.py',
              'qualified_utility_context: the offline failure codes folded into the closed list, and the '
              'not-started run with only an unavailable status said to have ended unknown'),
             ('tools/native_blast_driver.py',
              "the other circumstance: a program that needs no isolation, run directly with the job's "
              'environment')),
 'shows': 'from function_library.jobs.native_blast_vdb_utility_execution import vdb_offline_native_outcome\n'
          '\n'
          "receipt = {'runtime_files': [{'before_sha256': 'a', 'before_size_bytes': 1, 'expected_sha256': "
          "'a', 'expected_size_bytes': 1}], 'child_pid': 5, 'child_exit_code': 0, 'launcher_returncode': 0, "
          "'failures': []}\n"
          'assert vdb_offline_native_outcome(receipt) == (True, 0)\n'
          "assert vdb_offline_native_outcome({**receipt, 'launcher_returncode': 1}) == (False, None)\n"
          "assert vdb_offline_native_outcome({**receipt, 'child_pid': None}) == (False, None)\n"
          "changed_before = {**receipt, 'runtime_files': [{**receipt['runtime_files'][0], 'before_sha256': "
          "'b'}]}\n"
          'assert vdb_offline_native_outcome(changed_before) == (False, None)\n'
          "assert vdb_offline_native_outcome({**receipt, 'failures': [{'code': "
          "'offline_runtime_identity_mismatch'}]}) == (True, 0)",
 'runs': 'python',
 'leads_to': (('jobs/lessons/native_blast_vdb_utility_execution/validate_vdb_offline_receipt/a_receipt_is_valid_only_if_recomputing_it_from_the_job_gives_the_same.py',
               'how the receipt is checked, now and when read later, by recomputing what it must say from '
               'the job'),
              ('jobs/lessons/native_blast_utility_worker_context/qualified_utility_context/pathway_from_the_isolated_run_to_a_checked_context_plan_and_manifest.py',
               'the whole path this receipt starts, through the sealed record and the rebuilt context to the '
               'checked plan and manifest'),
              ('forms/lessons/native_blast_contracts/compile_native_blast_job/the_command_is_compiled_from_the_job_and_a_request_must_equal_its_own_compilation.py',
               "the program's own command, which the wrapper's command must carry unchanged"),
              ('forms/lessons/native_blast_masking_contracts/validate_original_bundle/the_sealed_record_of_an_attempt_is_accepted_only_against_the_plan_held_outside_it_and_every_absence_carries_its_failure.py',
               'the failure rows the receipt adds, as the sealed record holds them'))}
