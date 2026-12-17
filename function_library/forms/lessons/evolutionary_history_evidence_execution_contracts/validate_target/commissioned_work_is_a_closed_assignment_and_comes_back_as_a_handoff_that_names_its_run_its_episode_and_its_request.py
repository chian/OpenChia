LESSON = {'topic': 'Work commissioned from another Episode is a closed assignment, and what comes back is a closed '
          'handoff that carries that assignment, the run, the resource, the Episode it came from and the '
          'digest of the request, checked again by whoever takes it before any file the work produced is '
          'taken in',
 'use_when': 'one Episode commissions another to run work that takes time on an outside service, a local '
             'machine or a cluster, the commissioned Episode ends once the work is launched and named, and '
             'whoever later takes the result must be able to show by code that what it captured is what was '
             'asked for, by the run and the Episode it claims; designing the form of a commission and of the '
             'handoff it ends in',
 'files': ('task.py', 'messages/msg_to_child.py', 'messages/final_to_parent.py'),
 'with': ('validate_api_assignment', 'validate_api_service_assignment'),
 'says': 'The point. A commission and its handoff are two closed forms that hold each other in place. The '
         'commission (the assignment) fixes what is run, where, and where the work ends (a usable handoff, '
         "or for local and cluster work also the job's outputs), so the commissioned Episode does not choose "
         'these. The handoff (the execution target) is what that Episode gives back: a handle, the run, the '
         'resource and its kind (api, local or hpc), the execution id, the Episode it came from '
         '(origin_episode_id), request_sha256, and the assignment and scope as they were. Every field of the '
         'target is required and none other is allowed, so a handoff cannot be made without saying where it '
         'came from and which request it answers. Whoever takes the work up validates the target again and '
         "checks what it claims against the job's own plan before it takes in any file the job produced.\n"
         '\n'
         'The circumstance. A handoff is the end of a commission whose work runs long: the commissioned '
         'Episode returns the handoff once the job is launched, and its parent goes on with other useful '
         'work while the job runs. Work called as an ordinary blocking call is waited on in the same go and '
         'needs no target.\n'
         '\n'
         'The assignment, for work on an outside service. Work on a local machine or a cluster is '
         'commissioned with the local and cluster assignment (a requested job: a command and its '
         'environment, with the facts that count as progress); a service has no command, so it gets its own '
         "assignment here. validate_api_assignment reads the version: 'api_execution_assignment' is the "
         'closed form of one known service, a sequence-profile search, and fixes the service, the algorithm '
         '(phmmer or hmmscan), the database, the parameters, a page size of at least 1 and the subject it is '
         'about; any other version, or a value that is not a mapping, is checked as the generic envelope '
         "'api_service_assignment', which names a resource, a service and a request. "
         'validate_api_service_assignment accepts only the envelope. So a misspelt version is refused, not '
         "read as the other form. In the envelope the request is an open object, and the schema's comment "
         'says the actual service replaces it with its own closed request schema before the parent can '
         'commission the work: the envelope carries a new service, and that service is then given a closed '
         'form of its own, as this file does for the search service. In both forms the endpoint is the '
         "single value 'usable_handoff'; the local and cluster assignment also allows "
         "'completed_job_outputs', an end at the job's outputs, which an outside service's assignment does "
         'not offer. constraints is an open object the parent passes on. launch_instructions is optional '
         '(null or a pinned selection of instruction sections), and validate_selection then refuses a '
         'section pinned twice with its own code, which the schema alone does not catch.\n'
         '\n'
         'The handoff. The target form checks the outline and leaves the inside to the kind of work: the '
         'assignment and the scope are open objects, and request_sha256 is only required to be 64 lowercase '
         'hex characters. What it must be the digest of is settled by the code that takes the target. In the '
         'two native captures (a local sequence search, a local profile preparation), request_sha256 must '
         "equal the requested_job_sha256 of the plan's identity, which is the digest of the requested job, "
         "and the run, the Episode, the resource and the execution id must equal the plan's too. The plan is "
         'the one saved beside the job when it was prepared, read from the folder the execution id names and '
         'checked against the assignment the target carries; when a capture is replayed, the copy of the '
         'plan saved at the first capture is checked against the target the same way. The kind of resource '
         'is said twice and both are checked: the target says resource_kind and the assignment inside says '
         'its own. The request names the program by its key; the captures recognise their work by that key '
         'and refuse unless both kinds are local. Both captures write the target to their intent record '
         'before anything is read. A handoff that needs more fields for one kind of work keeps them outside '
         'this contract: the sequence-search capture takes off original_operation_key and attempt_id, '
         'validates the rest, and checks those two against the plan itself; the profile-preparation capture '
         'adds none and validates the whole target. The checks of the result of a finished local run do not '
         "read a target: they recompute digest(assignment) and digest(assignment['requested_job']) and "
         "compare them with the assignment_sha256 and the requested_job_sha256 of the run plan's identity, "
         'and require the record of the original operation to hold the same assignment, run and Episode, so '
         'the result is bound to the request by the same digest. In this library the targets are read by the '
         'two captures; no file here builds a target or calls the two assignment validators.\n'
         '\n'
         'Refusals: invalid_api_execution_assignment from validate_api_assignment (for either form), '
         'invalid_api_service_assignment from validate_api_service_assignment, invalid_execution_target from '
         'validate_target. Fixed values: the service, the two algorithms, the endpoint, the three resource '
         "kinds, the digest's shape and a page size of at least 1 are facts of the service and of the "
         'handoff; no decision of an Episode turns on them. The four execution-contract files hold the same '
         'code and differ only in where plain() is imported from.',
 'shows': 'from function_library.forms.evolutionary_history_evidence_execution_contracts import (\n'
          '    digest, validate_api_assignment, validate_api_service_assignment, validate_target)\n'
          '\n'
          "hmmer = {'version': 'api_execution_assignment', 'resource_id': 'r1', 'service': 'ebi_hmmer',\n"
          "         'subject_ref': 's1', 'algorithm': 'phmmer', 'database': 'pdb', 'parameters': {},\n"
          "         'page_size': 10, 'endpoint': 'usable_handoff', 'constraints': {}}\n"
          'assert validate_api_assignment(hmmer) == hmmer\n'
          "other = {'version': 'api_service_assignment', 'resource_id': 'r1', 'service': 'another',\n"
          "         'request': {'q': 1}, 'endpoint': 'usable_handoff', 'constraints': {},\n"
          "         'launch_instructions': None}\n"
          'assert validate_api_assignment(other) == validate_api_service_assignment(other) == other\n'
          "for bad in ({**hmmer, 'page_size': 0}, {**hmmer, 'version': 'api_execution_assignmnt'},\n"
          "            {**other, 'endpoint': 'completed_job_outputs'}):\n"
          '    try:\n'
          '        validate_api_assignment(bad)\n'
          '    except ValueError as error:\n'
          "        assert str(error) == 'invalid_api_execution_assignment'\n"
          '    else:\n'
          '        raise AssertionError(bad)\n'
          '\n'
          "job = {'argv': ['prog', 'in.fa'], 'environment': {}}\n"
          "assignment = {'version': 'practical_assignment', 'resource_kind': 'local', 'resource_id': 'r1',\n"
          "              'requested_job': job}\n"
          "target = {'version': 'execution_target', 'handle': 'h1', 'run_id': 'run', 'resource_id': 'r1',\n"
          "          'resource_kind': 'local', 'execution_id': 'e1', 'request_sha256': digest(job),\n"
          "          'origin_episode_id': 'ep1', 'assignment': assignment, 'scope': {}}\n"
          'assert validate_target(target) == target\n'
          "extended = {**target, 'attempt_id': 'a1'}\n"
          "for bad in (extended, {**target, 'resource_kind': 'cloud'},\n"
          "            {**target, 'request_sha256': digest(job).upper()},\n"
          "            {key: value for key, value in target.items() if key != 'origin_episode_id'}):\n"
          '    try:\n'
          '        validate_target(bad)\n'
          '    except ValueError as error:\n'
          "        assert str(error) == 'invalid_execution_target'\n"
          '    else:\n'
          '        raise AssertionError(bad)\n'
          "base = {key: value for key, value in extended.items() if key not in {'original_operation_key', "
          "'attempt_id'}}\n"
          'assert validate_target(base) == target',
 'runs': 'python',
 'seen_in': (('forms/evolutionary_history_evidence_execution_contracts.py',
              'API_ASSIGNMENT_SCHEMA (the closed form of the one known service), '
              'API_SERVICE_ASSIGNMENT_SCHEMA (the envelope, with the comment on the request), TARGET_SCHEMA '
              '(the handoff), and the three validators; validate_api_assignment chooses the form by the '
              'version alone'),
             ('forms/sequence_homology_evidence_execution_contracts.py',
              'the same code; the copy the two native captures import validate_target from'),
             ('forms/gene_context_evidence_execution_contracts.py', 'the same code'),
             ('forms/structural_homology_evidence_execution_contracts.py',
              'the same code; plain() comes from the structural records module and does the same'),
             ('instructions/launch_instructions.py',
              'SELECTION_SCHEMA, set into both assignment forms as the optional launch_instructions, and '
              'validate_selection, which refuses a section pinned twice'),
             ('records/practical_execution_records.py',
              'ASSIGNMENT_SCHEMA and validate_assignment: the local and cluster commission a local or hpc '
              'target carries; its endpoint has the second value completed_job_outputs and names the fact '
              'that ends the work'),
             ('jobs/hpc_campaign.py',
              'a cluster run commissioned as a practical assignment whose endpoint is usable_handoff; its '
              'comment says the supplied sources are reference inputs, the commissioned Episode chooses the '
              'scripts and environment that stage the job, and the acceptance of the scientific result stays '
              'in the commission and its frozen manifest, apart from that endpoint'),
             ('acquisition/native_blast_acquisition.py',
              "is_native_blast_target recognises the work by the request's key and a local kind; "
              'capture_local_bundle takes off its two extra keys, validates the rest, writes the intent, and '
              '_target_plan refuses unless run, Episode, resource, execution id and request_sha256 equal the '
              "plan's identity and the extra keys agree with it"),
             ('acquisition/native_hmmer_preparation_acquisition.py',
              'capture_local_bundle refuses a target that is not local, validates the whole target, writes '
              "the intent first; _target_plan requires both the target's and the assignment's kind to be "
              'local and request_sha256 to equal requested_job_sha256'),
             ('jobs/native_blast_local.py',
              "prepare_local_blast: the plan's identity, where requested_job_sha256 is the digest of the "
              'requested job and the execution id is the native.json of a folder derived from the workspace, '
              'the run, the Episode and the operation key'),
             ('jobs/native_hmmer_preparation_local.py',
              'requested_job_sha256 is the digest of the requested job'),
             ('findings/sequence_homology_evidence_terminal_scientific_evidence.py',
              "the run plan identity's assignment_sha256 and requested_job_sha256 are compared with "
              "digest(assignment) and digest(assignment['requested_job']); its table of run profiles is "
              'empty, so in this copy no run reaches these comparisons'),
             ('findings/evolutionary_history_evidence_terminal_scientific_evidence.py',
              "the same two comparisons against the run plan's identity, for the fluorescence and "
              'protein-structure runs its table of profiles names')),
 'leads_to': (('forms/lessons/evolutionary_history_evidence_execution_contracts/canonical/one_canonical_text_names_a_value_binds_a_record_to_what_it_came_from_and_equality_is_exact_about_types.py',
               'how digest() names a value by the hash of one canonical text'),
              ('forms/lessons/bvbrc_data_schema/validate/a_form_that_crosses_is_closed_and_checked_on_a_plain_finite_copy.py',
               'the closed form and the one refusal code both the assignment and the target are built on'),
              ('records/lessons/practical_execution_records/assess_validations/a_commissioned_job_is_judged_by_code_from_what_each_action_left_against_the_facts_its_assignment_names.py',
               'the commission of work on a local machine or a cluster, the assignment a local or hpc target '
               'carries'),
              ('instructions/lessons/launch_instructions/LaunchInstructions/launch_know_how_reaches_a_launching_episode_as_whole_sections_pinned_by_digest_chosen_by_its_parent_or_named_by_its_resource.py',
               'what the optional launch_instructions of an assignment carries and how the child is shown '
               'it'),
              ('acquisition/lessons/native_blast_acquisition/capture_local_bundle/custody_of_a_finished_run_is_taken_once_into_the_store_and_every_later_reading_is_a_check_of_what_was_kept.py',
               'the whole intake of a handed-off run: the target saved before anything is read, the plan '
               "derived again and tied to it, and the run's files taken into the store once under receipts "
               'that are never replaced'))}
