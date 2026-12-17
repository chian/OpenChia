LESSON = {'topic': 'Where to run is recommended, not decided: the machine at hand first when its capacity reading is '
          'fresh and sufficient, each route that is not eligible said with why, and a scheduler resource '
          'named by its account so its timings belong to one place',
 'use_when': 'recommending where slow work should run, between the machine the Episode is on and a '
             "scheduler, from current readings of free capacity and the work's needs, as input to the "
             "Episode's own decision; and keeping the timing history of a remote machine under one name when "
             'the workspace it is reached through differs between configurations',
 'files': ('task.py',),
 'with': ('resource_identity',),
 'says': 'Point. `compare_routes(local, remote, requirements=)` judges two routes, each alone, and '
         'recommends one without deciding or reserving anything. A route (a dictionary, or None when it is '
         "not set up) comes back as `eligible` with the `reasons` it is not: 'not_configured' (None), "
         "'execution_binding_unavailable' (nothing to launch it with), 'refresh_capacity' (its capacity "
         "reading is anything but 'fresh'), and 'insufficient_or_unknown_memory_bytes' or "
         "'..._scratch_bytes' (a requirement was given and the route's available amount is smaller or not "
         "known; a requirement not given is not checked). Each route's estimate `total_seconds_upper` "
         '(queue, setup, work and return) and the `provenance` of its readings are passed through. '
         "`preferred` is 'local' when that route is eligible, else 'hpc' when that one is, else None; "
         '`admission_reserved` is always False; `rule` carries the sentence the preference follows.\n'
         'Circumstance. The Episode that decides where to run needs a recommendation it can read and '
         'overrule, built only from readings that are current and complete: an old or missing reading of '
         'capacity cannot justify a recommendation, so the route is named not eligible with the action that '
         'would fix it, and the Episode can take that action. The preference for the machine at hand is the '
         'rule the execution recipe gives the Episode: use it when it is available and sufficient, otherwise '
         'the scheduler. The estimates are given for the Episode to weigh: nothing here compares them, so an '
         "eligible machine at hand is preferred even when its estimate is far longer than the scheduler's. "
         'The result reserves nothing, so a reservation is still made atomically when the work is launched. '
         'A design that wants the estimates weighed reads `routes` and weighs them itself, since `preferred` '
         'follows eligibility alone; where a rule must hold, this is the wrong place for it, since it only '
         'recommends.\n'
         'Where the inputs come from. Nothing in the library builds the route dictionaries or calls '
         '`compare_routes`; a design that wants it fills them: `capacity_state` and `available` from '
         "`ExecutionMemory.latest` of the timing memory, which reads 'fresh', 'stale' or 'unknown' and hands "
         "back the reading's data only when it is fresh; `binding_available` from whether the run has a "
         'launch binding for that resource; `total_seconds_upper` from the forecast of the work there.\n'
         'Naming the scheduler resource. The estimate of a scheduler route is learned from earlier attempts '
         'on that machine, and a timing is carried to a new attempt only when their profiles agree, '
         "`resource_id` among them. `resource_identity(resource_id, configuration)` gives 'aurora:' plus the "
         "configuration's `account` when its kind is 'pbs_ssh' (a KeyError when the account is missing), and "
         'the id given for any other kind. The workspace is not part of the name, so two configurations of '
         'one account on one scheduler share their history, and a profile written for another machine cannot '
         'be used by mistake: `validate_commission` in `jobs/hpc_campaign.py` refuses a commission whose '
         "execution profile is for a backend other than 'hpc' or whose `resource_id` is not this identity of "
         "the commission's resource ('hpc_history_profile_resource_conflict'). A local or service resource "
         'keeps the id it was given.\n'
         'Fixed numbers: none. Only memory and scratch are compared; CPU and process concurrency are not. '
         "The prefix 'aurora:' is fixed for every scheduler resource of this kind; a design for another site "
         'changes it.\n'
         'The copies. The copy for evolutionary history evidence holds the same two functions; its '
         '`compare_routes` docstring says that required memory and scratch must be known where this one says '
         'that unknown capacity cannot justify a recommendation, and the code treats both alike. '
         "`jobs/hpc_campaign.py` imports that copy's `resource_identity`.",
 'shows': 'from function_library.instructions.sequence_homology_evidence_execution_guidance import '
          'compare_routes, resource_identity\n'
          "local = {'binding_available': True, 'capacity_state': 'stale', 'available': {'memory_bytes': "
          "8e9}, 'total_seconds_upper': 600}\n"
          "hpc = {'binding_available': True, 'capacity_state': 'fresh', 'available': {'memory_bytes': 5e11}, "
          "'total_seconds_upper': 7200}\n"
          "answer = compare_routes(local, hpc, requirements={'memory_bytes': 4e9})\n"
          "print(answer['preferred'], answer['routes']['local']['reasons'], answer['admission_reserved'])\n"
          "print(resource_identity('queue_a', {'kind': 'pbs_ssh', 'account': 'project1', 'workspace': "
          "'/x/a'}))\n"
          "print(resource_identity('queue_b', {'kind': 'pbs_ssh', 'account': 'project1', 'workspace': "
          "'/y/b'}))\n"
          "print(resource_identity('this_machine', {'kind': 'local'}))\n",
 'runs': 'python',
 'seen_in': (('instructions/sequence_homology_evidence_execution_guidance.py',
              '`compare_routes` and `resource_identity`'),
             ('instructions/evolutionary_history_evidence_execution_guidance.py',
              'the same two functions; only the docstring sentence on unknown capacity differs; its '
              '`resource_identity` is the one the campaign imports'),
             ('jobs/hpc_campaign.py',
              "`validate_commission` compares the execution profile's `resource_id` with `resource_identity` "
              "of the commission's resource"),
             ('records/sequence_homology_evidence_execution_memory.py',
              "`ExecutionMemory.latest` gives the 'fresh', 'stale' or 'unknown' state `compare_routes` "
              'reads; `validate_profile` holds the `resource_id` this names')),
 'leads_to': (('instructions/lessons/sequence_homology_evidence_execution_guidance/recipe/how_work_is_run_is_shown_to_the_episode_as_one_recipe_of_shared_sections_by_the_resource_it_runs_on.py',
               'the advice this comparison is the code form of, and the rest of what an Episode is told '
               'about running slow work'),
              ('records/lessons/sequence_homology_evidence_execution_memory/ExecutionMemory/a_forecast_reads_back_only_attempts_of_the_same_profile_weighted_by_age_and_a_reading_of_a_resource_is_fresh_stale_or_unknown.py',
               "where a reading's freshness comes from, and what else makes two attempts comparable besides "
               "the resource's name"),
              ('jobs/lessons/hpc_campaign/validate_commission/a_commission_fixes_before_the_work_what_counts_and_what_forecasts_are_paid_against_and_holds_no_cap.py',
               'the commission of a large scheduler commitment, which accepts an earlier execution profile '
               "only when it names this resource's identity, and fixes before the work what counts and what "
               'waiting costs'),
              ('jobs/lessons/resource_local/execute_on_local_resource/where_a_job_runs.py',
               'what happens once a route is chosen: the routes a job is launched through and what stays the '
               'same whichever carries it'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/time_and_resources_decided_on_a_fitted_model_never_a_guess.py',
               'how the estimate each route carries is made, as much model as the commitment needs, from the '
               'median of past jobs to the full model with its uncertainty, and why the forecast informs the '
               'choice and never becomes a deadline'))}
