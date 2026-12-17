LESSON = {'topic': 'A commissioned job: one closed assignment of facts and what each is worth, judged by code from '
          'what each action actually left, with no answer for a fact not observed and a supplied judgment '
          'accepted only when code reproduces it',
 'use_when': 'an Episode prepares, launches or collects a job (a command, a scheduler job, an outside '
             'program) and its progress must be measured from facts of the workspace and of the job that '
             'code can check, each worth an amount set by whoever commissions the work, never from what the '
             'Episode or a tool says it did; also when the records of each action must be checked again '
             'after a crash or a resume',
 'files': ('goal.py', 'task.py', 'credit.py'),
 'with': ('validate_assignment',
          'validate_predicate',
          'validate_context',
          'validate_outcome',
          'terminal_job_matches',
          'validate_validations',
          'validate_validation',
          'validate_receipt',
          'validate_completion_proof',
          'timestamp'),
 'says': 'A job that an Episode is to prepare, launch or collect is commissioned as one closed assignment: '
         'what to run and where, the facts that count as progress with what each is worth, and which of '
         'those facts ends the work. After each action, code judges those facts from what the action '
         'actually left; a fact the action did not observe gets no answer rather than a no; and a judgment '
         'handed in with the action counts only when code reproduces it from the recorded facts. The Episode '
         "chooses which action to take. Whether a requirement holds is never its say and never a model's "
         'reading: it is a function of the assignment and the recorded facts, so it can be worked out again '
         'on every read. These functions run no command and look at no file; the facts come from the real '
         'operations the caller binds, and whether they are true of the world is settled there.\n'
         '\n'
         'Use it where the work is done by running commands and jobs, progress must be measured from facts '
         'of the workspace and of the job, the amount each fact is worth is set by whoever commissions the '
         'work, and nothing the Episode says it did may count. The path of one action, with the function at '
         'each step:\n'
         '\n'
         "(1) The assignment (validate_assignment). It holds the version 'practical_assignment', an id, "
         "where the job runs (resource_kind 'local' or 'hpc', and a resource_id, which is required), an "
         'absolute workspace, the requested job, the progress requirements, the completion keys and '
         'endpoint, the initial context, and two open objects, inventory_snapshot and constraints (the one '
         'commissioner in the library puts the account, queue and scheduler resources in constraints); '
         'optionally launch_instructions (checked by the instructions module) and, only for an hpc database '
         'build, a scientific_manifest (an absolute path inside the workspace, its digest, size and the '
         'run-plan format the job carries). Any other field is refused. The requested job is the generic '
         '{argv, environment} or one native form, whose own validator in the forms module is called, and the '
         'assignment adds the resource the form is bound to: the BLAST masking and utility forms run on a '
         'local resource and the two BLAST database forms on hpc; the BLAST search form and the HMMER '
         'preparation form are refused on any resource but local with a code that names that binding as '
         'unfinished; the HMMER search form is bound to neither. Each requirement is {key, credit, '
         'predicate}: a unique key, an amount of at least 0 (finite, and the total of all amounts finite '
         "too) and one predicate. The amounts are the commissioner's; nothing here weighs them. The "
         'completion keys name the requirements that must hold for the work to be complete, and the '
         "assignment is refused unless one of them is the endpoint's own fact: requested_job_handoff for the "
         "endpoint 'usable_handoff', requested_job_outputs for 'completed_job_outputs'. So the end is always "
         'something observed of the job itself, never only a side fact such as a file existing. A usable '
         'handoff ends the work once the job is submitted, running or completed and a handoff naming the '
         'operations that monitor it and collect its results is recorded; completed outputs end it only when '
         'the job finished with return code 0 and the named files exist. Which end a job takes is the '
         "commissioner's choice: the one commissioner in the library takes the handoff, because acceptance "
         'of the scientific result stays with the commission and its frozen manifest. The initial context is '
         'the working directory and environment the work starts from, at revision 0, inside the workspace. '
         'Every later record names the assignment by its digest.\n'
         '\n'
         '(2) The facts a requirement may state (validate_predicate, validate_context). Seven kinds, each '
         'with exactly its fields: context_cwd {path}, context_environment {name, value}, path_exists {path, '
         "object_type 'file' or 'directory'}, file_sha256 {path, sha256}, command_exit {argv, returncode}, "
         'requested_job_handoff {}, requested_job_outputs {output_paths, at least one, no repeats}. Paths '
         'must be absolute and already in normal form, and no text holds a zero byte, so one path has one '
         'spelling and two records of the same fact are equal. The first two are read from the working '
         'context after the action ({revision, cwd, environment}, the cwd inside the workspace); the other '
         "five from the facts of the action's outcome. Where the context is kept across actions, its "
         'revision must rise by exactly one when the directory or environment changed and stay when they did '
         "not (the state of a job checks this, not the receipt's shape check). A designer who needs an "
         'eighth fact adds it in three places that must agree: PREDICATE_FIELDS with its checks in '
         'validate_predicate, _PREDICATE_OPERANDS (from which the predicate, requirement and assignment '
         'schemas are made), and its branch in assess_validations.\n'
         '\n'
         "(3) What the action hands back (validate_outcome). The outcome stays the operation's own (its "
         "native_outcome and any detail are not constrained) except for one closed record, 'facts', with at "
         "most three parts. paths: {path, exists, object_type 'file', 'directory', 'other' or 'missing', "
         'sha256}, each path listed once, exists agreeing with the type, a digest only for an existing file. '
         'command: {argv, environment, returncode, execution_id}. requested_job: the same four plus the '
         "requested job's digest, resource_kind, status ('submitted', 'running', 'completed', 'failed' or "
         "'unknown'; 'completed' needs a return code), output_paths and a handoff {execution_id, "
         "monitor_operation, results_operation} whose execution id is the job's own, which is how a later "
         'step finds the job to monitor and collect. A path that was not looked at is not listed; a path '
         "looked at and not there is listed as 'missing'. A designer who wants one operation's own result to "
         'carry weight in progress adds a closed record of it and a check beside it, as was done for the '
         'native BLAST utility (below), and leaves the rest of the outcome open.\n'
         '\n'
         '(4) The judgment (assess_validations). It returns one validation for each requirement the action '
         "bears on, {key, satisfied, predicate, evidence_refs, evidence {source 'context' or 'outcome', "
         'value}, checked_at}, keeping what it was judged from. A fact not there is not a negative '
         "observation (the function's own words), so:\n"
         '- context_cwd and context_environment are judged after every action, from the context;\n'
         '- path_exists and file_sha256 are judged only when the outcome lists that path; listed as missing, '
         'they do not hold;\n'
         "- command_exit is judged only when the command has exactly the predicate's argument list, and "
         'holds when the return code is the one named;\n'
         '- requested_job_handoff is judged only when there is a requested_job fact, and holds when that job '
         "is tied to this assignment, its status is 'submitted', 'running' or 'completed', and a handoff "
         'exists;\n'
         '- requested_job_outputs is judged only when there is a requested_job fact, and holds when the job '
         'is tied to this assignment, completed with return code 0, every path named is among its output '
         'paths and each is listed as an existing file.\n'
         'A requirement the action did not observe gets no validation, and the credit projection lets the '
         'latest validation of a key decide, so an action that touches other files leaves what an earlier '
         'action established as it was.\n'
         '\n'
         '(5) The tie of a job fact to its assignment: the variation. Which tie applies depends on the name '
         'of the action, given as tool_name; with none, no job requirement is ever met (the baseline is '
         'judged that way, and a baseline outcome holding a job fact is refused by the state, so the work '
         'cannot begin complete).\n'
         '- A job tool (practical.job.start, .status or .collect; JOB_TOOLS also names exec_command, which '
         'is sent to the tie below before this comparison is reached) reports the job itself, so the tie is '
         "a plain comparison: the job's requested-job digest, argument list, environment and resource kind "
         "equal the assignment's.\n"
         '- The ordinary terminal command, exec_command, goes to terminal_job_matches, because what was run '
         "is not the job: on hpc it is a submission, and the submission program's arguments are not the "
         "program's (its docstring). The tie is made instead from the records the command left, and all must "
         "agree: the job's script lies inside the workspace with a digest and a size; the recorded command's "
         'digest is the digest of its own command, directory and environment, and the command fact repeats '
         'its arguments (a command recorded as text as /bin/bash -c and that text), environment and return '
         'code, with the recorded intent as its execution id; the actual job names the digest of this '
         'assignment and of its requested job, and the job fact repeats the actual job; the handoff names '
         'exec_command for both monitoring and collecting; and at least one scheduler event came from this '
         'very command, describes this job and had return code 0. A local assignment run this way goes to '
         'terminal_local_job_matches in the findings module, which ties the command to a proof made from the '
         "native program's own run plan (the plan names this assignment's digest, the arguments run are "
         'rebuilt from the plan and compared, and the job fact must be exactly the one derived from the '
         "command, with the same exec_command handoff); that module's table of programs is empty in this "
         'copy, so it answers False for every local terminal command. A designer wants the record-based tie '
         'when the action that starts the job is a general command whose own arguments say nothing about '
         'which job it started, and the plain comparison when a dedicated tool reports the job.\n'
         '- One native job gets a further check: for the BLAST utility, validate_outcome checks the '
         "operation's validation record against the saved plan and sealed bundle it names (attempt and "
         "operation identity, the bundle's digest, the failure code agreeing with whether its files were "
         'validated), and the judgment then counts a completed handoff or an output only when the program '
         'ended with return code 0, its writer was closed, the inventory complete, nothing failed, and each '
         "output path is a complete file of the sealed bundle. A designer adds such a check when a job's "
         'exit code alone does not show its files can be trusted.\n'
         '\n'
         '(6) The check of a supplied judgment (validate_validations). The caller finishes an action with '
         'the outcome and the judgments it supplies; this recomputes them with assess_validations and '
         'accepts the list only if every supplied judgment has the closed shape (validate_validation), names '
         'a key the facts bear on once, and equals the recomputed one in everything but its time. A judgment '
         'that differs in satisfied, predicate or evidence is refused, a key the facts do not bear on is '
         'refused, and one left out is refused. The state of a job runs this at finish and again on every '
         "receipt each time it reads its records back, with the tool name of that receipt's own intent, so a "
         'record that was changed, or made wrongly, is found. A judgment that needed anything outside the '
         'records could not be checked this way.\n'
         '\n'
         '(7) The records (validate_receipt, validate_completion_proof, timestamp). The receipt of an action '
         'holds exactly its run, Episode, assignment digest, operation key, tool name, arguments, the '
         'context before and after, the outcome, the validations and two times (with an explicit offset from '
         'UTC, the end not before the start). The completion proof holds the run, Episode, assignment '
         'digest, endpoint, operation key, the digest of the receipt that ends the work and the completion '
         'keys. Both checks are of shape only, because a receipt alone does not hold the assignment: a '
         'receipt is believed after step 6, and a proof only when the state produces it again from the '
         'receipts and it comes out equal.\n'
         '\n'
         'Each refusal is a ValueError whose text names the part; nothing is repaired, except that an '
         'outcome with no facts gets an empty facts record. The tie answers True or False and a missing or '
         'malformed piece gives False, except on the hpc branch, where a script path that is not text or a '
         'native_outcome that is not an object raises.\n'
         '\n'
         'Fixed numbers. The statuses that count for a handoff and return code 0 for completed outputs '
         'define the two job facts; revision 0 is where every context starts; the 64 lowercase hexadecimal '
         "digits are a digest's form; the placeholder time of 1970 in step 6 stands only where the "
         'comparison ignores the time; the closed sets of resource kinds, endpoints, object types and '
         'statuses are the form of the records. None takes a decision from an Episode. The amounts that '
         "carry the weight are the commissioner's, set for the case (the one commissioner in the library "
         'gives its single requirement, the handoff, an amount of 1).',
 'shows': 'from function_library.records.practical_execution_records import (assess_validations, digest, '
          'terminal_job_matches,\n'
          '    validate_assignment, validate_validations)\n'
          "made = {'kind': 'path_exists', 'path': '/work/out.txt', 'object_type': 'file'}\n"
          "other = {'kind': 'path_exists', 'path': '/work/other.txt', 'object_type': 'file'}\n"
          "base = {'version': 'practical_assignment', 'assignment_id': 'a1', 'resource_id': 'local-1', "
          "'resource_kind': 'local',\n"
          "    'workspace': '/work', 'endpoint': 'usable_handoff', 'requested_job': {'argv': ['echo', 'hi'], "
          "'environment': {}},\n"
          "    'progress_requirements': [{'key': 'made', 'credit': 1.0, 'predicate': made},\n"
          "        {'key': 'other', 'credit': 1.0, 'predicate': other},\n"
          "        {'key': 'handoff', 'credit': 4.0, 'predicate': {'kind': 'requested_job_handoff'}}],\n"
          "    'completion_keys': ['handoff'], 'initial_context': {'revision': 0, 'cwd': '/work', "
          "'environment': {}},\n"
          "    'inventory_snapshot': {}, 'constraints': {}}\n"
          'assignment = validate_assignment(base)\n'
          'try:\n'
          "    validate_assignment(dict(base, completion_keys=['made']))\n"
          'except ValueError as error:\n'
          "    assert str(error) == 'practical_completion_requires_requested_job_endpoint'\n"
          'else:\n'
          "    raise AssertionError('the end must be a fact of the job itself')\n"
          "context = {'revision': 0, 'cwd': '/work', 'environment': {}}\n"
          '# 1. Only what the action observed is judged; a path listed as missing is a no, an unlisted path '
          'gets nothing.\n'
          "seen = {'facts': {'paths': [{'path': '/work/out.txt', 'exists': True, 'object_type': 'file', "
          "'sha256': None}]}}\n"
          "assert [(row['key'], row['satisfied']) for row in assess_validations(assignment, seen, context)] "
          "== [('made', True)]\n"
          "gone = {'facts': {'paths': [{'path': '/work/out.txt', 'exists': False, 'object_type': 'missing', "
          "'sha256': None}]}}\n"
          "assert [(row['key'], row['satisfied']) for row in assess_validations(assignment, gone, context)] "
          "== [('made', False)]\n"
          '# 2. A job fact counts only under a named tie: none with no tool name, the plain comparison for a '
          'job tool.\n'
          "job = {'argv': ['echo', 'hi'], 'environment': {}, 'returncode': None, 'execution_id': 'j1',\n"
          "    'requested_job_sha256': digest(assignment['requested_job']), 'resource_kind': 'local', "
          "'status': 'running',\n"
          "    'output_paths': [], 'handoff': {'execution_id': 'j1', 'monitor_operation': "
          "'practical.job.status',\n"
          "        'results_operation': 'practical.job.collect'}}\n"
          "started = {'facts': {'requested_job': job}}\n"
          "assert [row['satisfied'] for row in assess_validations(assignment, started, context)] == [False]\n"
          "assert [row['satisfied'] for row in assess_validations(assignment, started, context, "
          "tool_name='practical.job.start')] == [True]\n"
          '# 3. A supplied judgment is accepted only when code reproduces it.\n'
          'judged = assess_validations(assignment, seen, context)\n'
          'assert validate_validations(judged, assignment, seen, context) == judged\n'
          'for wrong in ([dict(judged[0], satisfied=False)], []):\n'
          '    try:\n'
          '        validate_validations(wrong, assignment, seen, context)\n'
          '    except ValueError as error:\n'
          "        assert str(error) in ('practical_validation_does_not_match_actual_facts', "
          "'practical_validation_assessment_missing')\n"
          '    else:\n'
          "        raise AssertionError('refused')\n"
          '# 4. On hpc, a job started by the ordinary terminal command is tied by the records the command '
          'left.\n'
          "hpc = validate_assignment(dict(base, resource_id='cluster-1', resource_kind='hpc', "
          "requested_job={'argv': ['run.sh'], 'environment': {}},\n"
          "    progress_requirements=[base['progress_requirements'][2]]))\n"
          "executed = {'cmd': ['qsub', '/work/run.pbs'], 'workdir': '/work', 'env': {}, 'returncode': 0, "
          "'intent_path': 'cmd-1'}\n"
          "executed['command_sha256'] = digest({key: executed[key] for key in ('cmd', 'workdir', 'env')})\n"
          "actual = {'job_id': '123.sched', 'argv': ['run.sh'], 'environment': {}, 'status': 'submitted', "
          "'returncode': None,\n"
          "    'assignment_sha256': digest(hpc), 'requested_job_sha256': digest(hpc['requested_job']),\n"
          "    'script': {'path': '/work/run.pbs', 'sha256': 'a' * 64, 'bytes': 10}}\n"
          "fact = {'argv': ['run.sh'], 'environment': {}, 'returncode': None, 'execution_id': '123.sched',\n"
          "    'requested_job_sha256': digest(hpc['requested_job']), 'resource_kind': 'hpc', 'status': "
          "'submitted', 'output_paths': [],\n"
          "    'handoff': {'execution_id': '123.sched', 'monitor_operation': 'exec_command', "
          "'results_operation': 'exec_command'}}\n"
          "outcome = {'facts': {'requested_job': fact,\n"
          "        'command': {'argv': ['qsub', '/work/run.pbs'], 'environment': {}, 'returncode': 0, "
          "'execution_id': 'cmd-1'}},\n"
          "    'native_outcome': {'actual_job': actual, 'execution_command': executed,\n"
          "        'scheduler_events': [{'command_intent': 'cmd-1', 'native_job': actual, 'returncode': "
          '0}]}}\n'
          'assert terminal_job_matches(hpc, outcome) is True\n'
          "assert terminal_job_matches(dict(hpc, assignment_id='a2'), outcome) is False\n"
          "assert [row['satisfied'] for row in assess_validations(hpc, outcome, context, "
          "tool_name='exec_command')] == [True]\n",
 'runs': 'python',
 'seen_in': (('records/practical_execution_records.py',
              'the whole path: validate_assignment (step 1), PREDICATE_FIELDS, validate_predicate and '
              'validate_context (2), validate_outcome and _validate_utility_validation (3), '
              'assess_validations (4), _job_matches, terminal_job_matches and _utility_completed_outputs '
              '(5), validate_validations (6), validate_receipt and validate_completion_proof (7)'),
             ('jobs/practical_execution_state.py',
              'the caller of the path: the baseline judged at the start with no tool name, finish checks the '
              "supplied judgments, every reload checks each receipt again with its intent's tool name, "
              '_transition holds the context revision, _completion produces the proof and verify_completion '
              'compares'),
             ('grading/practical_execution_credit.py',
              'project_practical_credit reads the amounts from the assignment and lets the latest validation '
              'of each key decide, so an unobserved key keeps its last answer'),
             ('jobs/hpc_campaign.py',
              'build_plan commissions an assignment: one requirement, the handoff, endpoint usable_handoff, '
              "the scheduler's account, queue and resources in constraints; its comment says why the "
              'endpoint is the handoff: acceptance of the scientific result stays with the commission and '
              'the frozen manifest'),
             ('findings/sequence_homology_evidence_terminal_scientific_evidence.py',
              'terminal_local_job_matches: the tie of a local terminal command through a proof from the '
              "program's run plan; its table of programs is empty in this copy"),
             ('forms/native_blast_utility_contracts.py',
              "the plan and sealed bundle the utility's validation record is checked against, and what makes "
              'an output complete'),
             ('forms/native_blast_contracts.py', 'the BLAST search form of the requested job, local only'),
             ('forms/native_blast_masking_contracts.py', 'the masking form, local only'),
             ('forms/native_blast_database_contracts.py',
              'the database build form, hpc only, the one a scientific_manifest may accompany'),
             ('forms/sequence_homology_evidence_native_blast_standard_database_contracts.py',
              'the standard database form, hpc only'),
             ('forms/native_hmmer_contracts.py',
              'the HMMER search form, bound to no resource by the assignment'),
             ('forms/native_hmmer_preparation_contracts.py', 'the HMMER preparation form, local only'),
             ('instructions/launch_instructions.py',
              'validate_selection checks the optional launch_instructions')),
 'leads_to': (('jobs/lessons/practical_execution_state/PracticalState/completion_and_credit_come_from_the_receipts.py',
               "how the receipts' judgments become a sum and a completion proof that is believed only when "
               'the records produce it again'),
              ('grading/lessons/practical_execution_credit/project_practical_credit/credit_for_facts_that_hold_now.py',
               "the sum of the commissioner's amounts for the facts that hold now, a number that falls when "
               'a fact is lost'),
              ('jobs/lessons/hpc_campaign/build_plan/a_chosen_portfolio_is_frozen_into_one_hashed_plan_and_the_job_in_flight_is_read_back_from_the_scheduler_and_the_runner.py',
               'a commissioner that writes such an assignment for a scheduler job, with the handoff as its '
               'one fact of progress'),
              ('records/lessons/practical_execution_records/canonical/a_record_is_named_and_compared_by_its_content_one_canonical_text_and_one_digest.py',
               'the one canonical text and digest by which every record names its assignment and every '
               'judgment is compared'))}
