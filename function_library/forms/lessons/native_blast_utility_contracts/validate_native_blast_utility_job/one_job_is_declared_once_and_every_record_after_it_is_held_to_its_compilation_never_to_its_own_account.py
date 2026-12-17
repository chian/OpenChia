LESSON = {'files': ('task.py',),
 'leads_to': (('forms/lessons/native_blast_contracts/compile_native_blast_job/the_command_is_compiled_from_the_job_and_a_request_must_equal_its_own_compilation.py',
               'step 2: how the command is compiled and the request checked, and the variations for each kind of '
               'program'),
              ('forms/lessons/native_blast_utility_contracts/validate_native_blast_utility_plan/the_plan_of_one_attempt_fixes_its_identity_directory_paths_environment_and_files_before_it_runs.py',
               "step 3 in full: the attempt's identity, paths, what they may not overlap and the environment the "
               'runner adds, in every form, the plan-file forms included'),
              ('forms/lessons/native_blast_masking_contracts/validate_original_bundle/the_sealed_record_of_an_attempt_is_accepted_only_against_the_plan_held_outside_it_and_every_absence_carries_its_failure.py',
               'step 5 in full'),
              ('forms/lessons/native_fluorescence_contracts/validate_fluorescence_native_capture/the_record_of_files_kept_from_a_run_answers_file_by_file_to_what_the_plan_says_the_run_should_leave.py',
               'step 7: the captured record'),
              ('forms/lessons/evolutionary_history_evidence_execution_contracts/canonical/one_canonical_text_names_a_value_binds_a_record_to_what_it_came_from_and_equality_is_exact_about_types.py',
               'the digest every step compares by')),
 'runs': 'python',
 'says': 'The job is the one fact. Every record made after it carries what the job compiles to, and every step that '
         'reads a record compiles the job again itself and compares, by equality or by a digest of the whole value; no '
         'step trusts the command, the paths or the environment an earlier record says it used. The path, with the '
         "file where each step is made (the utility family's names; the other families have the same steps under their "
         'own names, see seen_in):\n'
         '1. The job (validate_native_blast_utility_job) declares the run. It is pure: files are named, never opened.\n'
         '2. The request is the job beside its compiled command and environment, refused unless it equals its own '
         'recompilation (the lesson this one leads from). The record of an execution admits it by its key and only on '
         'its kind of resource.\n'
         '3. The plan reserves one attempt before anything runs (validate_native_blast_utility_plan). Its identity '
         'holds the digest of the request (requested_job_sha256) and an attempt id that is the digest of the operation '
         "key; it validates the request again and compiles the job again with the paths of that attempt's directory "
         '(realized_path_maps: inputs staged under names made from their keys, databases at their native paths). It '
         "refuses anything supplied (the executable, an input, a database file) that lies inside the attempt's "
         'directory, and carries an explicit allowance of memory and scratch; the standard database plan likewise '
         'refuses a staged path or output that would overlap an original file or a control file of the attempt. A plan '
         'is written once: a later call that finds it already there compares it with the request it is given and '
         'refuses a conflict, and where the evidence of an earlier reservation is missing a new one is refused as '
         'uncertain rather than started under a new identity (the two-sequence and HMMER preparation local '
         "reservations). A runner never starts again an attempt that is owned but not sealed: 'A killed producer can "
         "leave an unsealed attempt; that uncertainty never permits another invocation of the selected command' (the "
         'two-sequence driver).\n'
         "4. The runner validates the plan, checks the request's digest, compiles the job once more for the staged "
         "files and runs that command; the environment it runs with is the job's with the attempt's own temporary and "
         "cache folders over it (the database and standard database plans put the resource's environment under both). "
         'It seals one record of what it measured (bundle.json); the two-sequence driver, asked again for an attempt '
         'already sealed, checks it and returns the saved result.\n'
         '5. The sealed record is accepted only against what is held outside it: against the plan '
         '(validate_native_blast_utility_bundle(bundle, plan)), or against the original job and an attempt identity '
         'and plan digest passed in from outside (the database and standard database bundles). Its identity and '
         "request must equal the plan's, its operation, program and mode the job's, its realized command the "
         "compilation of the job with the plan's paths, and its environment the one the plan gives. A record that says "
         'another command ran is refused.\n'
         "6. Where the record also holds the settings a run used (HMMER preparation's 'operation', defaults included), "
         'recorded_operation_matches_compiled compares it with a new compile by the digest of canonical JSON, so the '
         'types must agree as well as the values: a record written in another process and read back must not pass with '
         'a seed written as 1.0 for 1, or a switch written as 1 for true.\n'
         '7. The records of the execution and of what was captured are held to the plan and the sealed record in turn: '
         "the execution records validate the plan and the sealed record and its saved digest, and count the attempt's "
         'files as outputs only when the process returned 0, the writer closed and the inventory is complete; the '
         'capture (validate_native_blast_utility_capture) takes measurements only from a sealed record that was '
         'validated; a fluorescence capture must name the digest of its plan and list exactly the files the plan '
         'promised.\n'
         '8. The readers that turn the result into records validate the saved request again and compute the request '
         "from the job afresh: the two-sequence reader requires the sealed record's program, mode and operand bindings "
         "to equal the job's; the database readers refuse a saved invocation whose request differs from the one the "
         'job gives.\n'
         'Where the program is started through a plan file (fluorescence, protein structure) the same tie is made '
         "through the plan: the plan's identity holds the digest of the request, the outputs it promises must equal "
         'those derived from the job, and the command actually run is compared with the driver command the plan gives '
         "(driver_argv, fluorescence_driver_argv; for fluorescence that is the request's command with the plan's real "
         "path in place of its file name); the protein bundle's driver command must be that one and its program's "
         "command the compilation of the job with the attempt's directory. Where a commission is compiled into a plan "
         'run by a driver (BLAST preparation), the plan is stored as an artifact, and a receipt that does not carry '
         "the digest of the staged plan's bytes is judged not usable.\n"
         'Why every step checks for itself: the run happens in another process or later, on a resource the Episode '
         "does not hold, and may be killed; a step that took the previous record's word would pass on whatever that "
         'record claimed. Recompiling needs nothing but the job and the paths (every function on the path is pure and '
         'reads no file; the producer alone measures files and writes what it measured into the sealed record), and a '
         'difference is refused under its own code, never corrected.\n'
         'When less is enough: a tool that runs the command, fetches its one report and grades it within the same unit '
         "(the pairwise comparison) keeps only the request's equality and the kind read from it; there is no attempt "
         'to reserve and no sealed record to check. The plan, the sealed record and the capture are for runs that '
         'outlive the go that asked for them.\n'
         "Fixed numbers: none on the path; each step's are in its own lesson.",
 'seen_in': (('forms/native_blast_utility_contracts.py',
              'steps 1 to 5 for the utility family: the job, the request, validate_native_blast_utility_plan (identity '
              'by digests, compile with realized_path_maps), validate_native_blast_utility_bundle (accepted only '
              'against the plan)'),
             ('forms/native_blast_utility_capture_contracts.py',
              'step 7: validate_native_blast_utility_capture takes measurements only from a validated sealed record, '
              'and an input or database row counts as original only where what was measured equals what was expected '
              'of it'),
             ('records/practical_execution_records.py',
              'steps 2 and 7: admits each request by its key and kind of resource; holds the saved evidence of a '
              'utility attempt to the plan and the sealed record'),
             ('records/native_blast_utility_materializations.py',
              "the utility preparation family's compile and path maps on the same path; this family adds list files "
              'and copies of databases to the job and the sealed record'),
             ('jobs/native_blast_vdb_utility_execution.py',
              'the VDB family adds an offline execution to the job and the sealed record; compile_vdb_offline_argv '
              "wraps a native command only if it equals the utility compile for the attempt's paths"),
             ('forms/sequence_homology_evidence_native_blast_standard_database_contracts.py',
              'the same path for a search of one prepared database: validate_standard_blast_database_plan compiles '
              "with the attempt's paths; validate_standard_blast_database_bundle takes the original job, the identity "
              'and the plan digest from outside and requires the realized command and the effective environment to '
              'equal a fresh compile'),
             ('forms/*_evidence_native_blast_standard_database_contracts.py',
              'the same code in the copies kept for other kinds of evidence'),
             ('forms/native_blast_database_contracts.py',
              'the same path for the database programs with two databases, alignment queries and checkpoints; the '
              'bundle checked against the original job and an identity from outside'),
             ('forms/native_blast_masking_contracts.py',
              "the same path for masking: the plan of an attempt compiles the job with that attempt's paths; the "
              'sealed record is checked by validate_original_bundle'),
             ('forms/native_blast_contracts.py',
              "the two-sequence request and its digest (native_blast_digest), which the plan's identity holds"),
             ('jobs/native_blast_local.py',
              "step 3 for the two-sequence form: the plan with the request's digest is written once, and a later call "
              'is compared with it'),
             ('tools/native_blast_driver.py',
              'step 4: compiles for the staged files, seals the manifest, never reruns an owned unsealed attempt, and '
              'checks a sealed one against a new compile'),
             ('acquisition/native_blast_acquisition.py',
              'the intake of a finished two-sequence run validates the request and its digest again and compares the '
              'realized command and environment'),
             ('readers/native_blast_hsp_views.py',
              "step 8: the sealed record's program, mode and operand bindings must equal the job's"),
             ('readers/*_native_blast_standard_database_metadata.py',
              "step 8: the saved invocation's request must equal the request computed from the job"),
             ('readers/*_native_blast_database_metadata.py', 'step 8 for the database programs'),
             ('forms/native_hmmer_preparation_contracts.py',
              'recorded_operation_matches_compiled: step 6, the recorded settings compared by the digest of canonical '
              'JSON'),
             ('jobs/native_hmmer_preparation_local.py',
              'step 3 for HMMER preparation: a reservation written once, a missing one refused as uncertain, an '
              'explicit memory and scratch policy'),
             ('tools/native_hmmer_preparation_driver.py',
              "step 4 and 6: compiles for the staged files and makes the working copies; the finished record's command "
              'and operation must equal a new compile'),
             ('acquisition/native_hmmer_preparation_acquisition.py',
              'the intake compiles a third time from the saved job and requires the command, the operation and the '
              'environment to equal it'),
             ('forms/native_fluorescence_contracts.py',
              'validate_fluorescence_run_plan, fluorescence_driver_argv and validate_fluorescence_native_capture: the '
              'tie made through the plan and its digest'),
             ('findings/evolutionary_history_evidence_terminal_scientific_evidence.py',
              'the executed command compared with the driver command of the plan, each value of the requested '
              "environment required in the executed one but the relocated temporary and cache values, and the plan's "
              "request with the assignment's"),
             ('forms/native_protein_structure_contracts.py',
              "the run plan's identity holds the request's digest; the bundle's command must be the job compiled with "
              'the attempt directory'),
             ('jobs/blast_preparation_run.py', 'the plan stored as an artifact and read back by its reference'),
             ('readers/blast_preparation_receipt.py',
              "a receipt that does not carry the digest of the staged plan's bytes is judged not usable "
              '(receipt_plan_conflict)'),
             ('tools/pairwise_blast_comparison.py',
              "the lighter case: the run, the fetch and the grading in one unit, held only by the request's equality; "
              "the grading checks the report's sequence lengths against the two operands the job named")),
 'shows': 'from copy import deepcopy\n'
          'from function_library.forms.sequence_homology_evidence_native_blast_standard_database_contracts import (\n'
          '    compile_standard_blast_database_argv, requested_job_from_standard_blast_database,\n'
          '    validate_standard_blast_database_requested_job)\n'
          '\n'
          "d = 'a' * 64\n"
          "src = {'source_ref': 'prep-1', 'pointer': ''}\n"
          "ident = {'namespace': 'ns', 'value': 'v1', 'version': None, 'release': None, 'scope': None,\n"
          "         'preparation_type': 'sequence_database', 'source': src}\n"
          "row = lambda path: {'path': path, 'sha256': d, 'size_bytes': 5}\n"
          "manifest = {'version': 'native_blast_standard_prepared_database_manifest', 'database_key': 'db1',\n"
          "  'kind': 'blast_protein_sequence', 'identity': ident, 'native_paths': ['/d/db'],\n"
          "  'files': [row('/d/db.phr'), row('/d/db.pin'), row('/d/db.psq')],\n"
          "  'preparation': {'method': 'makeblastdb', 'preparation_type': 'sequence_database',\n"
          "    'software': {'name': 'makeblastdb', 'version': None, 'executable_sha256': None}, 'argv': None,\n"
          "    'source': src, 'input_manifest': None, 'receipt': {**row('/d/receipt.json'), 'artifact_ref': None}},\n"
          "  'metadata_manifests': [], 'access': {'mode': 'prepared_local', 'offline_configuration': None},\n"
          "  'inventory_complete': True}\n"
          "stream = lambda key, role, path: {'output_key': key, 'role': role, 'path_kind': 'file', 'relative_path': "
          'path,\n'
          "  'format': 'text', 'fields': [], 'delimiter': None, 'required': True}\n"
          "job = {'version': 'native_blast_standard_database_job', 'program': 'blastp', 'mode': 'database',\n"
          "  'software': {'executable': '/usr/bin/blastp', 'sha256': d, 'engine_version': None}, 'environment': {},\n"
          "  'inputs': [{**row('/w/q.fasta'), 'input_key': 'q', 'role': 'query_sequence', 'format': 'fasta', "
          "'artifact_ref': None}],\n"
          "  'query': {'kind': 'sequence', 'input_key': 'q'},\n"
          "  'databases': [{'database_key': 'db1', 'role': 'target', 'kind': 'blast_protein_sequence', 'identity': "
          'ident,\n'
          "    'native_paths': ['/d/db'], 'manifest_file': {**row('/d/manifest.json'), 'artifact_ref': None}, "
          "'manifest': manifest}],\n"
          "  'options': ['-evalue', '0.001'],\n"
          "  'outputs': [stream('out', 'stdout', 'out.txt'), stream('err', 'stderr', 'err.txt'),\n"
          "    {'output_key': 'hits', 'role': 'primary_report', 'path_kind': 'file', 'relative_path': 'hits.tsv',\n"
          "     'format': 'tabular6', 'fields': ['qseqid', 'sseqid', 'evalue'], 'delimiter': None, 'required': "
          'True}],\n'
          "  'metadata_inputs': [], 'grading_parameters': {'sequence_database_model': None}}\n"
          '\n'
          '# the request: the command as declared, outputs relative\n'
          'request = requested_job_from_standard_blast_database(job)\n'
          'assert validate_standard_blast_database_requested_job(request) == request\n'
          "assert request['argv'][-1] == 'hits.tsv'\n"
          '\n'
          "# a later step compiles the same job again with one attempt's paths, and holds the record to that\n"
          "attempt = dict(input_paths={'q': '/a/in/q.fasta'}, database_paths={'db1': ['/d/db']}, "
          "output_directory='/a/out')\n"
          "expected = compile_standard_blast_database_argv(request['native_blast_standard_database'], **attempt)\n"
          "assert expected[-1] == '/a/out/hits.tsv' and expected[1:3] == ['-evalue', '0.001']\n"
          'recorded = deepcopy(expected)\n'
          "recorded[2] = '10'\n"
          'assert recorded != expected  # a sealed record saying this ran is refused, not corrected\n'
          '\n'
          'edited = deepcopy(request)\n'
          "edited['argv'][2] = '1'\n"
          'try:\n'
          '    validate_standard_blast_database_requested_job(edited)\n'
          'except ValueError as error:\n'
          "    assert str(error) == 'native_blast_standard_database_requested_job_compiler_mismatch'\n"
          'else:\n'
          "    raise SystemExit('an edited request was accepted')",
 'topic': 'One job is declared once, and the request, the plan of an attempt, the sealed record, the captured record '
          'and the reader of the result are each held to a fresh compilation of that job, never to their own account '
          'of it',
 'use_when': 'designing the records around one run of an outside program that happens in another process, later, on a '
             'cluster or after a restart, where every step that comes after must be able to prove for itself what ran, '
             'what it read and what it left, and a record that differs from the declaration must be refused rather '
             'than repaired',
 'with': ('requested_job_from_native_blast_utility',
          'validate_native_blast_utility_requested_job',
          'validate_native_blast_utility_plan',
          'validate_native_blast_utility_bundle',
          'compile_native_blast_utility_job',
          'realized_path_maps')}
