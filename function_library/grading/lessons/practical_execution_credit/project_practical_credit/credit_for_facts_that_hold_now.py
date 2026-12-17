LESSON = {'topic': "The practical value of running a job: the sum of the caller's amounts for the required facts that "
          'hold now, a number that can fall (the code names it credit)',
 'use_when': 'measuring the state of the work of an Episode that prepares, launches or collects a job by '
             'facts about its workspace (a path exists, a file has a given digest, a command exited with a '
             'code, the job was handed off, its outputs exist), with the amount for each fact set by whoever '
             'commissioned the work, and where a fact that stops holding should stop counting',
 'files': ('credit.py',),
 'says': 'project_practical_credit(assignment, initial_validations, receipts) reads an assignment (checked '
         "by records.practical_execution_records.validate_assignment) whose 'progress_requirements' are "
         "{key, credit, predicate}: the caller's amount for each fact. Every key starts unsatisfied; the "
         "initial validations (the frozen baseline before any action) and then each receipt's validations, "
         "in order, set each key they name to its 'satisfied' value, so the latest validation of a key "
         "decides. It returns 'credit' (and the same number as 'operational_credit'): the math.fsum of the "
         "credits of the keys satisfied now; 'initial_credit', the same over the baseline alone; "
         "'satisfied_keys', sorted; 'requirements', each key with its credit, whether it holds and its "
         "latest validation; and 'operational_credit_binding', which states what the number is: the sum over "
         'currently satisfied original requirement keys, qualified from the actual facts of selected '
         'actions, with scientific_credit False and monitoring_credit False. It executes and validates no '
         "work itself (its docstring: 'Project already-qualified immutable receipts; execute and validate no "
         "work'). The circumstance, in the module's words: 'The projection counts original requirement keys, "
         'never commands or files. It returns cumulative credit, so losing a previously established fact '
         "produces the ordinary signed loss at the controller rather than a hidden upward clamp.' So this "
         "number measures the state of a job's world, which a later action can undo, and it falls when a "
         'fact is lost; credit, which is progress, never falls, so this is a measure of that state under the '
         'name credit, not credit in that sense. Nor is it a measure of evidence: its binding says '
         'scientific_credit False and monitoring_credit False. Where it is used: '
         'jobs.practical_execution_state.PracticalState reads it for credit_view and for its completion '
         'proof (every completion key satisfied, and the endpoint fact satisfied in the last receipt). No '
         'example Episode of the library calls either. It has no fixed numbers: every amount is the '
         "caller's. It raises ValueError 'invalid_practical_credit_validation' for a validation that names a "
         "key the assignment does not hold, names a key twice in one list, has a 'satisfied' that is not a "
         "bool, or carries a predicate other than the requirement's own.",
 'shows': 'from function_library.grading.practical_execution_credit import project_practical_credit\n'
          '\n'
          "made = {'kind': 'path_exists', 'path': '/work/run/out.txt', 'object_type': 'file'}\n"
          "handoff = {'kind': 'requested_job_handoff'}\n"
          "assignment = {'version': 'practical_assignment', 'assignment_id': 'a1', 'resource_id': 'local', "
          "'resource_kind': 'local',\n"
          "              'workspace': '/work', 'endpoint': 'usable_handoff', 'requested_job': {'argv': "
          "['echo', 'hi'], 'environment': {}},\n"
          "              'progress_requirements': [{'key': 'made', 'credit': 1.0, 'predicate': made},\n"
          "                                        {'key': 'handoff', 'credit': 4.0, 'predicate': "
          'handoff}],\n'
          "              'completion_keys': ['handoff'], 'initial_context': {'revision': 0, 'cwd': '/work', "
          "'environment': {}},\n"
          "              'inventory_snapshot': {}, 'constraints': {}}\n"
          "baseline = [{'key': 'made', 'satisfied': False, 'predicate': made}]\n"
          "first = {'validations': [{'key': 'made', 'satisfied': True, 'predicate': made},\n"
          "                         {'key': 'handoff', 'satisfied': True, 'predicate': handoff}]}\n"
          "later = {'validations': [{'key': 'made', 'satisfied': False, 'predicate': made}]}      # the file "
          'is gone\n'
          "assert project_practical_credit(assignment, baseline, [first])['credit'] == 5.0\n"
          'after = project_practical_credit(assignment, baseline, [first, later])\n'
          "assert after['credit'] == 4.0 and after['satisfied_keys'] == ['handoff'] and "
          "after['initial_credit'] == 0.0\n",
 'runs': 'python',
 'leads_to': (('jobs/lessons/practical_execution_state/PracticalState/completion_and_credit_come_from_the_receipts.py',
               "how this number is read for the job's state, and how completion is proved from the same "
               'receipts and believed only when recomputed'),
              ('records/lessons/practical_execution_records/assess_validations/a_commissioned_job_is_judged_by_code_from_what_each_action_left_against_the_facts_its_assignment_names.py',
               'where the facts summed here are judged: the assignment, its requirements and what each '
               'action left, with no answer for a fact not observed'))}
