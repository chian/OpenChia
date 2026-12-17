LESSON = {'topic': 'One utility command is declared once as a job, and the request, the plan of the attempt, the '
          'sealed record and the captured record are each held to that job and never to their own account of '
          'it',
 'use_when': 'designing the records around one run of an outside command on this machine (preparing or '
             'inspecting a sequence database), where a reader that comes after the run must be able to prove '
             'from records kept apart from the process that made them what ran, what it read and what it '
             'left',
 'files': ('task.py',),
 'says': 'The path, step by step, and the file where each is made.\n'
         '1. The job (validate_native_blast_utility_job) is the one declaration. It is pure: files are '
         'named, never opened.\n'
         '2. The request (requested_job_from_native_blast_utility, '
         'validate_native_blast_utility_requested_job) is the job with the command compiled from it, and is '
         'refused unless it equals its own recompilation. The execution records admit it only for a local '
         'resource.\n'
         '3. The plan (validate_native_blast_utility_plan) reserves the attempt before anything runs: its '
         'identity, its directory, its allowance of memory and scratch, and the command compiled with the '
         'paths of that directory.\n'
         '4. The run itself is not in this file, whose records are producer custody records that, in its own '
         "words, 'do not add a utility parser or scoring policy'. What the run leaves is a sealed record "
         '(bundle.json in the attempt directory).\n'
         '5. The sealed record (validate_native_blast_utility_bundle(bundle, plan)) is accepted only against '
         'the plan held outside it.\n'
         '6. The execution records (records/practical_execution_records.py) take the saved evidence of an '
         'attempt: they validate the plan, then the sealed record when there is one, and require its digest '
         "to be the one saved. They count the attempt's files as outputs only when the process ended with "
         'return code 0, the sealed record shows the command started and the writer closed and the inventory '
         'complete with no failure, and a file carries a digest and is marked complete.\n'
         '7. The captured record (validate_native_blast_utility_capture, in '
         'forms/native_blast_utility_capture_contracts.py) holds the plan, the sealed record when it was '
         'validated, and a row for each file captured. It refuses measurements where the sealed record was '
         'not validated, and an input or database row counts as original only where what was measured equals '
         'what was expected of it.\n'
         'What the steps share: all are pure and read no file (the producer measures files and writes what '
         'it measured into the sealed record); each later step recomputes from the job rather than trusting '
         "the earlier record's account; comparisons are by native_blast_digest of the whole value. The same "
         'path holds for the preparation and the VDB families, which add list files and copies of databases '
         '(preparation) and an offline execution (VDB) to the job and to the sealed record.\n'
         'Use this path for one command whose effect is a prepared database or a read of one, run locally. A '
         'search of sequences against a database, whose report is what is wanted and which may run on a '
         'cluster, has the same design in its own forms (see leads_to).\n'
         'Fixed numbers: none on the path; those of each step are in its lesson.',
 'seen_in': (('forms/native_blast_utility_contracts.py',
              'steps 1 to 5: the job, the request, the plan and the sealed record'),
             ('records/practical_execution_records.py',
              'step 6: the request is admitted for a local resource; _validate_utility_validation and '
              '_utility_completed_outputs hold the saved evidence to the plan and the sealed record'),
             ('forms/native_blast_utility_capture_contracts.py',
              'step 7: validate_native_blast_utility_capture; an input or database row is original only '
              'where measured, staged and expected agree'),
             ('records/native_blast_utility_materializations.py',
              "the preparation family's job checks, command, path maps and the tail of its sealed record"),
             ('jobs/native_blast_vdb_utility_execution.py',
              "the VDB family's offline execution, compiled from this module's command and environment"),
             ('tools/native_blast_vdb_utility_context.py',
              "the VDB family's database operands and the request for its context")),
 'leads_to': (('forms/lessons/native_blast_utility_contracts/validate_native_blast_utility_plan/the_plan_of_one_attempt_fixes_its_identity_directory_paths_environment_and_files_before_it_runs.py',
               'step 3 in full: the attempt named by digests, given a directory of its own, with its paths '
               'and environment fixed and nothing supplied lying where it writes'),
              ('forms/lessons/native_blast_masking_contracts/validate_original_bundle/the_sealed_record_of_an_attempt_is_accepted_only_against_the_plan_held_outside_it_and_every_absence_carries_its_failure.py',
               'step 5 in full: the sealed record accepted only against the plan held outside it, every '
               'absence carrying a failure that names it'),
              ('forms/lessons/native_blast_utility_contracts/validate_native_blast_utility_job/one_job_is_declared_once_and_every_record_after_it_is_held_to_its_compilation_never_to_its_own_account.py',
               'the same path for a search against a database'))}
