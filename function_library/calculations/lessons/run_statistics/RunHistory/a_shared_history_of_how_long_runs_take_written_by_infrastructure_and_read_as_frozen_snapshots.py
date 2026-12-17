LESSON = {'topic': 'A shared history of how long each exact kind of run took: infrastructure writes it, the caller '
          "reports the resource's condition, and an Episode is shown a snapshot frozen at its decision that "
          'describes and never forecasts',
 'use_when': 'Episodes launch or follow slow runs (a search, an alignment, a download, a selection from a '
             'large file), how long comparable runs took is to be learned across every run and session and '
             'shown to the decision whether to launch, wait or do something else, and the Episodes must not '
             'be able to write that evidence, relabel it, or have it change under a decision already made',
 'files': ('task.py',),
 'with': ('ExecutionClass', 'ExpectationReader'),
 'says': 'One file, whose path the caller supplies and every run shares, keeps how long each exact kind of '
         'run took; the module has no default path. Four parts touch it and each owns one step. (1) Before a '
         'run, the code that configures it builds its ExecutionClass, the key the history is kept under. (2) '
         'The infrastructure that measured the physical run writes one RunStatistic with RunHistory.record '
         '(the write step has its own lesson); the caller, never an Episode, reports the condition of the '
         'resource with RunHistory.set_condition. (3) When a decision is about to be made, '
         'RunHistory.capture freezes what the history holds for that class into a snapshot with a reference. '
         '(4) The snapshot is read through RunHistory.reader(ref), an ExpectationReader. The module imports '
         'no Episode tree, no store of findings, no controller and no model, keeps no result text, and holds '
         'execution statistics only: never credit and never the yield history of an Episode.\n'
         '\n'
         'The key: an exact class. ExecutionClass is a frozen record of what is known of a run before it '
         'starts: phase and backend, a configured resource name, digests of the implementation and of the '
         'parameters, memory and scratch limits (both must be given), threads, the sizes of the query and of '
         'the reference (residues, records), whether the reference must be downloaded, how the duration is '
         'measured, and an optional wall_seconds, which no builder in the library sets. Its ref hashes every '
         'field, so two runs share statistics exactly when every field is equal; nothing is pooled or '
         'carried across sizes, hardware or settings, because a size or an allocation measured once does not '
         'stand for another. It is built from what decides the cost and never from what the run is about: '
         'the code that builds it leaves out the sequences, gene labels, sheet names and filter values and '
         'keeps only their sizes in bytes or residues, so runs on different subjects with the same '
         'characteristics share statistics and nothing private to the work crosses into the shared file. A '
         'field left null means unrecorded and is never taken as matching a known value. The phases are a '
         'closed table with one backend each (reference_acquisition over https; protein_homology_search, '
         'pairwise_sequence_alignment and spreadsheet_selection local), and a new phase is added only with '
         'its own statistical contract; anything outside the closed values is refused when the class is '
         'made, so a malformed key never reaches the history.\n'
         '\n'
         "The condition: the caller's report. set_condition stores one report of a resource: a state "
         '(unspecified, normal, degraded, unavailable), a reason (operator_report, outage, maintenance, '
         "recovered) and the UTC time, with no free text, identified by the caller's operation digest (the "
         'same operation and content returns the same reference; other content under it is refused). '
         'current_condition gives the latest report, or unspecified with no reference when there is none, '
         'and unspecified is not normal. A report cancels no work and rescores no Episode, and it has no '
         "expiry: it stands until the caller publishes a recovery or another condition. It is the caller's "
         'explicit information and is never inferred by the code that measures; statistics are grouped by '
         'it, so what runs took while the resource was degraded is kept apart from what they took when it '
         'was normal. No code in the library calls set_condition, so every attempt the library records is '
         'grouped as unspecified until a caller reports a condition. The recording code reads the condition '
         'before it releases a run; when it cannot, it keeps the condition unknown and launches the run '
         'anyway: a report of an outage is evidence for a decision, never a gate on it.\n'
         '\n'
         'The snapshot: frozen, descriptive. capture reads the current condition and the history of that '
         'exact class in one transaction and groups the attempts by the condition each began under and by '
         'outcome. Each group holds the number of attempts; how many were complete and the mean, minimum and '
         'maximum of the complete durations only; how many were lower bounds and the largest; how many were '
         'unmeasured. The snapshot also holds the class, the sequence number it reaches, the current '
         'condition and the name of its method. Its reference hashes its whole content: a history of that '
         'class that has grown, or a condition of its resource newly reported, gives a new snapshot (runs of '
         'other classes change nothing); an earlier one never changes. A class with no history gives a valid '
         'snapshot with no groups. The figures describe the complete durations of the exact class, condition '
         'and outcome; they are not a calibrated remaining-time forecast, not a prediction interval and not '
         'a policy of whether to go on; one sample gives one duration and no spread. Censored and missing '
         'times are counted apart so they cannot enter a mean as finished runs of no length, and failed runs '
         'are a group of their own so their times do not enter the mean of successes. What to do with the '
         "figures is the decider's.\n"
         '\n'
         'The reading: bound to the references supplied. ExpectationReader opens the file read-only and '
         'gives back a snapshot only if its reference is among those it was given; it cannot write, cannot '
         'name another class and cannot move to a newer snapshot. RunHistory is never given to an Episode, '
         'and in the library no Episode holds a reader either: '
         'jobs/execution_expectations.capture_execution_scopes, called by code for the classes the caller '
         "bound to an Episode's type (or for the one call an Episode proposes, through the optional "
         'execution.estimate tool), captures each snapshot, reads it through the reader and hands back the '
         'reference with the data, so the decision and the snapshot it saw can be journaled together and '
         'replayed. A missing or unreadable history comes back as unavailable with no snapshots: missing '
         'context for the Episode, never a zero duration, never a reason to stop its chosen work, and never '
         'a new history created at a missing path.\n'
         '\n'
         'Circumstance. Build this where the decision that uses run times commits a large amount of time or '
         'resources that the decider must choose to deploy or save (a long job on a shared machine), and '
         'where the times are measured by infrastructure that sees the physical run rather than by the '
         'Episode that wanted it. Where a decision does not turn on how long something takes, the snapshot '
         'need not be shown. Keep the same split wherever an Episode is shown statistics of work: the writer '
         "is not the Episode's; the reader is bound to given references; code freezes the evidence at the "
         'moment of the decision.\n'
         '\n'
         'Opening and writing. RunHistory(path) creates the file and its four tables. RunHistory(path, '
         "create=False) opens an existing file and fails with the database's own error unless all four "
         'tables are there, so a consumer never initializes a missing history or adds these tables to '
         "another database. busy_timeout_seconds is how long a write waits for another writer's lock; the "
         'recording code passes 0 so that native work is never held back, and a locked history becomes a '
         "failed export ('statistics_history_unavailable') written to the run's export file, which the "
         "library's recovery passes (the job registries' recover_statistics, recover_pending_statistics for "
         'ordinary calls) export again later. Every write is one transaction begun with BEGIN IMMEDIATE, so '
         'a check and the append that follows it cannot be split by another writer.\n'
         '\n'
         'When another design is right. An exact class gives a run of a new size no history until a run of '
         'that size has finished, so where sizes rarely repeat the exact class seldom has a history to show. '
         'The library prices such jobs across sizes with a curve fitted to measured jobs '
         '(jobs/duration_curve), and the same export also feeds a second store (records/*_execution_memory) '
         'where sizes are features of a fit and attempts are weighed by age. Where the only expectation is '
         "the Episode's own earlier goes, no shared history is needed.\n"
         '\n'
         'Fixed numbers: none that take a choice from an Episode. The table of phases and backends, the '
         'lists of states, reasons, reference states and duration measures, the 192-character limit of a '
         'resource name and the 64-hex digests are validity requirements of the form, so that the shared '
         'file holds only closed data. The busy timeout is a setting the caller chooses for the case. The '
         'mean is a plain average inside automatic code; the decision to act on it is not taken here.',
 'shows': 'import dataclasses, os, tempfile\n'
          'from function_library.calculations.run_statistics import ExecutionClass, RunStatistic, '
          'RunHistory\n'
          '\n'
          "scope = ExecutionClass(phase='pairwise_sequence_alignment', backend='local', "
          "resource_id='local-development',\n"
          "                       implementation_sha256=None, parameters_sha256='0' * 64, memory_bytes=1, "
          'scratch_bytes=1,\n'
          '                       cpu_threads=None, query_residues=10, reference_residues=10, '
          'reference_records=1,\n'
          "                       reference_state='available')\n"
          'assert dataclasses.replace(scope, query_residues=11).ref != scope.ref\n'
          '\n'
          "def stat(n, kind, seconds, outcome='succeeded'):\n"
          "    return RunStatistic(attempt_sha256=str(n) * 64, source_sha256='a' * 64,\n"
          "                        observed_at='2026-01-01T00:00:00+00:00', outcome=outcome, "
          'duration_kind=kind,\n'
          '                        elapsed_seconds=seconds, condition_ref=None)\n'
          '\n'
          'directory = tempfile.TemporaryDirectory()\n'
          "history = RunHistory(os.path.join(directory.name, 'history.sqlite'))\n"
          "history.record(scope, stat(1, 'complete', 4.0))\n"
          "history.record(scope, stat(2, 'complete', 6.0))\n"
          "history.record(scope, stat(3, 'unmeasured', None, 'unknown'))\n"
          'ref = history.capture(scope)\n'
          "history.record(scope, stat(4, 'complete', 50.0))\n"
          'reader = history.reader(ref)\n'
          "groups = {group['outcome']: group for group in reader.get(ref)['statistics']}\n"
          "assert groups['succeeded']['mean_seconds'] == 5.0\n"
          "assert groups['unknown']['mean_seconds'] is None and groups['unknown']['unmeasured_count'] == 1\n"
          'assert history.capture(scope) != ref\n'
          'try:\n'
          "    reader.get('execution_expectation_' + '0' * 64)\n"
          'except ValueError as error:\n'
          "    assert str(error) == 'execution_expectation_not_in_supplied_context'\n"
          'reader.close()\n'
          'history.close()',
 'runs': 'python',
 'seen_in': [('calculations/run_statistics.py',
              'ExecutionClass is the key (its ref hashes every field), RunHistory.set_condition and '
              "current_condition the caller's report, RunHistory.capture the freezing, ExpectationReader the "
              'read-only window bound to given references'),
             ('jobs/ordinary_execution.py',
              'alignment_class and spreadsheet_class build the class of an ordinary native call from the '
              'bound arguments, leaving out the sequences and the sheet contents and keeping their sizes'),
             ('records/sequence_homology_evidence_execution_recording.py',
              'HomologyStatistics.execution_class_for_query builds the class of a search from the query '
              'bytes and the configuration; NativeStatistics.capture reads the current condition before the '
              'run with a zero busy timeout; _export_measurement writes through a history opened with '
              'create=False'),
             ('records/*_evidence_execution_recording.py',
              'the copies for the other kinds of evidence use the history the same way'),
             ('jobs/execution_expectations.py',
              'capture_execution_scopes opens the history with create=False, captures and reads one snapshot '
              'for each class, and returns the references with the data, or unavailable when there is no '
              'history'),
             ('tools/sequence_homology_evidence_tools.py',
              '_estimate_native and the execution.estimate contract: the class of the call an Episode '
              'proposes is captured and returned as an optional piece of information, not a scheduling '
              'decision')],
 'leads_to': (('calculations/lessons/run_statistics/RunStatistic/one_attempt_is_recorded_once_with_its_unknowns_kept_and_the_condition_it_began_under.py',
               'the write step: one row for each physical attempt, its unknowns kept, and the condition it '
               'began under'),
              ('jobs/lessons/duration_curve/fitted/an_expected_duration_learned_from_the_jobs_measured_before.py',
               "the caller side of the freezing (which classes an Episode's type is given, what it gets when "
               'there is no history, what goes into the class of an ordinary call), and the other design, '
               'where durations are priced across sizes by a fitted curve'),
              ('records/lessons/sequence_homology_evidence_execution_recording/publish_native_statistics/a_finished_slow_run_is_written_once_into_the_shared_timings_by_one_export_that_the_exit_hook_and_recovery_share.py',
               'the recording side: the class built before the run, the condition captured at dispatch, and '
               'the one export into both stores'),
              ('records/lessons/sequence_homology_evidence_execution_memory/ExecutionMemory/a_forecast_reads_back_only_attempts_of_the_same_profile_weighted_by_age_and_a_reading_of_a_resource_is_fresh_stale_or_unknown.py',
               'the second store the same export feeds, read back for a forecast with sizes as features and '
               'old attempts weighted by age'))}
