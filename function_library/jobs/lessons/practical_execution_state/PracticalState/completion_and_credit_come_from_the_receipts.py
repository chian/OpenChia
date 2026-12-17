LESSON = {'topic': "Completion and credit are worked out from the receipts' validations, and a completion proof is "
          'recomputed to be believed',
 'use_when': 'an Episode is given a practical assignment whose progress is a list of requirements the caller '
             'values, and nothing may say it is done or earn credit except what the receipts show',
 'files': ('credit.py', 'yield_estimator.py', 'goal.py'),
 'says': 'Each receipt carries validations: for each requirement key of the assignment, whether its '
         'predicate holds after that action. credit_view passes the assignment, the frozen baseline '
         'validations and the receipts to project_practical_credit, which sums the credit of the requirement '
         'keys that are satisfied now. It counts requirement keys and never commands or files; it is '
         'cumulative, so a fact that was true and is lost lowers it and the controller sees the ordinary '
         "signed loss, with no upward clamp hiding it; a validation whose predicate is not the requirement's "
         'own is refused. Completion is not a claim anyone makes. completion_proof is returned only when no '
         'intent is pending, every completion key is satisfied, and the last receipt itself satisfies the '
         "predicate of the assignment's endpoint (a usable handoff of the requested job, or its completed "
         "outputs); it names the assignment digest, the endpoint, the last operation, the last receipt's "
         'digest and the completion keys. verify_completion recomputes the proof from the records and '
         'compares it with the one given, returning False for a missing, malformed or different proof, so a '
         'proof is believed only when the records produce it again. Use this where the requirements and '
         "their credit are the caller's to value and an Episode ends only when they hold; the stop is the "
         "Episode's own stop rule reading this credit. The credit values are the caller's numbers inside "
         'each requirement, not set here.',
 'seen_in': (('grading/practical_execution_credit.py',
              'project_practical_credit: sum of currently satisfied requirement keys, baseline kept, signed '
              'loss not clamped'),
             ('records/practical_execution_records.py',
              'assess_validations and validate_completion_proof: how a validation is judged from an outcome '
              "and the proof's closed form")),
 'leads_to': (('records/lessons/practical_execution_records/assess_validations/a_commissioned_job_is_judged_by_code_from_what_each_action_left_against_the_facts_its_assignment_names.py',
               'how each validation a receipt carries is judged by code from what the action left, against '
               'the facts the assignment names, and the closed form of a completion proof'),
              ('jobs/lessons/native_blast_local/prepare_local_blast/run_an_outside_program_at_most_once_record_before_seal_after_and_never_rerun_what_is_uncertain.py',
               'how the intents and receipts these are worked out from are written: begin before the action, '
               'finish after, and an unfinished intent holding back new work'),
              ('yield_estimators/lessons/stop_rules/finite_target/choosing_among_the_three_ready_rules.py',
               'how to pick the ready stop rule for credit that counts toward a finish, which ends the '
               'Episode on the go that completes the requirements'))}
