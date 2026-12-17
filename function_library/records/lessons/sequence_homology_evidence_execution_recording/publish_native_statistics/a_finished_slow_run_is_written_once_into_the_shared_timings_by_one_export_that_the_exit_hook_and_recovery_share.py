LESSON = {'topic': 'A finished slow run is summed up as one typed receipt and written once into the timings every '
          'workflow shares, by one export that the exit hook and every retry call; failures and lower bounds '
          'are kept as what they are, and nothing of it is a finding or credit',
 'use_when': 'recording how long slow jobs take so that later runs and other workflows can expect and '
             'forecast their times, where the write can fail or be missed when the job ends, may be '
             "delivered twice or by two paths, and must never cost the job's result or count as progress; or "
             'building that recorder again for another kind of slow job',
 'files': ('task.py',),
 'says': 'The point. Every finished run of a slow program leaves one timing in two stores that every '
         'workflow shares: the per-run history that Episodes are shown snapshots of (`RunHistory`), and the '
         'memory of timings that forecasts learn from (`ExecutionMemory`). The run is summed up once as a '
         'typed receipt (what ran, how it ended, how long, in what state of the resource), and one exporter '
         'writes it to both. The exit hook and every retry end in that same exporter, and both stores ignore '
         'an identical repeat and refuse a changed one, so a run counts once however often and by whichever '
         "path it is exported, and a failure to export never touches the job's result. The module says what "
         'this is: infrastructure data, never scientific evidence or earned credit; the export uses no store '
         'of findings, Episode tree, credit, model or yield estimator. What an Episode is paid for learning '
         'a duration is paid elsewhere (`NativeTimingInformation`).\n'
         '\n'
         'The path, in order.\n'
         '1. Before the job exists, the class of the run is built from what is known of it '
         "(`HomologyStatistics.execution_class_for_query`): the phase, the resource's configured name, the "
         "program's digest, a digest of the parameters (the program, the CPU count, one query, the search "
         "mode, the lifecycle's version, the reference database's digest), the memory and scratch limits, "
         "the CPU count, the query's length in residues as the job would store it, and the reference sizes "
         'when known. No job or registry row is needed, so an Episode can be shown what runs of that class '
         'took while it is still deciding, and a launch, a monitor and a results step derive the same class '
         'by the same constructor. Sizes and CPU are inside the class, so the per-run history never carries '
         'an expectation from one size or allocation to another, and a class of a size or CPU count not yet '
         'run has no history there until such a run has ended (across sizes a time is forecast from the '
         "memory, where sizes are features, or by the curve of `jobs/duration_curve.py`); the query's "
         'letters and any label of what was found are never in it, so different queries of the same size '
         'share timings. `for_job` gives the context the job carries (`NativeStatistics.pending`, capture '
         "state 'not_started', no recovery directory).\n"
         '2. Preparing the job checks the class against the job (`validate_policy`: local backend, duration '
         "measured as the service's wall seconds, the same memory and scratch limits the job runs under), so "
         'a timing is never filed under a class that does not describe how it was taken; it stores in the '
         "job's handle the context, the path of an export file, and the path of the memory file as resolved "
         'then (`ExecutionMemory.configured().path`), so whoever exports later, a recovery included, writes '
         'to the file chosen at launch.\n'
         '3. At dispatch the state of the resource is captured (`NativeStatistics.capture`): the latest '
         'condition the caller has reported for the resource (normal, degraded, unavailable, unspecified). '
         "The condition is the caller's report, not a measurement, and it holds until the caller reports "
         'another: nothing expires it. A run whose condition could not be captured is filed under '
         "'unspecified', beside runs for which no condition was ever reported. A duration is comparable only "
         'with durations taken in the same state, so the state is captured when the run begins and never '
         'inferred when the timing is read later. Capture opens the history without creating it and without '
         "waiting on a lock, and any failure to read gives 'unavailable_before_submission' with no "
         'reference: the run goes on, because a timing is information about a run and never a condition of '
         'running it.\n'
         '4. When the service ends, its exit hook commits the exit first, then calls '
         "`publish_native_statistics(handle)`, which reads the handle, the end record and the program's own "
         'receipt and makes the typed `NativeMeasurement`. The outcome is read from what was observed: '
         "'resource_limit' for an out-of-memory kill or a reported resource failure; 'succeeded' only when "
         "the program's receipt exists, reports no execution failure and a return code of 0; otherwise "
         "'failed', a missing receipt included. No return code is made up. The duration is the difference of "
         'two monotonic clock readings, which means nothing across a restart: when the boot identity at the '
         "end is not the one at the start the duration is 'unmeasured' and its seconds are null, never zero "
         'and never a guess. The per-run history averages only complete durations, so an unmeasured run '
         "counts as an attempt and never as a fast one. The attempt's identity is a digest of the unit, the "
         'boot and the start reading of the clock (the physical dispatch: a repeated read of the same end is '
         "the same attempt, a retry is a new one; never a rounded duration or an Episode's role); its source "
         'identity is a digest of the bytes it was read from. The receipt holds no command, output or '
         'scientific text.\n'
         '5. The one exporter. When the context names a recovery directory, the receipt is first kept there, '
         "written whole, as '<attempt>.measurement.json'; then the per-run history is written "
         '(`RunHistory.record`), then the memory (`ExecutionMemory.import_native_statistic`), and what '
         "became of it is kept beside the receipt as '<attempt>.export.json'. The memory is written only "
         "after the history write succeeded; 'recorded' is given only when both were made, and a second try "
         'after the memory failed repeats the history write harmlessly. Receipt storage that cannot be '
         "written does not stop the writes: the result says recovery_state 'unavailable' and carries the "
         'receipt inside it.\n'
         "6. The memory's write. The bridge makes a profile of what ran (the resource as resource_id and as "
         "hardware, backend 'local', the phase as tool, the program's digest or 'unknown:' and the class "
         'reference, the parameters digest), features (the memory and scratch limits, the CPU threads, the '
         'query and reference sizes, the wall seconds; an unknown size stays None), one metric `work` (the '
         'elapsed seconds, marked censored for a lower bound, and no metric at all when unmeasured), '
         "`success` (None for an unknown outcome, otherwise whether it succeeded), the id 'native:' and the "
         'attempt digest, and as provenance the source digest and the class reference. `record` stores one '
         'final attempt; the check and the insert are one transaction: the same content again changes '
         "nothing, another content under a stored id raises 'physical_attempt_measurement_conflict' and the "
         'first stays. It refuses loudly an attempt with no source, a time or feature that is not a finite '
         'number, a metric it does not know (queue, setup, work, return, cpu_seconds, memory_bytes), and '
         'every measurement goes through `measured_value`: cpu_seconds and memory_bytes must carry the unit '
         'fixed for them (cpu_seconds, bytes) and are never converted, and every value must be a finite '
         'number not below zero and is kept as measured. One bad measurement refuses the whole attempt; '
         'nothing is repaired.\n'
         'What is kept: a failed or cancelled attempt (success False), an attempt whose outcome is unknown '
         '(None), and a measurement that is only a lower bound, marked censored. Each is information for a '
         'forecast: a failure bears on the chance of success, a lower bound says the time is at least this '
         'long and must never be stored as a finished duration. Only the close of an attempt is written; the '
         'polls of a running job never write here. The native exporter itself makes only complete or '
         'unmeasured durations and the outcomes succeeded, failed and resource_limit, so censored '
         'measurements, unknown outcomes and the queue, setup, return and resource metrics come only from '
         "another writer (an attempt on a scheduler, written with `record` and a profile of backend 'hpc').\n"
         "7. What became of the export. `publish_native_statistics` returns one state: 'not_configured' (the "
         "job binds no statistics), 'in_progress' (another process holds the export file's lock, which is "
         'taken without waiting: the hook and a reconstruction after a restart that meet at the same moment '
         "give one writer), 'pending' (no end record yet), 'recorded', or 'unavailable' with a code: "
         "'statistics_history_unavailable' when a store cannot be opened or written (the history is opened "
         'with no wait, so a locked history comes back here instead of making the export wait), '
         "'statistics_identity_conflict' when the history or the kept receipt holds this attempt with other "
         "content, 'statistics_receipt_invalid' when anything read was not as expected (a changed repeat "
         "refused by the memory included). Only 'recorded' and 'unavailable' are written to the job's export "
         "file, which the job's status read returns, so the Episode that launched the job sees whether its "
         "timing was recorded; a reader that sees 'pending' or 'in_progress' asks again later. With an end "
         'record but no program receipt the export records a failed run, because a run that ended without '
         'leaving a receipt did not succeed.\n'
         "8. Retry, two ways into the same exporter. The registry's retry (`recover_statistics` of the "
         "search jobs) calls `publish_native_statistics` again for every submitted job, re-reading the job's "
         'own files; this is the retry for searches, whose context names no recovery directory. Where a '
         'recovery directory is named (the alignments and spreadsheet selections of `ordinary_execution`), '
         '`recover_native_measurement(receipt)` re-reads a kept receipt and runs the exporter again with '
         'what the receipt holds: the store paths, the class, the identities and the condition captured when '
         'the run began. It measures nothing, calls no job and does not capture the present condition, which '
         "would file an old run under today's state; `recover_pending_statistics` calls it for every receipt "
         "not yet 'recorded' before a new expectation is captured. A receipt whose name is not its attempt "
         "digest, or whose fields are not exactly its version's, raises: recovery refuses rather than record "
         'something other than what was measured. A store that is still unavailable, or that holds the '
         'attempt with other content, is no raise: the returned state says so, the receipt stays, and the '
         'next scan tries it again.\n'
         '\n'
         'The variation: three copies of the recorder and three of the memory, one for each kind of '
         "evidence, each imported by its own kind's lifecycle and exit hook. The path above is the same line "
         'for line in all of them; what was adjusted:\n'
         '- Sequence homology recorder: the whole piece, class builder and receipt retry included.\n'
         '- Evolutionary history recorder: the same, and its class builder also refuses a CPU count above '
         "the registry's configured maximum, the bound the registry applies to a job's CPU. Want it where "
         'the registry bounds the allocation, so that a class shown to a deciding Episode is one that could '
         'be run.\n'
         '- Experimental activity recorder: no class builder and no `recover_native_measurement`; its '
         'context is made by `NativeStatistics.pending` from a class the caller brings, and its lifecycle '
         'takes it, captures it and its exit hook exports it. Its exporter still keeps receipts when a '
         'recovery directory is named. It takes the function that writes a receipt whole (`atomic_json`: a '
         'temporary name flushed to disk, renamed, the folder flushed) from `records/native_receipt_file.py` '
         'rather than from the local job module: the same code, so this recorder depends on no job code. '
         'Building a recorder for another kind of job: keep the core (capture the state, make the typed '
         'receipt, export once); add the class builder where the class can be worked out from what the '
         'caller holds before the job exists, so an Episode can be shown what such runs took while deciding; '
         'add the receipt retry where receipts are kept and a later step scans for them.\n'
         "- Memory copies: `record` takes the unit table and `measured_value` from the kind's scheduler "
         'resource module in `jobs/` (sequence homology, evolutionary history) or from '
         '`records/execution_measurement_values.py` (experimental activity, whose lifecycle runs local '
         'jobs); the code is the same, and the forecasting fit and its scoring read each value back through '
         'the same function, so a value is held to the rule it was kept under. Take the checks from a small '
         'values module where a kind has no scheduler code, so its memory depends on no job code. The memory '
         'file when the variable GENE_EPISODE_EXECUTION_MEMORY is not set: '
         "'runs/shared-execution/memory.sqlite3' at the top of the repository for the sequence homology and "
         "experimental activity copies, 'episodes/gene_annotation/runs/shared-execution/memory.sqlite3' "
         'inside the library for the evolutionary history copy; setting the variable makes every copy open '
         'that one file. Workflows share timings only where they open the same file, so put the default '
         'where every workflow that should learn from the others will open it, or set the variable; profiles '
         'keep the attempts of different software apart inside one file.\n'
         '\n'
         "Fixed numbers: none takes a decision from an Episode. The memory's two-second wait for a lock on "
         'its file is a guard on one call; the history opened with no wait and the export lock taken without '
         "waiting keep a hook from waiting on another process; the receipt file's own lock does wait, for a "
         'short local write. The outcome words, duration kinds, capture states and metric names are closed '
         'vocabularies of the stores.',
 'with': ('NativeStatistics', 'NativeMeasurement', 'HomologyStatistics', 'recover_native_measurement'),
 'shows': 'import pathlib, tempfile\n'
          'from function_library.records.sequence_homology_evidence_execution_memory import ExecutionMemory\n'
          "memory = ExecutionMemory(pathlib.Path(tempfile.mkdtemp()) / 'memory.sqlite3')\n"
          "profile = {'resource_id': 'machine-a', 'backend': 'hpc', 'tool': 'search', 'implementation': "
          "'build-1', 'parameters': 'defaults', 'hardware': 'machine-a'}\n"
          "attempt = {'observed_at': 1000.0, 'features': {'query_residues': 300}, 'metrics': {'work': "
          "{'seconds': 42.0, 'censored': True}}, 'success': False, 'provenance': ['receipt-1']}\n"
          "memory.record(attempt_id='a1', profile=profile, observation=attempt)\n"
          "memory.record(attempt_id='a1', profile=profile, observation=attempt)\n"
          'rows = memory.history(profile, now=1000.0)\n'
          "print(len(rows), rows[0]['success'], rows[0]['metrics']['work']['censored'])\n"
          "for attempt_id, changed in (('a1', {**attempt, 'success': True}),\n"
          "                            ('a2', {**attempt, 'metrics': {'memory_bytes': {'value': 4, 'unit': "
          "'GiB', 'censored': False}}})):\n"
          '    try:\n'
          '        memory.record(attempt_id=attempt_id, profile=profile, observation=changed)\n'
          '    except ValueError as error:\n'
          '        print(error)\n'
          'print(len(memory.history(profile, now=1000.0)))\n',
 'runs': 'python',
 'seen_in': (('records/sequence_homology_evidence_execution_recording.py',
              'the whole recorder: `HomologyStatistics` builds the class before the run; `NativeStatistics` '
              'is the context and its capture; `_measurement` and `NativeMeasurement` make the typed '
              'receipt; `_recoverable_export` keeps the receipt, `_export_measurement` is the one write of '
              'both stores; `recover_native_measurement` replays a kept receipt'),
             ('records/evolutionary_history_evidence_execution_recording.py',
              "the same recorder; the class builder refuses a CPU count above the registry's `max_cpu`"),
             ('records/experimental_activity_evidence_execution_recording.py',
              'the same core with no class builder and no receipt retry; `atomic_json` comes from '
              'records/native_receipt_file.py'),
             ('records/sequence_homology_evidence_execution_memory.py',
              '`ExecutionMemory.import_native_statistic` turns the receipt into a profile, features and one '
              '`work` metric without measuring again; `record` writes it once; `configured` gives the file a '
              'job carries'),
             ('records/evolutionary_history_evidence_execution_memory.py',
              'the same memory; its default file is under episodes/gene_annotation/runs/ of the library'),
             ('records/experimental_activity_evidence_execution_memory.py',
              'the same memory; `record` takes its value checks from '
              'records/execution_measurement_values.py'),
             ('records/execution_measurement_values.py',
              '`RESOURCE_UNITS` and `measured_value`: the unit fixed for each resource metric and the '
              'finite, not negative value, handed back unchanged'),
             ('jobs/*_evidence_hpc_resource_prediction.py',
              'the same `RESOURCE_UNITS` and `measured_value` the other two memories import'),
             ('jobs/*_evidence_hpc_prediction.py',
              '`fit` and `quality` read each stored value back through the same `measured_value`'),
             ('records/native_receipt_file.py',
              '`atomic_json`, as the experimental activity recorder takes it'),
             ('jobs/*_evidence_native_lifecycle.py',
              "`prepare_job` checks `validate_policy` and stores the context and the memory's path in the "
              "handle; the dispatch replaces a 'not_started' context by `capture`; the status read returns "
              "the export file as 'statistics_export'"),
             ('jobs/*_evidence_local_job_w*.py',
              'the exit hook: commits the exit, then calls `publish_native_statistics` and catches whatever '
              'it raises'),
             ('jobs/*_evidence_homology_jobs.py',
              '`_submit` takes the context from `for_job`; `recover_statistics` publishes again for every '
              "submitted job, and when a job's handle cannot be read keeps that failure in the job's "
              "'statistics_recovery.json'"),
             ('jobs/ordinary_execution.py',
              'contexts with a recovery directory for alignments and spreadsheet selections; '
              "`recover_pending_statistics` replays every receipt not yet 'recorded'"),
             ('jobs/execution_expectations.py',
              'the class of an assigned job rebuilt by the same constructor the planning classes use'),
             ('calculations/run_statistics.py',
              '`ExecutionClass`, `RunStatistic`, and `RunHistory.record`, which ignores an identical replay '
              'and refuses a changed one; `capture` averages only complete durations'),
             ('jobs/native_timing_information.py',
              'what an Episode is paid for a received duration, apart from both stores; '
              '`record_native_measurement` and `read_measurement` keep the same typed receipt in the '
              "Episode's own store as the provenance of that duration")),
 'leads_to': (('records/lessons/sequence_homology_evidence_execution_memory/ExecutionMemory/a_forecast_reads_back_only_attempts_of_the_same_profile_weighted_by_age_and_a_reading_of_a_resource_is_fresh_stale_or_unknown.py',
               'what the attempts written here are read back for: a forecast that takes only attempts of the '
               'same profile, each weighted by its age, and what a profile too fine or too coarse does to '
               'it'),
              ('calculations/lessons/run_statistics/RunHistory/a_shared_history_of_how_long_runs_take_written_by_infrastructure_and_read_as_frozen_snapshots.py',
               'the other store the same export writes: the exact class runs are kept under, the condition '
               'reported by the caller, and the snapshot an Episode is shown, frozen at its decision'),
              ('jobs/lessons/native_timing_information/record_native_measurement/a_received_run_time_is_kept_read_and_shown_as_a_typed_receipt_apart_from_the_science.py',
               "the other record of the same run, kept in the Episode's own store: read back through its "
               'type, shown in closed fields that say what kind of duration it is, and paid once as '
               'monitoring credit, which these shared stores never are'),
              ('jobs/lessons/sequence_homology_evidence_native_lifecycle/prepare_job/pathway_a_protected_local_run_from_its_reservation_to_its_collected_outcome.py',
               'the life of the job this export hangs on: the handle reserved and written whole before '
               'anything is dispatched, the clock started only at dispatch, and the exit hook that commits '
               'the exit first and then tries each export on its own'),
              ('jobs/lessons/sequence_homology_evidence_homology_jobs/HomologyJobs/a_registry_of_slow_searches_that_episodes_share_by_reference.py',
               "the registry whose searches carry this recorder: it binds each job's context when it "
               'submits, calls the export again for every submitted job, and is where a CPU count is either '
               'refused above max_cpu or only listed for the duration forecasts'))}
