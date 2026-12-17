LESSON = {'topic': 'Knowing a record, a plan or a source by the hash of its canonical text',
 'use_when': 'giving a plan, a forecast model or a reading of an outside source an identity that cannot '
             'drift, so that a repeat of the same request finds the original and a changed one is seen to be '
             'changed',
 'files': ('task.py',),
 'says': "digest(value) is the SHA-256 of canonical(value): a record's identity is its content. Three uses "
         "show the pattern. A plan's identity (build_plan) is the digest of who owns it, which candidate "
         'portfolio it is and its ordinal, so asking for the same plan again gives the same identity, and a '
         'launch that is repeated for it can find the original job instead of making another. A queue '
         "snapshot keeps the digests of the three things it was read from (the scheduler's job listing, its "
         "queue listing and the facility's activity page), so a number in a feature can always be traced "
         'back to the exact reading it came from. A forecast keeps the digest of the model that made it, so '
         'a later check can tell which model a forecast was frozen from.\n'
         '\n'
         'The identity is made from the content and not handed out from a counter, so that a recovery after '
         'an interruption continues the original launch of that plan and does not make a replacement. Use it '
         'when what is kept must be found again by what it is. It does not hide anything: the content stays '
         'where it was kept and the hash only says whether it is the same.',
 'seen_in': (('jobs/hpc_campaign.py',
              'build_plan: the plan identity and the manifest hash the runner is given'),
             ('jobs/hpc_queue.py', 'snapshot and features: the hashes of the readings'),
             ('jobs/evolutionary_history_evidence_hpc_prediction.py',
              'predict: the forecast keeps the hash of its model')),
 'leads_to': (('jobs/lessons/hpc_campaign/build_plan/a_chosen_portfolio_is_frozen_into_one_hashed_plan_and_the_job_in_flight_is_read_back_from_the_scheduler_and_the_runner.py',
               "where a plan's identity and its manifest hash are made, and the runner that refuses to start "
               'on a manifest whose hash differs'),
              ('jobs/lessons/hpc_queue/snapshot/a_queue_read_before_a_commitment_is_dated_hashed_operands_and_pressure_never_a_promised_wait.py',
               'how a queue reading keeps the hash of each source, so every number in a feature can be '
               'traced to the reading it came from'),
              ('jobs/lessons/sequence_homology_evidence_homology_jobs/ref/a_thing_is_named_by_the_hash_of_a_fixed_form_of_what_identifies_it.py',
               'the same naming adjusted: a short name with the kind in front, what goes into an identity '
               'and what is left out, and files pinned by a digest checked before each use'))}
