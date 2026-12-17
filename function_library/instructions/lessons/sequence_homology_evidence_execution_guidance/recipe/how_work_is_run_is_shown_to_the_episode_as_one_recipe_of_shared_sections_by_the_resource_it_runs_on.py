LESSON = {'topic': 'How slow work is run is shown to the Episode, not decided for it: each operation gets one '
          'execution recipe, put together from shared sections by the kind of resource it runs on, with an '
          'added section for search programs',
 'use_when': 'telling an Episode how to run operations that may be a lookup at a service, a program on the '
             'machine it is on, or a long job on a scheduler: launching long work and leaving it, waiting by '
             'a monitor wake, forecasting time without letting the forecast end the work, and timing a '
             'search by the size of its inputs, without writing the advice again for each operation',
 'files': ('task.py', 'yield_estimator.py'),
 'says': 'Point. How work is run is advice the Episode reads, not a choice made for it. `recipe(name, '
         "resource)` returns 'Execution recipe for <name> (<resource>)' followed by markdown sections read "
         'from `instructions/execution/`: always `planning`, then the section named for the resource kind '
         "(`api`, `local` or `hpc`), and `homology` as well when the operation's name marks a search "
         'program. The catalog of operations appends it to the instructions of every operation under every '
         'resource kind it is offered with (`tools/tool_catalog.py`, `_tool_information`), operations with '
         'instructions of their own included. What belongs to one operation alone (its operands, its result '
         "reader) stays in that operation's own instructions; the recipe says how to use what the catalog "
         'already holds, applies to the contract selected, and does not turn a local-only operation into a '
         'remote one. The sections are read again at every call, so the advice is changed by editing the '
         'files, not the code.\n'
         'Circumstance. The advice on how to run something depends on where it runs more than on what it is, '
         'so it is written once for each kind of resource and attached to all. Its advice on forecasting and '
         'launching bears on the choices that commit a large amount of time or resources, which the Episode '
         'must decide to deploy or save; there a forecast of the time helps the decision. Lightweight reads '
         'and bookkeeping may stay immediate.\n'
         'What the sections tell an Episode, which a designer carries into instructions of their own:\n'
         '- Before choosing where to run: state the result wanted, the acceptance rule, input sizes, '
         'algorithm and options, software and database fingerprints, CPU, memory and scratch needed, and '
         'turnaround preferences. What is unknown stays unknown. Readings of a resource expire quickly and '
         'timings of an algorithm slowly: refresh only what is missing or stale and could change the '
         'decision; a cached queue reading does not renew its capture time. Reuse successful setup and '
         'earlier measurements, and keep failed and censored attempts too.\n'
         '- Where: prefer the machine at hand when it is available and big enough for the work plus the '
         "Episode's own coordinating headroom; otherwise weigh the scheduler by queue, staging and setup, "
         'run, collection, uncertainty, the value of the result and node-hours. Conditions on the machine at '
         'hand do not limit a scheduler allocation. Choose a portfolio of allocations that pays queue and '
         'setup once rather than again and again. `compare_routes` is the code form of the first rule (see '
         'the lesson on the route).\n'
         '- Launched and left: a long calculation goes out through the detached launch binding and its '
         'original handle goes back to the parent, which may take another bounded useful action meanwhile. A '
         'long program is never wrapped in the single blocking command, and a call known to block is not '
         'expected to let the parent go on. Each physical attempt is tracked with its reservation, the owner '
         'of its result, its forecast and the next time to look. Looking and parsing are one tool call when '
         'their contracts are known; a child Episode is commissioned only for an investigation that is still '
         'unresolved. A changed queue, time passed without completion, progress or resource pressure updates '
         'the conditional forecast; repeated looks are not independent training examples.\n'
         '- Waiting: compare the marginal expected yield of the ready actions with their real cost. When '
         'none has positive expected net value and a valuable job is pending, schedule a monitor wake rather '
         'than grind or finish early; waiting and looking earn no credit. Scheduler waits go through the '
         "monitor's cron controller; a job on the machine at hand runs in a service tied to the workflow "
         'that owns it, so that workflow stays alive until the job is collected.\n'
         '- By resource. `api`: moving a lookup at a service, or the reading of a saved result, to the '
         "scheduler adds no capacity to that service; keep to the provider's pacing, continuation and "
         'request identity; for an asynchronous service return the original handoff and look at an '
         'informative time; a preparation that depends on it can make its own choice of where to run. '
         '`local`: use the existing reservation and owned service, count the work, the coordination and the '
         "provider's load together, let other windows' load count against availability, keep prepared work "
         'when admission is busy and look again instead of starting a duplicate attempt, release only once '
         'the service is quiet, and keep real elapsed times and terminal failures. `hpc`: read the shared '
         'queue and software readings before asking the scheduler, and ask it only when they are stale or '
         "missing; tell the scheduler's priority apart from its score; freeze the original forecast before "
         'launch; keep the exact job identity, and recover an uncertain submit instead of repeating it; '
         "attach the monitor; collect each unit's original outputs, verify acceptance, and export one final "
         'timing record per physical allocation; reuse the established transport, whose loss calls for '
         "attention and never a new login loop. The `hpc` section names one site's account and folders; a "
         'design for another site writes its own `hpc` file.\n'
         '- Custody: carry the exact contract, operands, output schema and result reader into a scheduler '
         'commission; preparation that needs new code is established and validated before submitting; '
         'original outputs come back through their own reader; credit for operational completion and timing '
         'is kept apart from the credit of the scientific work.\n'
         '- Bound: only machine capacity (CPU, memory, process concurrency) bounds the work. No elapsed-time '
         'limit, timeout wrapper, budget of tokens, turns or actions, or cumulative usage stop is added: '
         "runtime predictions and monitor schedules inform the Episode's credit decision, and an estimate "
         "that is exceeded never kills a calculation. Continuing or stopping is the Episode's own "
         "estimator's, working from credit.\n"
         "The variation for search programs. When the operation's name holds 'blast', 'hmmer', 'phmmer', "
         "'hmmsearch', 'hmmscan' or 'homology', the `homology` section is added on any resource kind. It has "
         'the Episode record what the time depends on: the number and residues of the queries, the count, '
         'residues and version of the target database, the algorithm and options, threads or nodes, the '
         'state of the index, and software and hardware fingerprints; count database acquisition or build, '
         'profile preparation, sharding and merge where they are needed; predict setup apart from the '
         'search, reusing a verified database or environment instead of charging its construction to every '
         'run. hmmscan and hmmsearch take their operands the opposite way round, so they cannot share one '
         'unqualified timing class. It also has the Episode keep query and target identities and the '
         'complete native outputs, no-hit and failed outcomes included: a compact receipt from the scheduler '
         "is an operational record and does not replace the program's own output, the kept grading sheet, or "
         'a newly invented score; the configured result adapter is confirmed before launch. A designer makes '
         'this adjustment for any program whose time is set mainly by the sizes of two inputs and a one-off '
         'preparation, so that its forecast learns from comparable runs; an operation without that structure '
         'needs only the shared sections.\n'
         'Fixed numbers and what is passed over. The three resource kinds and the words that add the search '
         'section are fixed: automatic code choosing which text to attach, taking no decision from an '
         'Episode, which still chooses the resource and the route. Any other resource kind raises '
         "'actual_execution_resource_kind_required'. The words are matched against the operation's name "
         'only; a name with none of them gets the shared sections alone. The sections hold no number: how '
         'long a reading of a resource stays fresh is a setting of the timing memory.\n'
         'The copies. The copy for evolutionary history evidence holds the same `recipe` line for line and '
         'reads the same folder; the catalog imports the copy for sequence homology evidence for every '
         'operation whatever evidence it serves. The folder '
         '`instructions/execution/partner_presence_evidence/` holds the same five sections, differing only '
         'in the name of the scientific workflow whose credit the operational credit is kept apart from; '
         'these two copies read the sections at the top of the folder. The `planning` section names an '
         'operation, `process.execution`, for fetching the recipe, fresh readings and comparable timings.',
 'shows': 'from function_library.instructions.sequence_homology_evidence_execution_guidance import recipe\n'
          "text = recipe('blast.search', 'hpc')\n"
          'print(text.splitlines()[0])\n'
          "print('homology section attached:', 'homology workloads' in text)\n"
          "print('homology section attached to an alignment:', 'homology workloads' in "
          "recipe('sequence.align', 'local'))\n",
 'runs': 'python',
 'seen_in': (('instructions/sequence_homology_evidence_execution_guidance.py',
              '`recipe`: the sections chosen by resource kind and the name test that adds the search '
              'section; this is the copy the catalog imports'),
             ('instructions/evolutionary_history_evidence_execution_guidance.py',
              '`recipe`: the same code, reading the same `instructions/execution/` folder'),
             ('tools/tool_catalog.py',
              '`_tool_information` appends `recipe(name, resource)` to the instructions of every operation '
              'and resource kind'),
             ('records/sequence_homology_evidence_execution_memory.py',
              'the memory of resource readings and measured timings the planning section sends an Episode '
              'to; the copy for evolutionary history evidence differs in where its file is and in which copy '
              'of the resource prediction it imports'),
             ('jobs/hpc_monitoring.py',
              'the cron controller the planning and hpc sections tell an Episode to use for a scheduler '
              'wait')),
 'leads_to': (('instructions/lessons/sequence_homology_evidence_execution_guidance/compare_routes/the_route_is_recommended_not_decided_local_first_on_fresh_sufficient_capacity_and_a_scheduler_named_by_its_account.py',
               'the code form of the rule on where to run, and how a scheduler resource is named'),
              ('records/lessons/sequence_homology_evidence_execution_memory/ExecutionMemory/a_forecast_reads_back_only_attempts_of_the_same_profile_weighted_by_age_and_a_reading_of_a_resource_is_fresh_stale_or_unknown.py',
               'how a reading of a resource is kept and read as fresh, stale or unknown, and which earlier '
               'timings may be carried to a new attempt; the sizes the search section asks for go into the '
               'forecast as features there'),
              ('jobs/lessons/sequence_homology_evidence_hpc_prediction/predict/a_job_is_forecast_before_launch_priced_then_conditioned_as_it_runs.py',
               'the forecast that is frozen before launch, prices the launch and is conditioned as the job '
               'runs'),
              ('jobs/lessons/hpc_monitoring/choose_schedule/when_to_look_again_is_chosen_by_what_a_look_is_worth_and_the_episode_is_parked_between_looks.py',
               'how the monitor wake the sections call for is chosen by what a look is worth and waited on'),
              ('episodes/lessons/gene_annotation/feature_calling/running_slow_work_launched_held_and_learned.py',
               'an example Episode that runs slow work at a service: a child estimates and launches the job '
               'and hands it back, the parent goes on with other work and is held from stopping until the '
               'job is collected, and the measured duration teaches the next estimate'),
              ('jobs/lessons/hpc_campaign/validate_commission/a_commission_fixes_before_the_work_what_counts_and_what_forecasts_are_paid_against_and_holds_no_cap.py',
               'the commission a large scheduler commitment is given, which fixes before the work the '
               'portfolios to choose among, what a useful result is and what forecasts are paid against, and '
               "holds no deadline or budget, as the sections' bound asks"))}
