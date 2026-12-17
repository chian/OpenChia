LESSON = {'topic': 'A forecast reads back from the shared memory of timings only attempts of the same profile, newest '
          'first, each weighted by its age; a reading of a resource comes back fresh, stale or unknown; how '
          'fast each kind of fact fades is a setting in seconds',
 'use_when': 'feeding a forecast of how long a job will take (its wait in a queue, its work, its chance of '
             'success) from attempts that many workflows recorded, or deciding where to run from facts about '
             'a resource that change by the minute or the day, where old measurements should count for less '
             'without being deleted and an old reading must not pass for a current one',
 'files': ('task.py', 'yield_estimator.py'),
 'says': 'The point. The memory of timings is read for one decision: what to expect of a job about to be '
         'chosen. `history(profile, now=)` gives the attempts of exactly the same profile, newest first, '
         'each measurement weighted by its age, in the shape the forecasting fit takes (features, metrics '
         "with `censored` and `weight`, `success`, a row `weight`, provenance, and an id 'shared:' and the "
         'attempt id), so the rows can be handed to the fit as they are, each one training case beside the '
         "caller's own record of the same job. `latest(resource, kind, now=)` gives the newest reading of a "
         "resource's state as 'fresh' (with its data), 'stale' (its reference, age, time and source, and no "
         "data) or 'unknown' (nothing read, or no memory file yet). Old things count for less, or are "
         "refused as current, and nothing is deleted: the module's words are that observations expire and "
         'original receipts do not.\n'
         '\n'
         'What makes two attempts comparable: the profile. It is exactly six non-empty text fields, '
         "resource_id, backend ('local', 'hpc' or 'api'), tool, implementation, parameters and hardware; "
         '`validate_profile` returns it in canonical form and raises '
         "'explicit_execution_compatibility_profile_required' for anything else, an extra field included. "
         'Attempts pool when their profiles have the same digest, whatever the order of the keys. The '
         "function's own words: the profile holds the hard compatibility boundaries; sizes and allocation "
         'belong in features; the fingerprints must be known before expected work times are carried from one '
         'attempt to another; the labels describe software and hardware, never a result of the work. So the '
         'sizes of a job (query and reference sizes, memory and scratch limits, CPU threads) are features, '
         "which the fit regresses on when its specification names them: within one profile a job's size "
         'moves its forecast, and jobs on different inputs with the same software, parameters and hardware '
         'share timings. A profile too fine (a size, a date, a result in it) never pools and the memory '
         'never learns; one too coarse (versions or hardware left out) pools unlike jobs. `profiles(tools=)` '
         'lists the profiles that have attempts in the window, newest first, with when each was last '
         'measured and how many attempts it has, so a caller finds a profile that exists instead of guessing '
         'its fingerprints. For work on a scheduler the profile is checked against the commission: '
         "`validate_commission` requires that an `execution_profile` be backend 'hpc' and that its "
         "resource_id be the resource's identity as `resource_identity` gives it (for a scheduler account, "
         'one identity, so every workspace using it shares its memory).\n'
         'The same run is grouped two ways. The export that writes this memory writes the per-run history '
         'too, and that history groups by the exact class, sizes and CPU inside it, and averages complete '
         'durations of like runs; this memory moves the sizes into features for a fit. Exact grouping serves '
         'where an Episode is shown plain averages of runs just like the one it is weighing; the profile '
         'with size features serves where a forecast is to carry across sizes. One thing the bridge from the '
         "native receipt does: the profile's parameters are the class's parameter digest, and the class of a "
         'search puts the CPU count into that digest, so native searches run with different CPU counts land '
         'in different profiles, although the CPU count is also a feature.\n'
         '\n'
         "How old attempts count. A read takes the attempts in the policy's window (90 days unless set), and "
         'each measurement weighs 2 to the power of minus its age over the half-life of its kind: as old as '
         "its half-life it counts half, twice as old a quarter. A measurement older than its kind's window, "
         "or dated after `now`, is left out of the row; the row's own weight is its age over the half-life "
         'of job times. An attempt whose measurements have all aged out is still returned, with no metrics, '
         'when its success is known, because the outcome still bears on the chance of success; it is dropped '
         'when its success is unknown too.\n'
         'Two reads. The ordinary read takes the attempts of the exact profile, for the work itself. '
         "`queue_only=True` takes every attempt on the profile's resource, whatever profile it ran under, "
         'over the shorter window for queue measurements, keeps only the `queue` measurement and gives '
         '`success` None: the wait in a queue is learned from all work that waited on that resource.\n'
         '\n'
         'Readings of a resource. `observe(resource, kind, data, observed_at=, provenance=)` keeps one '
         "reading of kind 'capacity', 'queue' or 'inventory' with the time it was taken and where it came "
         "from, and returns its reference, 'resource:' and the digest of the whole reading; the same reading "
         "again is one row, and a reading with no source is refused. A reading is 'fresh' while its age is "
         "within the policy's seconds for its kind; after that `latest` gives its age and source but not its "
         'data, so a stale reading cannot be used by mistake as a current one, and its age tells how long '
         'since it was true. A choice between the machine at hand and a scheduler turns on facts like free '
         'capacity that change quickly: the route comparison (`compare_routes`) accepts a route only when '
         "its capacity state is 'fresh' and otherwise says to refresh capacity; the three states of `latest` "
         'are the words of that test.\n'
         'No file of the library calls `history`, `profiles`, `observe` or `latest`, and none joins `latest` '
         'to `compare_routes` or `history` to the fit: a design that forecasts from this memory writes those '
         "calls. Before rows of the memory and the caller's own rows of the same job train one fit, the "
         "physical job is recognised so that it trains once (see `leads_to`). Workflows read each other's "
         'timings only where they open the same file (see the lesson on writing).\n'
         '\n'
         'The forgetting policy. `ForgettingPolicy` holds seven numbers of seconds, each positive and '
         'finite. Readings expire: capacity after 15, queue after 120, inventory after 86400 (a day). '
         'Measurements fade: job times over a window of 90 days with a half-life of 14 days; the wait in a '
         'queue over 7 days with a half-life of one day, so a queue measurement loses half its weight in a '
         'day where a time of work does in two weeks. `ExecutionMemory(path, policy={...})` changes any of '
         'them by name; a name that is not one of the seven raises. They are settings of how fast each kind '
         'of fact changes on the resources in use and how much recent attempts weigh against old ones: '
         'shorter numbers follow a change quickly and rest on fewer attempts, longer ones give steadier '
         'forecasts and notice a change later. No decision of an Episode is taken by them: it decides from '
         'the forecast and can ask for a new reading.\n'
         'Other fixed numbers: one read holds at most 2000 attempts (the fit refuses more than 2000) and a '
         'list of profiles at most 128, 32 unless asked; these are sizes of one read and the caller may ask '
         'for fewer. The 512 characters of a profile field are a guard on the size of a label. With no '
         'memory file yet, every read returns nothing and creates no file. None of these takes a decision '
         'from an Episode.\n'
         '\n'
         'The three copies of the memory, one for each kind of evidence, read the same way; they differ only '
         'in where `record` takes its value checks and in their default file (see the lesson on writing).',
 'with': ('validate_profile', 'ForgettingPolicy'),
 'shows': 'import pathlib, tempfile\n'
          'from function_library.records.sequence_homology_evidence_execution_memory import ExecutionMemory\n'
          "memory = ExecutionMemory(pathlib.Path(tempfile.mkdtemp()) / 'memory.sqlite3')\n"
          "profile = {'resource_id': 'machine-a', 'backend': 'local', 'tool': 'search', 'implementation': "
          "'build-1', 'parameters': 'defaults', 'hardware': 'machine-a'}\n"
          'day = 86400.0\n'
          'for n, age in enumerate((0, 14, 28)):\n'
          "    memory.record(attempt_id=f'a{n}', profile=profile, observation={'observed_at': (100 - age) * "
          'day,\n'
          "        'features': {'query_residues': 300 + n}, 'success': True, 'provenance': "
          "[f'receipt-{n}'],\n"
          "        'metrics': {'work': {'seconds': 40.0 + n, 'censored': False}, 'queue': {'seconds': 5.0, "
          "'censored': False}}})\n"
          'for row in memory.history(profile, now=100 * day):\n'
          "    print(row['id'], {name: round(item['weight'], 3) for name, item in row['metrics'].items()})\n"
          "other = {**profile, 'tool': 'align'}\n"
          'print(len(memory.history(other, now=100 * day)), len(memory.history(other, now=100 * day, '
          'queue_only=True)))\n'
          "memory.observe('machine-a', 'capacity', {'free_cpus': 8}, observed_at=100 * day, "
          "provenance='probe')\n"
          "print(memory.latest('machine-a', 'capacity', now=100 * day + 10)['state'], "
          "memory.latest('machine-a', 'capacity', now=100 * day + 60)['state'])\n"
          'try:\n'
          "    memory.history({**profile, 'query_residues': '300'}, now=100 * day)\n"
          'except ValueError as error:\n'
          '    print(error)\n',
 'runs': 'python',
 'seen_in': (('records/sequence_homology_evidence_execution_memory.py',
              '`history`, `profiles`, `observe`, `latest`, `validate_profile` and `ForgettingPolicy`: the '
              'reads, what is comparable, and the seconds of fading'),
             ('records/evolutionary_history_evidence_execution_memory.py',
              'the same reads, profile and policy'),
             ('records/experimental_activity_evidence_execution_memory.py',
              'the same reads, profile and policy'),
             ('records/*_evidence_execution_recording.py',
              'the export that writes what these reads return; the class of a search puts the CPU count into '
              'the parameter digest the profile takes'),
             ('records/execution_measurement_values.py',
              'the check every value read back passed when it was written'),
             ('jobs/*_evidence_hpc_prediction.py',
              "`fit` takes the rows as `history` gives them, reads the row's and each metric's `weight`, and "
              'refuses more than 2000 observations'),
             ('jobs/*_evidence_hpc_resource_prediction.py',
              "`physical_attempt_key`: one physical job recognised across a shared row and the caller's own "
              'row'),
             ('jobs/hpc_campaign.py',
              "`validate_commission`: an `execution_profile` must be backend 'hpc' on the commission's "
              'resource'),
             ('instructions/*_evidence_execution_guidance.py',
              '`resource_identity`, the workspace-independent resource name a scheduler profile carries; '
              "`compare_routes`, which accepts a route only with a 'fresh' capacity state"),
             ('calculations/run_statistics.py',
              "`ExecutionClass`: the per-run history's exact grouping, sizes inside it, set against the "
              "profile's sizes-as-features")),
 'leads_to': (('jobs/lessons/sequence_homology_evidence_hpc_prediction/predict/a_job_is_forecast_before_launch_priced_then_conditioned_as_it_runs.py',
               'the whole path this memory is the first step of: from the attempts kept when a job closes to '
               'a model, a launch priced before it happens, a forecast conditioned while the job runs, and '
               'its score on cases set aside'),
              ('jobs/lessons/sequence_homology_evidence_hpc_prediction/fit/a_job_forecast_learns_from_a_stated_prior_and_measurements_that_say_what_they_are.py',
               'how the rows `history` hands back move a forecast (each weight entering as extra noise, a '
               'censored time as a lower bound), and how one physical job is recognised so that a shared row '
               "and the caller's own row of it train only once"),
              ('records/lessons/sequence_homology_evidence_execution_recording/publish_native_statistics/a_finished_slow_run_is_written_once_into_the_shared_timings_by_one_export_that_the_exit_hook_and_recovery_share.py',
               "how the attempts read here were written, once at a job's close by one export that every "
               'retry shares, and which file each copy opens by default, since workflows share timings only '
               'through the same file'),
              ('instructions/lessons/sequence_homology_evidence_execution_guidance/compare_routes/the_route_is_recommended_not_decided_local_first_on_fresh_sufficient_capacity_and_a_scheduler_named_by_its_account.py',
               'where the fresh, stale or unknown state of `latest` is read: a route whose capacity reading '
               "is not fresh is named not eligible with the action 'refresh_capacity', and a scheduler's "
               'resource_id is named by its account so its timings stay under one name'),
              ('calculations/lessons/run_statistics/RunHistory/a_shared_history_of_how_long_runs_take_written_by_infrastructure_and_read_as_frozen_snapshots.py',
               'the other grouping of the same runs, an exact class with the sizes inside it, and how an '
               'Episode is shown a snapshot of it frozen at its decision: the design for showing plain '
               'averages of runs just like this one rather than a forecast across sizes'))}
