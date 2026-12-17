LESSON = {'topic': 'The paths of a run in its attempt directory are computed from the job and the directory alone: '
          'inputs are staged under the attempt, databases stay where they are, and a preparation job also '
          'gets rewritten list files and copies of databases',
 'use_when': 'knowing before a run where each input and database will be read from, so that the plan, the '
             'command and the sealed record can all be made from the same paths',
 'files': ('task.py',),
 'with': ('realize_blast_utility_materializations',),
 'says': "realized_path_maps(job, attempt_directory) returns {'input_paths', 'database_paths'}. For a "
         'standard or VDB job each input is at <attempt>/inputs/<name> (staged_relative) and each database '
         'keeps its list of native paths unchanged: databases are read in place, never copied. For a '
         'preparation job the maps come from preparation_path_maps in '
         'records/native_blast_utility_materializations.py: besides the staged inputs, a list file the job '
         'selects is at its own relative path in the attempt, and a database that the job copies has the '
         "copied files' paths in the attempt. Nothing is read: the docstring says 'the exact declared paths; "
         "no file reading or lexical realization'. The result is what compile_native_blast_utility_job takes "
         "as its two mappings, in the plan's check and in the sealed record's check of the command.\n"
         'realize_blast_utility_materializations(job, input_contents=..., attempt_directory=...) is the '
         'second half for a preparation job, whose list files name inputs and databases by path and so must '
         'be rewritten to name where they now are. It takes the bytes of the list files from the caller (it '
         'reads none) and returns the path maps, the rewritten bytes of each list file by its relative path, '
         'and one plan (materialization_plan) of a copy of each input and of each database file the job '
         'copies, each entry with its expected measurement and empty staged and final measurements, followed '
         'by a receipt of each rewritten list. A job of another family raises materialization_required. How '
         'the bytes are checked and rewritten (the original bytes must have the declared size and digest, '
         'and only the selected spans of the list are replaced) is in the records module.\n'
         'Fixed numbers: none.',
 'shows': 'from copy import deepcopy\n'
          'from function_library.forms.native_blast_utility_contracts import (\n'
          '    JOB_VERSION, validate_native_blast_utility_job, compile_native_blast_utility_job,\n'
          '    requested_job_from_native_blast_utility, validate_native_blast_utility_requested_job)\n'
          '\n'
          "d = 'a' * 64\n"
          "src = {'source_ref': 'prep-1', 'pointer': ''}\n"
          "ident = {'namespace': 'ns', 'value': 'v1', 'version': None, 'release': None, 'scope': None,\n"
          "         'preparation_type': 'sequence_database', 'source': src}\n"
          "row = lambda path: {'path': path, 'sha256': d, 'size_bytes': 5}\n"
          "manifest = {'version': 'native_blast_standard_prepared_database_manifest', 'database_key': "
          "'db1',\n"
          "  'kind': 'blast_nucleotide_sequence', 'identity': ident, 'native_paths': ['/d/db'],\n"
          "  'files': [row('/d/db.nhr'), row('/d/db.nin'), row('/d/db.nsq')],\n"
          "  'preparation': {'method': 'makeblastdb', 'preparation_type': 'sequence_database',\n"
          "    'software': {'name': 'makeblastdb', 'version': None, 'executable_sha256': None}, 'argv': "
          'None,\n'
          "    'source': src, 'input_manifest': None, 'receipt': {**row('/d/receipt.json'), 'artifact_ref': "
          'None}},\n'
          "  'metadata_manifests': [], 'access': {'mode': 'prepared_local', 'offline_configuration': None},\n"
          "  'inventory_complete': True}\n"
          "op = {'version': 'blast_utility_operation', 'program': 'blastdbcheck', 'mode': 'integrity',\n"
          "  'input_occurrence_ids': [], 'database_key': 'db1', 'molecule': 'dna',\n"
          "  'parameters': {'full': True, 'stride': None, 'random_count': None, 'ends_count': None,\n"
          "                 'no_isam': False, 'legacy_file_checks': False, 'require_taxids': False, "
          "'cdd_delta': False}}\n"
          "out = lambda role, path, fmt: {'role': role, 'path_kind': 'file', 'relative_path': path, "
          "'format': fmt}\n"
          "job = {'version': JOB_VERSION, 'operation': op,\n"
          "  'software': {'executable': '/usr/bin/blastdbcheck', 'sha256': d, 'engine_version': None}, "
          "'environment': {},\n"
          "  'inputs': [], 'databases': [{'database_key': 'db1', 'role': 'target', 'kind': "
          "'blast_nucleotide_sequence',\n"
          "    'identity': ident, 'native_paths': ['/d/db'], 'manifest_file': {**row('/d/manifest.json'), "
          "'artifact_ref': None},\n"
          "    'manifest': manifest}],\n"
          "  'outputs': [out('stdout', 'out.txt', 'blastdbcheck_text'), out('stderr', 'err.txt', 'text')]}\n"
          'from function_library.forms.native_blast_contracts import native_blast_digest\n'
          'from function_library.forms.native_blast_utility_contracts import (\n'
          '    PLAN_VERSION, BUNDLE_VERSION, validate_native_blast_utility_plan, '
          'validate_native_blast_utility_bundle,\n'
          '    realized_path_maps, native_environment, database_file_selections, producer_failure)\n'
          '\n'
          'request = requested_job_from_native_blast_utility(job)\n'
          "root = '/w/run1/blast-utility-attempt'\n"
          "key = 'op-1'\n"
          "identity = {'run_id': 'r', 'episode_id': 'e', 'resource_id': 'res', 'execution_id': "
          "'/w/run1/native.json',\n"
          "            'attempt_id': native_blast_digest(key), 'operation_key': key,\n"
          "            'requested_job_sha256': native_blast_digest(request)}\n"
          "plan = {'version': PLAN_VERSION, 'identity': identity, 'requested_job': request, "
          "'attempt_directory': root,\n"
          "        'policy': {'memory_bytes': 1 << 30, 'scratch_bytes': 1 << 30}}\n"
          '\n'
          'from function_library.forms.native_blast_utility_contracts import '
          'realize_blast_utility_materializations\n'
          '\n'
          "assert realized_path_maps(job, root) == {'input_paths': {}, 'database_paths': {'db1': "
          "['/d/db']}}\n"
          'try:\n'
          '    realize_blast_utility_materializations(job, input_contents={}, attempt_directory=root)\n'
          'except ValueError as error:\n'
          "    assert str(error) == 'native_blast_utility_materialization_required'\n",
 'runs': 'python',
 'seen_in': (('records/native_blast_utility_materializations.py',
              "preparation_path_maps, realize_selected_list and copy_receipt_plan: the preparation family's "
              'paths, the rewrite of list bytes and the plan of copies'),
             ('jobs/native_blast_vdb_utility_execution.py',
              'compile_vdb_offline_argv takes the staged input paths from here')),
 'leads_to': (('forms/lessons/native_blast_utility_contracts/validate_native_blast_utility_plan/the_plan_of_one_attempt_fixes_its_identity_directory_paths_environment_and_files_before_it_runs.py',
               'the plan of the attempt these paths belong to, and the name each staged input has'),
              ('forms/lessons/native_blast_utility_contracts/validate_native_blast_utility_job/one_job_is_declared_once_and_every_record_after_it_is_held_to_its_compilation_never_to_its_own_account.py',
               'the whole path these paths serve: the plan, the runner and the sealed record each compile '
               'the job again with them and refuse a record that differs'),
              ('records/lessons/native_blast_utility_materializations/validate_preparation_job/a_preparation_job_is_a_closed_request_whose_staged_files_command_and_record_all_follow_from_its_operation.py',
               "how a preparation job's list files and copied databases follow from its operation, how only "
               'the selected spans of a list are rewritten, and how the saved receipts are held to the job'))}
