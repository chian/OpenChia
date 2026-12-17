LESSON = {'files': ('task.py',),
 'runs': 'python',
 'says': 'When a step hands work to an outside program in an attempt directory of its own, what the attempt '
         'did is sealed in one closed record (the bundle): the command that ran, its environment, a '
         'measurement (size and sha256 together) of each file that went in and came out, the process facts, '
         'and a list of failures. The record is accepted only when it agrees with two things. With what is '
         "held outside it: the plan or the job, from which the check computes again the identity's digests, "
         "the command and the environment and requires the record's to be equal, so a record never proves "
         'itself. And with itself: every promised file has its row, present with its measurement or absent '
         'with none; every absence, every measurement that disagrees with the job and every nonzero return '
         'code is named by a failure from a closed list; and every failure is backed by the measurements and '
         'process facts that make it true. A record that claims more than it holds, or reports a failure '
         'with nothing behind it, is refused with one code; otherwise a detached copy comes back.\n'
         "The check is pure: it opens no file and runs nothing (the plan checks it calls say so: 'Pure "
         "validation; current filesystem qualification belongs to the adapter', 'never inspect native "
         "paths'). Whether a digest is true was settled by the step that measured the bytes; this one "
         'settles that the record is complete and consistent with its plan and with the files the job '
         'declared. It judges nothing of what the outputs say: the search records mark every artifact '
         "content_assessment 'not_parsed' (their docstring: 'A valid record proves no deployment'), and the "
         "utility module's completeness word says of captured bytes that they 'say nothing about native "
         "success, database validity or selection coverage'. The same function is the one authority for the "
         "code that writes the record and for every code that reads it later (masking: 'One pure authority "
         "for the producer and retained-result consumers'; utility: 'One pure authority for original "
         "producer facts and saved-byte consumers'), and each reader that holds it runs it again and decides "
         'what a refusal means for itself: the iteration records keep the refusal as the issue '
         'bundle_contract_rejected and mark the evidence incompatible; the convergence binding reports '
         'binding_invalid when a saved binding is loaded; the standard search readers refuse before reading '
         "anything ('inconsistent custody contracts raise stable ValueErrors before any scientific "
         "interpretation'); the execution records take a saved utility record only with its plan and require "
         "the saved digest to be the record's. The database search's metadata reader does not run the check: "
         "it only requires the record's request to equal the one compiled again from the job. Masking, "
         'protein and the fluorescence result have no reader inside the library.\n'
         'What is held outside, two ways. (a) The plan is handed to the check: '
         'validate_original_bundle(bundle, plan) for masking, validate_native_blast_utility_bundle(value, '
         'original_plan), validate_protein_structure_bundle(value, plan=...). The plan is validated first; '
         "then the record's identity and request must have the plan's digests (protein: be equal), its "
         "operation and bindings the job's, its software the job's executable, expected digest and declared "
         'version. (b) The plan travels inside the record (validate_native_blast_database_bundle and '
         'validate_standard_blast_database_bundle): the check takes the original job and an envelope '
         '{identity with execution_id set, attempt_directory, plan_sha256} given apart from the record. The '
         "digest of the plan inside must equal plan_sha256, the plan's identity must be the envelope's with "
         'execution_id null, and the request in record and plan must equal the request compiled again from '
         'the original job. The readers state the rule: the identity is supplied by the authenticated '
         "request and 'is never recovered from the bundle's own ownership claims'. The check is a "
         "qualification, not an authentication ('Qualify a sealed record against an independently "
         "authenticated plan hash'): it ties the record to the plan hash, which the reader must have "
         'obtained by a route it trusts. A designer takes (b) when the record is kept together with its plan '
         'and the reader holds only the job and the hash of the plan it commissioned, and (a) when the '
         'reader holds the plan itself. In both the identity ties its parts by digests: attempt_id is the '
         'digest of the operation_key and requested_job_sha256 the digest of the request (the search records '
         'add submission_token, the digest of run, Episode, assignment and operation key). Then the command '
         "is compiled again from the job with the plan's paths and must equal realized_argv (protein: the "
         'driver command started from the plan file must equal driver_argv(plan), and the calculation '
         'command, when there is one, the job compiled in the attempt directory), and the environment must '
         "equal the one the attempt owns: the job's, with TMPDIR, TMP and TEMP under the attempt's tmp and "
         "XDG_CACHE_HOME under its cache (the search records put the plan's resource environment first and "
         'add PYTHONDONTWRITEBYTECODE=1; protein adds that and PIP_CACHE_DIR; a VDB utility job adds PWD). A '
         'record cannot say that another command ran.\n'
         'What the record must say of itself. In masking, utility and protein every promised file is a row '
         "in the job's order, with the job's role, format and path; the search records keep one row per "
         'declared output and per database by its key, and a capture row per input. An absence is a row with '
         'no measurement and a failure that names it: masking needs missing_output or invalid_output for '
         'that role, utility the same for that path (a row has no measurement exactly when one of them names '
         "it), protein some failure whose artifact_role is the row's role; a file is never dropped for being "
         'missing (in the search records a missing input has no capture row, and input_missing names it '
         "instead). A failure's code comes from a closed list. In masking and utility the code fixes the "
         'stage, which the caller does not choose (FAILURE_STAGES, written through producer_failure); the '
         "search records have no stage, and the code's kind (input_, database_, output_) decides which key "
         'it carries. In these three a failure names only the thing of its kind (an input, a database, an '
         'output) and nothing else; utility, the search records and the fluorescence result also refuse a '
         'failure that appears twice. The other direction is held as firmly in the three: a nonzero return '
         'code needs its failure and that failure needs a nonzero code; a program digest not observed, or '
         'another one, needs its software failure; a missing or invalid output failure against a present '
         'output is refused (the search records refuse only required_output_missing so; their other output '
         'failures, such as output_unreadable, may stand beside a present file). The search records also '
         "give a failure the process's return code exactly when it concerns an output or is "
         'native_nonzero_exit. The utility record does not refuse database_changed or database_unavailable '
         'that its measurements do not show. The protein record and the fluorescence result do not hold this '
         "direction: a failure there is checked for its form and, in protein, for naming an absent file's "
         'role, and it only stands against a claim of completion. Times carry a zone and the end is not '
         'before the start (utility: UTC; the search records: finish no later than the seal).\n'
         'The start line. Failures of setup belong before the process starts. A measurement before launch '
         'that disagrees with the job (the executable, an input, a database file) is allowed only with the '
         'failure that names it and only in a record whose process never started, and a record that ran '
         'cannot also say its setup was not in order. The search records mark the line with process.started '
         '(a started process has a return code, times and elapsed seconds; an unstarted one has none, and '
         'needs a failure other than a missing output or a nonzero exit). The utility record marks it with '
         'started, and a process that did not start must name why (a failure of software, inputs, databases '
         'or materializations, command_unavailable, execution_scratch_limit or an offline code). Masking '
         'marks it with the return code: a return code beside a software, inputs or preflight failure is '
         'refused, and a missing one needs such a failure, command_unavailable or execution_scratch_limit. '
         'Protein draws no such line (its only mark of a start is that a run with no calculation command has '
         'no return code): a present input whose digest is not the commissioned one is refused outright '
         '(input_digest_mismatch), and a run with no calculation command or no return code must carry some '
         'failure.\n'
         'How often a file is measured. Masking and utility inputs carry expected, staged and final '
         'measurements: staged unlike final needs immutable_input_changed, staged with no final needs '
         'input_final_unavailable, so an input that changed during the run shows apart from one that never '
         'matched. Utility database files carry expected, before and final, with database_changed and '
         "database_unavailable. The search records keep one check per file of a database's inventory, with a "
         'status (verified, missing, mismatch, unreadable, not_checked) that must agree with the measurement '
         'and a checked_at no later than the start (or the seal), and a started process needs every file '
         'verified; the manifest, receipt, metadata and sidecar files are artifacts whose bytes are compared '
         "with the job's identities. Protein measures each file once. A designer who must show that a file "
         'did not change while the program ran takes a second measurement after it, as masking and utility '
         'do.\n'
         'Outputs whose names the program decides. The utility record lists the declared streams (stdout, '
         "stderr) first, in the job's order, then the members of a declared database family: each the prefix "
         'and a dot, numbered 0, 1, 2, sorted by path, .njs and .pjs members as metadata and the rest as '
         'database files. A family with no member needs a failure for its path; inventory_complete is true '
         'exactly when no output_inventory_incomplete is recorded, and then every member has a digest. The '
         'search records keep one output_manifest row per declared output with a presence (present, missing '
         'for a file, not_emitted for a prefix family, unknown) and an inventory flag: missing and '
         'not_emitted need a complete inventory, unknown or an incomplete inventory needs an output_ '
         'failure, and a required output with no artifact after a started process that returned 0 needs '
         'required_output_missing. There every artifact has exactly one owner (an input, a database or an '
         'output), paths do not overlap, no artifact is a control file, and an artifact no row refers to is '
         'refused.\n'
         'A claim of completion is accepted only when what is present backs it. Utility: each output row '
         'carries the word native_blast_utility_output_completeness gives, unknown unless the file was '
         'measured and the writer closed, then complete when the return code is 0 and partial when not; a '
         'record whose output_completeness_basis is captured_bytes (preparation and VDB records always carry '
         'it, a standard record may) calls a measured output of a closed writer complete whatever the return '
         'code, and a nonzero return code is still named by its nonzero_returncode failure. The process '
         'facts agree with it: a return code needs a started process and a closed writer, a started process '
         'with a closed writer needs a return code, the writer is closed exactly when finished_at is set, '
         'and the inventory is complete only when the writer closed. The execution records count a file as '
         'an output only from a started, closed, failure-free record with return code 0 and a complete '
         'inventory, and only a row that is complete and has a digest. Protein: native_status is complete '
         'only with return code 0, every file present and no failure; partial or failed needs a failure. The '
         'search records carry no such word: the standard readers derive producer_complete as a started '
         'process with return code 0 and no failure. Masking carries none; a create_counts run with return '
         'code 0 and no failure must hold the statistics binding generated from its own identity.\n'
         'The lightest form: the result of the calculation step that reads a capture (the result check of '
         'fluorescence_result_contracts.py). It is handed no plan and recomputes no command: plan_sha256 is '
         "checked only to be 64 hex characters, and the tie to the original plan is the capture's, which "
         'validate_fluorescence_native_capture holds to the digest of that plan. It keeps the declaration: '
         'five outputs in a fixed order under fixed names (sheet, calculations, projection, context, '
         'diagnostics), each present with its hash and size or absent with neither. An absent output needs '
         'no failure here; instead the outputs must agree with each other (the projection only with the '
         'sheet and the calculations, the context only with the projection and when the selector asked for '
         'context fields) and the diagnostics are always present, so a run that failed still says in a file '
         'how it failed. analysis_complete may be true only when the sheet, calculations and projection are '
         'present, the context too if asked for, the run was bound to the native files (or was a '
         "recalculation of a saved sheet) and there are no failures. A native result's outcome is complete, "
         'partial or unavailable, and events were acquired exactly when it is complete or partial; a '
         'recalculation has no binding, no events, the outcome not_applicable and the saved sheet as its '
         'only input. There is no single status word: the claim is checked against the declared files, so a '
         'result cannot claim completion with an output missing.\n'
         'Near-copies. The database search and standard search checks are the same code for two groups of '
         'programs: the first (psiblast, deltablast, rpsblast, rpstblastn and two VDB searches) adds an '
         'alignment query, checkpoint outputs, and the master record ordinal and its ignore flag among the '
         "associations that must equal the job's; the second serves blastn, blastp, blastx, tblastn and "
         'tblastx, and its file is copied for gene context and evolutionary history evidence, differing only '
         'in the reader it imports. The utility record is widened for preparation jobs (their '
         'materializations and outputs are checked by validate_preparation_bundle_tail) and for VDB jobs '
         "(the offline receipt is validated, and the record's started flag, return code and offline failures "
         'must equal what it confirms). A code of the offline execution is allowed only in a VDB record, a '
         'materializations failure only in a preparation record, and original_input_changed only in one of '
         'the two; it is the one input failure a started process may carry.\n'
         'Circumstance. Use this where a step commits work to an outside program it does not watch and a '
         'later step takes what came back further: the record is the evidence, read later by code that did '
         'not see the run, which must be able to tell a complete run from a partial or failed one, a file '
         'never made from one not kept, and the planned run from another. The check refuses; it repairs '
         'nothing and keeps the record as written.\n'
         'Fixed numbers. None is a threshold. The failure codes, statuses, presences and completeness words '
         "are the form's closed vocabulary; a digest is 64 hex characters; the control names and environment "
         "variables belong to the attempt's own directory. The utility plan check that runs first requires a "
         "VDB job's policy to be the selected local allocation (the environment's memory bound and 4 GiB of "
         'scratch): a setting of where that job runs, not a decision an Episode makes from the record.',
 'seen_in': (('forms/native_blast_masking_contracts.py',
              'validate_original_bundle: the plainest form. The plan is handed in; identity and request are '
              'compared by digest; inputs carry staged and final measurements; producer_failure takes its '
              'stage from FAILURE_STAGES; the start is marked by the return code; preflight rows go only '
              'with invalid_fasta; a successful create_counts run must carry its own generated statistics '
              'binding'),
             ('forms/native_blast_utility_contracts.py',
              'validate_native_blast_utility_bundle with producer_failure, measurement_pair and '
              'native_blast_utility_output_completeness: the plan handed in; started, writer_closed and '
              'inventory_complete flags that must agree; database files measured before and after; the '
              'declared streams then the family members in path order; a completeness word per output; '
              'widened for preparation and VDB jobs'),
             ('forms/native_blast_database_contracts.py',
              'validate_native_blast_database_bundle: the plan inside the record, held to an envelope of '
              'identity, directory and plan hash given apart from it and to the job compiled again; per-file '
              'database checks with a status before launch; output presence and inventory; one owner per '
              'artifact; content_assessment not_parsed; adds alignment query, checkpoints and master record '
              'associations'),
             ('forms/sequence_homology_evidence_native_blast_standard_database_contracts.py',
              'validate_standard_blast_database_bundle: the same code as the database search check for five '
              'other programs, without the alignment associations'),
             ('forms/*_evidence_native_blast_standard_database_contracts.py',
              'the copies of the standard search contracts for gene context and evolutionary history '
              'evidence; only the imported reader differs'),
             ('forms/native_protein_structure_contracts.py',
              'validate_protein_structure_bundle: one row for each file of manifest_files(job), controls '
              'included, present or absent with a failure naming its role; the environment '
              'realized_environment gives; two commands (the driver from the plan file, and the calculation '
              'command or none); native_status tied to the failures; a measured duration that says its '
              'source; a wrong input digest refused outright'),
             ('forms/fluorescence_result_contracts.py',
              'the check of a fluorescence result: the lightest form, for the calculation step that reads a '
              'capture; no plan and no command, five declared outputs whose presence must agree with each '
              'other and back analysis_complete'),
             ('forms/native_fluorescence_contracts.py',
              'validate_fluorescence_native_capture: where the fluorescence run is held to the digest of its '
              'plan, which the result above does not repeat'),
             ('readers/*_native_blast_standard_database_metadata.py',
              'prepare_standard_blast_database_inputs: the identity comes from the authenticated request, '
              'never from the record; the check runs before anything is read; producer_complete is derived '
              'from the checked record'),
             ('readers/*_native_blast_database_metadata.py',
              "prepare_native_blast_database_inputs: the database search's reader does not run the check; it "
              "requires the record's request to equal the one compiled again from the job, and derives "
              'producer_complete as sealed, started, return code 0 and no failure'),
             ('records/*_blast_native_iteration_records.py',
              'a refusal of the database search check is kept as the issue bundle_contract_rejected and the '
              'evidence marked incompatible'),
             ('calculations/*_native_blast_database_convergence.py',
              'the check runs when a binding is made and again when a saved one is loaded, a refusal there '
              'reported as binding_invalid'),
             ('records/practical_execution_records.py',
              '_validate_utility_validation holds a saved utility record to its plan and digest; '
              '_utility_completed_outputs counts only complete rows with a digest of a started, closed, '
              'failure-free record with return code 0 and a complete inventory'),
             ('forms/native_blast_utility_capture_contracts.py',
              'the capture of kept files validates the utility record it holds against its plan with this '
              'check'),
             ('records/native_blast_utility_materializations.py',
              "validate_preparation_bundle_tail: the outputs and materializations of a preparation job's "
              'record'),
             ('jobs/native_blast_vdb_utility_execution.py',
              'validate_vdb_offline_receipt and vdb_offline_native_outcome: the receipt a VDB utility record '
              'must repeat')),
 'shows': 'from copy import deepcopy\n'
          'from pathlib import PurePosixPath\n'
          'from function_library.forms import native_blast_masking_contracts as c\n'
          "d = 'a' * 64\n"
          "op = {'version': 'sequence_masking_operation', 'program': 'dustmasker', 'mode': 'mask', "
          "'engine_version': None,\n"
          "      'input_format': 'fasta', 'output_format': 'interval', 'masking_style': 'interval', "
          "'parse_seqids': False,\n"
          "      'requested_parameters': {'window': 64, 'level': None, 'linker': None}}\n"
          "job = {'version': c.JOB_VERSION, 'operation': op,\n"
          "       'software': {'executable': '/usr/bin/dustmasker', 'sha256': d, 'engine_version': None}, "
          "'environment': {},\n"
          "       'operands': [{'role': 'sequences', 'ordinal': 0, 'path': '/w/in.fa', 'format': 'fasta', "
          "'sha256': d,\n"
          "                     'size_bytes': 10, 'artifact_ref': None}],\n"
          "       'operand_bindings': [], 'statistics_binding': None,\n"
          "       'outputs': [{'role': 'mask', 'format': 'interval', 'relative_path': 'mask.int'},\n"
          "                   {'role': 'stdout', 'format': 'text', 'relative_path': 'out.txt'},\n"
          "                   {'role': 'stderr', 'format': 'text', 'relative_path': 'err.txt'}]}\n"
          'request = c.requested_job_from_native_blast_masking(job)\n'
          "identity = {'run_id': 'r1', 'episode_id': 'e1', 'resource_id': 'res', 'execution_id': "
          "'/x/native.json',\n"
          "            'attempt_id': c.native_blast_digest('op1'), 'operation_key': 'op1',\n"
          "            'requested_job_sha256': c.native_blast_digest(request)}\n"
          "plan = {'version': c.PLAN_VERSION, 'identity': identity, 'requested_job': request,\n"
          "        'attempt_directory': '/x/' + c.ATTEMPT_NAME, 'policy': {'memory_bytes': 1000, "
          "'scratch_bytes': 1000}}\n"
          "P = PurePosixPath(plan['attempt_directory'])\n"
          "operand = job['operands'][0]\n"
          "bundle = {'version': c.BUNDLE_VERSION, 'identity': identity, 'requested_job': request, "
          "'operation': op,\n"
          "    'software': {'executable': '/usr/bin/dustmasker', 'expected_sha256': d, 'actual_sha256': d, "
          "'declared_engine_version': None},\n"
          "    'realized_argv': c.compile_native_blast_masking_job(job, input_paths={'sequences': str(P / "
          'c.staged_relative(operand))},\n'
          '                                                         output_directory=str(P)),\n'
          "    'environment': c.native_environment(job, P),\n"
          "    'inputs': [{'role': 'sequences', 'ordinal': 0, 'format': 'fasta', 'original_path': "
          "'/w/in.fa',\n"
          "                'relative_path': 'inputs/sequences.fa', 'artifact_ref': None, 'expected_sha256': "
          'd,\n'
          "                'expected_size_bytes': 10, 'staged_sha256': d, 'staged_size_bytes': 10, "
          "'final_sha256': d,\n"
          "                'final_size_bytes': 10}],\n"
          "    'operand_bindings': [], 'statistics_binding': None, 'returncode': 0,\n"
          "    'artifacts': [dict(o, ordinal=0, sha256='b' * 64, size_bytes=7) for o in job['outputs']],\n"
          "    'failures': [], 'started_at': '2026-01-01T00:00:00+00:00', 'finished_at': "
          "'2026-01-01T00:00:01+00:00'}\n"
          'def refused(record, held_plan):\n'
          '    try:\n'
          '        c.validate_original_bundle(record, held_plan)\n'
          '    except Exception as error:\n'
          '        return str(error)\n'
          '    return None\n'
          "assert c.validate_original_bundle(bundle, plan)['returncode'] == 0\n"
          "assert refused(bundle, dict(plan, identity=dict(identity, run_id='r2'))) == "
          "'native_blast_masking_original_bundle_identity_conflict'\n"
          "other_command = dict(bundle, realized_argv=bundle['realized_argv'] + ['-level', '20'])\n"
          "assert refused(other_command, plan) == 'native_blast_masking_original_realized_command_conflict'\n"
          'nonzero = dict(bundle, returncode=1)\n'
          "assert refused(nonzero, plan) == 'native_blast_masking_bundle_execution_conflict'\n"
          "nonzero['failures'] = [c.producer_failure('nonzero_returncode')]\n"
          "assert c.validate_original_bundle(nonzero, plan)['failures'][0]['stage'] == 'execution'\n"
          'missing = deepcopy(bundle)\n'
          "missing['artifacts'][0].update(sha256=None, size_bytes=None)\n"
          "assert refused(missing, plan) == 'native_blast_masking_bundle_output_failure_required'\n"
          "missing['failures'] = [c.producer_failure('missing_output', 'mask')]\n"
          "assert c.validate_original_bundle(missing, plan)['failures'][0]['role'] == 'mask'\n"
          'present_but_failed = deepcopy(bundle)\n'
          "present_but_failed['failures'] = [c.producer_failure('missing_output', 'mask')]\n"
          'assert refused(present_but_failed, plan) == '
          "'native_blast_masking_bundle_output_failure_conflict'\n",
 'topic': 'The sealed record of an attempt is accepted only against the plan held outside it, and only when '
          'every absence carries a failure naming it and every failure the evidence that it happened',
 'use_when': "taking in the record that an outside program's run made of what it did (command, environment, "
             'measured inputs and outputs, return code, failures), where the step that reads it is not the '
             'step that made it, the record must not vouch for itself, and a complete run must be told from '
             'a partial or failed one',
 'with': ('producer_failure', 'validate_preflight_failures'),
 'leads_to': (('forms/lessons/native_blast_utility_contracts/validate_native_blast_utility_plan/the_plan_of_one_attempt_fixes_its_identity_directory_paths_environment_and_files_before_it_runs.py',
               'the plan a record is held to, in each of these forms: its identity by hashes, its own '
               'directory, its paths, environment and policy, and the plan that travels inside a search '
               'record'),
              ('forms/lessons/native_blast_utility_contracts/validate_native_blast_utility_job/one_job_is_declared_once_and_every_record_after_it_is_held_to_its_compilation_never_to_its_own_account.py',
               'the compilation the recorded command is held to'),
              ('forms/lessons/native_blast_contracts/compile_native_blast_job/the_command_is_compiled_from_the_job_and_a_request_must_equal_its_own_compilation.py',
               'why one job compiles to the same command for every attempt, so a record can be checked by '
               'compiling again'),
              ('forms/lessons/native_fluorescence_contracts/validate_fluorescence_native_capture/the_record_of_files_kept_from_a_run_answers_file_by_file_to_what_the_plan_says_the_run_should_leave.py',
               "what is kept of a checked record's files afterwards, and the capture that carries the plan "
               'digest the fluorescence result relies on'),
              ('forms/lessons/sequence_homology_evidence_native_blast_standard_database_contracts/validate_standard_prepared_blast_database_manifest/a_prepared_database_is_used_through_a_manifest_of_its_files_checked_against_itself_and_the_forms_differ_in_the_kinds_they_admit.py',
               'the manifest and inventory the database files of a record are measured against'),
              ('forms/lessons/sequence_homology_evidence_sequence_masking_contracts/validate_sequence_masking_record/nothing_is_joined_chosen_or_written_without_stated_proof.py',
               'the one place where a successful run adds a fact of its own to the record'),
              ('forms/lessons/sequence_homology_evidence_blast_utility_contracts/validate_blast_utility_record/a_wrong_form_is_refused_and_a_fault_in_the_data_is_kept_as_a_coded_issue.py',
               'why a fault the run met is kept in the record as a coded failure with its stage and place, '
               'while only a record of the wrong form is refused'),
              ('readers/lessons/sequence_homology_evidence_native_blast_standard_database_metadata/prepare_standard_blast_database_inputs/a_search_is_prepared_from_bytes_handed_in_and_a_sealed_attempt_checked_against_an_outside_identity_and_every_supplied_fact_keeps_a_status.py',
               'the reading side: the record checked against an outside identity before anything of it is '
               'read, and what the reader keeps of it'),
              ('acquisition/lessons/native_blast_acquisition/capture_local_bundle/custody_of_a_finished_run_is_taken_once_into_the_store_and_every_later_reading_is_a_check_of_what_was_kept.py',
               'the same design for the sealed record of a sequence search, checked where it is acquired'))}
