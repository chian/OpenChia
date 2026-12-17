LESSON = {'topic': 'Whether a command the model typed ran a named program, on its plan and on hash-pinned files, is '
          "proved by code from the executor's own copies of those files; the two copies differ in which "
          'programs they cover, in what a bad plan does to the selection, and in keeping the executed file',
 'use_when': "an Episode's model launches outside programs by typing ordinary terminal commands, and a "
             'requirement or credit depends on knowing that a named program ran on the plan it was '
             'commissioned with and on input files pinned by hash, so that what the model says can never be '
             'what establishes it; or keeping the exact bytes of a file a command ran on',
 'files': ('task.py', 'credit.py'),
 'with': ('terminal_artifact_paths',
          'finalize_scientific_command',
          'terminal_local_job_matches',
          'snapshot_bytes',
          'verified_snapshot_path',
          'terminal_plan_identity'),
 'says': 'The point. When the model types an ordinary terminal command, the fact that a named native program '
         'ran, on the plan it was commissioned with and on input files pinned by hash, is made by code from '
         "the executor's own copies of those files, never from what the model says and never from what the "
         'live paths hold later. Four functions do it in turn. terminal_artifact_paths chooses from the '
         'plan, before the command, which files the executor copies before and after it. '
         "scientific_command_proof binds, after the command, the command (from the executor's records of it) "
         'with the plan and the pinned files (from those copies). finalize_scientific_command writes the job '
         'fact from the proof alone, or records why no proof could be made and claims nothing. '
         'terminal_local_job_matches checks the fact again later from the recorded outcome alone. The proof '
         "is custody only, in the module's own words: it does not choose a command, run a program or "
         "calculate credit, and every scientific output must still be read by its own program's unchanged "
         'reader. It says what ran, not whether what came out is right.\n'
         '\n'
         "The circumstance. The model chooses the command; code decides whether it counts as the program's "
         'run. A command that is not the direct invocation of a covered program is an ordinary action (a '
         'preparation step, a shell command): it supplies no copies and no job fact, and nothing refuses it. '
         "A program is covered when its name is a key of the module's table of programs and is the only such "
         "key in the assignment's requested job, the assignment is local, the command is aimed at the "
         "resource, and the command's last argument (made absolute against the working directory) is a file "
         "with the program's plan file name; such a path that holds '..' raises instead of being passed "
         'over. A program submitted to a cluster is the other circumstance: the command run there is a '
         "submission whose arguments are not the program's, so its job is tied to the assignment by the "
         "captured script and the scheduler's event (terminal_job_matches in "
         'records/practical_execution_records.py); here a cluster assignment that carries a scientific '
         'manifest only has that one file copied, as both input and output.\n'
         '\n'
         '1. Before the command: what is copied is chosen from the plan. terminal_artifact_paths(assignment, '
         "arguments) returns {'inputs': [...], 'outputs': [...]}. For a valid plan the inputs are the plan "
         "file, every pinned file operand of the requested job, and, when the plan's identity is of the "
         'current kind, the preparation intent file that identity names. The outputs are the plan file '
         "again; the owner, started, environment and solve-entered files, each only if the program's "
         'contract defines the name (OWNER_FILENAME, STARTED_FILENAME, ENVIRONMENT_FILENAME, '
         'SOLVE_ENTERED_FILENAME); one path in the attempt directory for each output row with a '
         "relative_path (the plan's outputs, or else those of the requested job); and the contract's "
         'BUNDLE_FILENAME if it has one. Repeats are dropped and the order kept. The list is what the plan '
         'promises, never what the command happened to leave, because it is exactly what the proof later '
         'compares.\n'
         '\n'
         '2. The executor copies each listed file and records of each copy whether it was available, whether '
         'the source stayed the same while it was read, where the copy is, its size and its SHA-256. A copy '
         'is read back only through that record: snapshot_bytes returns the bytes of a small copy (the plan, '
         'an intent file) and holds it whole in memory; verified_snapshot_path hashes a copy that may be '
         'large in blocks and returns its path. Both refuse a copy that was not available, was not stable '
         'while read, or whose length or SHA-256 is not the recorded one (ValueError '
         "'terminal_scientific_custody_mismatch').\n"
         '\n'
         '3. After the command: scientific_command_proof(assignment, arguments, outcome) returns None for a '
         'command that is not a covered invocation, and otherwise either the proof or a raise at the first '
         'link that fails: there is no half proof. The links: the command facts agree with the arguments '
         "(argument list, environment, working directory, target, the command's digest, its execution id "
         "equal to the executor's intent path, one whole-number return code in both records); the plan's "
         "copy taken before equals its copy taken after and passes the program's own plan validator; plan "
         "and attempt directory lie inside the assignment's workspace; the plan holds the assignment's "
         'requested job, names the digest of the assignment and sits beside its execution file; the command, '
         "with its last argument set to the plan's path, equals the argument list the program's contract "
         "derives from the plan, so the plan and not the model's typing fixes what ran; every environment "
         'variable the job asked for was passed as asked, except TMPDIR, TMP, TEMP, XDG_CACHE_HOME and '
         'PIP_CACHE_DIR, the temporary and cache places a run points into its own attempt folder (both '
         "contracts set them so: fluorescence_environment and realized_environment); the executor's intent "
         'file of the command, read at its path and not from a copy, holds the same assignment and '
         "arguments, and the plan's identity names the same run and Episode as that file, the assignment's "
         'resource and the digest of its requested job; for an identity of the current kind, the preparation '
         "file's copy agrees on assignment, run, Episode and operation key; every pinned operand is among "
         'the copies taken before, hashes to its pin, and has its pinned size where a size was given. The '
         "proof returns its version, the program's name and deep copies of the plan, the plan's copy, the "
         'executed command, the command fact and the lists of copies, so a later check needs nothing but the '
         'record.\n'
         '\n'
         '4. The job fact is written by code. finalize_scientific_command(assignment, arguments, outcome) '
         'returns the outcome itself for an assignment that is not local or a command that is not a covered '
         'invocation. Otherwise it works on a copy: if the proof raises anything, the copy gets under '
         "native_outcome a scientific_custody_failure (code 'terminal_scientific_custody_unavailable', the "
         "exception's type and message) and no job fact, and nothing is raised, so a failed proof is "
         'reported in the outcome and does not stop the run. If the proof is made, the copy gets the proof '
         'under native_outcome and a requested_job fact built from the proof only: argument list, '
         "environment, return code, execution id, the digest of the requested job, resource kind 'local', "
         "status 'completed' for return code 0 and 'failed' otherwise, the paths of the output copies that "
         "were available, and a handoff naming the execution id with 'exec_command' to monitor and to "
         "collect. A program that failed still has a proof and a fact with status 'failed'.\n"
         '\n'
         '5. A second, cheaper check. terminal_local_job_matches(assignment, outcome) reopens no file: it '
         'confirms from the outcome that the proof is of the program the assignment names and of this '
         "version, that its command records and its lists of copies are the outcome's, that the plan it "
         'carries still passes the validator and names this assignment, that the argument list derived from '
         'that plan equals the one run, and that the job fact equals, field for field, the one step 4 '
         'builds. It answers True or False; a ValueError, TypeError, KeyError or AttributeError is a False, '
         'any other error is not caught. records/practical_execution_records.py calls it for a local '
         "assignment from terminal_job_matches, where the requirements on a job's handoff and on its outputs "
         "are judged; a requirement on outputs also asks that its paths be among the fact's output_paths, so "
         'only an output whose copy was available can satisfy it.\n'
         '\n'
         'Recognising the attempt. terminal_plan_identity(identity, attempt_directory=...) checks names and '
         "places only and opens nothing: it is True when the identity's execution id is an absolute path, "
         "with no '..', of the form .../.episode-execution/<digest of the run and Episode "
         'ids>/commands/<digest of the operation key>/intent.json, and the attempt directory lies strictly '
         "inside that command's folder. So an identity passes only where the ids it names would put it. The "
         'forms use it: the fluorescence plan requires an identity of this kind; the protein structure plan '
         'accepts it or an older kind (native.json under .episode-operations), and only the current kind '
         "carries the assignment's digest. Only for this kind is the preparation file copied and compared. A "
         'plan of the older kind is never proved, since the proof requires its identity to name the '
         "assignment's digest: the evolutionary history copy selects no copies for it, and the finalize step "
         'records a custody failure.\n'
         '\n'
         "Which inputs get pinned. The walk over the requested job finds a mapping with an absolute 'path' "
         "and a 'sha256' beside it, or an absolute 'path' with a 'file' or 'source.file' descriptor holding "
         "a 'sha256'; it compares the size when the descriptor gives 'size_bytes' or 'size'. The "
         "fluorescence job's event inputs (path and source.file), support inputs and report inputs (path and "
         "file) are reached. The protein structure job's input rows keep their identity under "
         "'file_identity', which the walk does not look in, so none of its inputs is pinned by the proof; "
         'their staged copies are among the outputs its manifest_files lists, and outputs are copied, not '
         'compared with any pin. A contract that wants its inputs pinned names each in one of the shapes the '
         'walk finds.\n'
         '\n'
         "Covering another program means giving the table the program's contract: the plan validator and the "
         'plan file name (the table of programs), the function that derives the argument list from a plan '
         '(the table of argument functions), and a way to load the contract module; the file-name constants '
         'above are optional and each used only if present.\n'
         '\n'
         'The variation: what the two copies adjust.\n'
         '- findings/evolutionary_history_evidence_terminal_scientific_evidence.py (this file) covers two '
         'programs, native fluorescence and native protein structure, whose contracts are in forms/; it '
         'loads each contract by its full name in the library (a third table). Its selection catches any '
         'failure of a selected plan (missing, malformed, not matching the assignment) and supplies two '
         'empty lists, so the command still runs as an ordinary action and the failure stays in the '
         "command's own outcome; its docstring: selecting copies never makes a plan accepted scientific "
         "evidence. For protein structure it takes the output rows from the contract's manifest_files "
         "(staged inputs, two control files, outputs) instead of the plan's outputs.\n"
         '- findings/sequence_homology_evidence_terminal_scientific_evidence.py has both tables empty, so no '
         'command is ever a covered invocation: the selection gives two empty lists for every command (or '
         'the manifest of a cluster assignment), the proof is None, the finalize step returns every outcome '
         'unchanged, and terminal_local_job_matches answers False for every outcome. '
         'records/practical_execution_records.py imports the check from this copy, so in the library as it '
         'stands a requirement that needs a local native job is judged not satisfied. It loads a contract by '
         'a name relative to its own package, so an entry added there finds its contract only if a module of '
         'that name is in findings/ (the native contracts are in forms/): covering a program in this copy '
         "takes the entry and a loader that reaches the contract, as the other copy's full names do. A "
         "selected plan that fails validation raises out of its selection (its docstring: 'A selected plan "
         "that fails validation raises'); the selection is asked for before the command runs, since its "
         'files are copied before it, so the error reaches whatever asked for the selection before the '
         'command runs, instead of an empty selection under which the command runs uncovered. It has no '
         "manifest_files case. The proof names the plan's identity original_context instead of owner and "
         'takes digest from its own forms module (the same function); nothing else in the shared functions '
         'differs.\n'
         '- The sequence copy adds the keeping of an executed file. captured_terminal_file(store, snapshot, '
         "format) verifies the executor's copy (verified_snapshot_path), has the store keep the copy's "
         'content (the store files it under its SHA-256), requires that the reference the store gives back '
         "is 'artifact_' followed by the recorded hash, and returns terminal_file_identity(snapshot, "
         "format): artifact_ref, sha256, size_bytes and the caller's format, made from the record without "
         'reading the file, and only for a copy that was available and stable. The reference is a function '
         'of the content, so two copies of the same bytes get the same one. What is kept is the bytes that '
         "ran, never a later version at the live path, and the equality of the store's name with the "
         'recorded hash is what shows they are the same bytes. Use terminal_file_identity only after the '
         'copy has been verified, as captured_terminal_file does. is_terminal_target(target) is the looser '
         'test of a target: local, with an execution id that is an intent.json somewhere under '
         '.episode-execution; it recognises a command target, while terminal_plan_identity confirms an '
         'identity belongs to its attempt. Nothing in the library calls these three.\n'
         'A designer wants the empty selection when a command naming a program with a bad plan should still '
         'run and be reported by its own outcome, and the raising selection when such a command should meet '
         'an error before it runs; wants the keeping of the executed file when a file a command ran on is to '
         'become a record that later changes on disk cannot alter.\n'
         '\n'
         'Fixed numbers. The block of one mebibyte in verified_snapshot_path is a practical size for hashing '
         'a large file in pieces. The five relocated variable names are the temporary and cache places a run '
         "points into its own folder. Status 'completed' exactly when the return code is 0 is the ordinary "
         'meaning of a return code. No decision of an Episode turns on any of these.',
 'shows': 'from function_library.findings.evolutionary_history_evidence_terminal_scientific_evidence import '
          '(\n'
          '    scientific_command_proof, terminal_artifact_paths, finalize_scientific_command, '
          'snapshot_bytes,\n'
          '    verified_snapshot_path, terminal_plan_identity, terminal_local_job_matches)\n'
          'from function_library.findings.sequence_homology_evidence_terminal_scientific_evidence import '
          'terminal_file_identity\n'
          'import hashlib, tempfile, pathlib\n'
          "local = {'requested_job': {}, 'resource_kind': 'local'}\n"
          "assert scientific_command_proof(local, {'cmd': ['ls']}, {}) is None\n"
          "assert terminal_artifact_paths(local, {'cmd': ['ls']}) == {'inputs': [], 'outputs': []}\n"
          "outcome = {'facts': {}}\n"
          "assert finalize_scientific_command(local, {'cmd': ['ls']}, outcome) is outcome\n"
          'assert terminal_local_job_matches(local, outcome) is False\n'
          "assert terminal_plan_identity({'execution_id': '/elsewhere/intent.json'}, "
          "attempt_directory='/w/a') is False\n"
          "path = pathlib.Path(tempfile.mkdtemp()) / 'copy'\n"
          "path.write_bytes(b'plan')\n"
          "record = {'available': True, 'source_stable_during_read': True, 'captured_path': str(path),\n"
          "          'size_bytes': 4, 'sha256': hashlib.sha256(b'plan').hexdigest()}\n"
          "assert snapshot_bytes(record) == b'plan' and verified_snapshot_path(record) == path\n"
          'try:\n'
          "    snapshot_bytes({**record, 'size_bytes': 5})\n"
          'except ValueError:\n'
          '    pass\n'
          'else:\n'
          '    raise AssertionError\n'
          "assert terminal_file_identity(record, 'json')['artifact_ref'] == 'artifact_' + record['sha256']",
 'runs': 'python',
 'seen_in': (('findings/evolutionary_history_evidence_terminal_scientific_evidence.py',
              'the copy with the table filled: _PROFILES and _DRIVER_ARGUMENTS name the two programs, '
              '_PROFILE_OWNERS loads their contracts from forms/ by full name; terminal_artifact_paths '
              "catches a failing plan and gives two empty lists, and takes protein structure's files from "
              'manifest_files; scientific_command_proof, finalize_scientific_command and '
              'terminal_local_job_matches are the steps of the path'),
             ('findings/sequence_homology_evidence_terminal_scientific_evidence.py',
              'the same functions with both tables empty, so nothing is ever covered; contracts loaded '
              'relative to its own package; a failing plan raises out of terminal_artifact_paths; no '
              'manifest_files case; and the three it adds: captured_terminal_file and '
              'terminal_file_identity, which keep an executed file by the hash of its copy, and '
              'is_terminal_target, the looser test of a command target'),
             ('forms/native_fluorescence_contracts.py',
              "one covered program's contract: RUN_PLAN_FILENAME, validate_fluorescence_run_plan (requires "
              'an identity of the current kind), fluorescence_driver_argv, OWNER_FILENAME, STARTED_FILENAME; '
              'fluorescence_environment points the five temporary and cache variables into the attempt '
              'folder; its inputs carry path with source.file or file, which the walk pins'),
             ('forms/native_protein_structure_contracts.py',
              "the other covered program's contract: RUN_PLAN_FILENAME, validate_protein_structure_run_plan "
              '(either kind of identity), driver_argv, manifest_files, BUNDLE_FILENAME, OWNER_FILENAME, '
              'STARTED_FILENAME; realized_environment relocates the five variables; its inputs keep their '
              'identity under file_identity, which the walk does not pin'),
             ('records/practical_execution_records.py',
              'terminal_job_matches: a local assignment is sent to terminal_local_job_matches of the '
              'sequence copy; a cluster assignment is judged by its script and scheduler event instead')),
 'leads_to': (('records/lessons/practical_execution_records/assess_validations/a_commissioned_job_is_judged_by_code_from_what_each_action_left_against_the_facts_its_assignment_names.py',
               'how the job fact written here is judged against the requirements an assignment was '
               'commissioned with, and the other tie, for a job submitted to a cluster, made from its script '
               "and the scheduler's event"),
              ('forms/lessons/native_blast_utility_contracts/validate_native_blast_utility_plan/the_plan_of_one_attempt_fixes_its_identity_directory_paths_environment_and_files_before_it_runs.py',
               "what a program's plan must fix before it runs, and the names its form module gives the "
               'executor so that a command can be proved to have run that plan'),
              ('forms/lessons/native_blast_contracts/compile_native_blast_job/the_command_is_compiled_from_the_job_and_a_request_must_equal_its_own_compilation.py',
               'why the command is compared with what one function builds from the declared job, and how '
               'that compilation is made for each kind of outside program'),
              ('jobs/lessons/native_blast_local/prepare_local_blast/run_an_outside_program_at_most_once_record_before_seal_after_and_never_rerun_what_is_uncertain.py',
               'the other way to run an outside program: a dedicated tool reserves the attempt, records '
               'before and seals after, so nothing has to be proved from a command the model typed'))}
