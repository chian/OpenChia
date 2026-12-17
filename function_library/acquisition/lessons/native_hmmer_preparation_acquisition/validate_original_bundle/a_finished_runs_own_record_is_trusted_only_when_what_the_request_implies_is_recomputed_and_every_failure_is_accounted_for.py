LESSON = {'topic': 'The record a finished run of an outside program sealed about itself is trusted only when what the '
          'request implies is recomputed here and found equal, and every difference between what was asked '
          'and what was observed is matched by a recorded failure; a stricter variant also asks every '
          'failure for the fact that explains it',
 'use_when': "a step must rely on the account an outside program's run left of itself (its command, the "
             'software it ran, the files it was given and wrote, its exit code, its failures), must keep '
             "that account whether or not the run succeeded, and must be able to check it without the run's "
             'folder: before anything is kept, again on every replay, and again at a later step when the '
             'folder is gone',
 'files': ('task.py',),
 'says': 'The point. validate_original_bundle(bundle, plan) is a pure function of the sealed record and the '
         'plan: it reads no file, writes none, and returns a plain copy of the record or raises a contract '
         'error whose code names the first thing that disagrees. Because it needs nothing but those two '
         'values, the same function serves when the capture is taken, on every replay from the store, and, '
         'for the paired-search copy, at a later step that has only the kept record: '
         'records/native_blast_result_publication.py rebuilds the plan from the kept record (the attempt '
         'folder is the parent of its TMPDIR) and calls it again, so every relation between record, request '
         "and command is proved again without touching an original path. Build the check of a run's record "
         'this way, as a function of the record and the request, so that it can be asked again wherever the '
         'record travels.\n'
         'What both copies check. The plan first: its exact fields, an identity of seven non-empty texts '
         'whose request digest is the digest of the requested job, a requested job that passes its own '
         'validator, and a policy that names memory_bytes and scratch_bytes and nothing else. Then the '
         "record against the plan: its exact fields; identity and requested job equal to the plan's; program "
         "and mode equal to the request's; the software's executable, expected digest and declared engine "
         "version equal to the request's; one input row for each operand at its staged place, repeating what "
         'the request declared for it (format, original path, artifact reference, expected digest and size); '
         'each output row a role the request asked for, with the format and relative path it gave, once; '
         'times with a zone, the finish not before the start. The command is not read and trusted, it is '
         'rebuilt: the job is compiled again with the inputs at their staged places and the attempt folder '
         "as the output folder, the environment adds the run's own scratch and cache folders (TMPDIR, TMP "
         "and TEMP to 'tmp', XDG_CACHE_HOME to 'cache'), and the record's argument list and environment must "
         'equal what comes out, so a record whose command was altered after the run cannot pass. Then the '
         'failures, so that a failed run is still a valid record and keeps its partial files, but cannot say '
         'less than happened: a nonzero exit code needs a failure carrying that same code; a run that never '
         'started (no exit code) needs a failure that stopped it; a run that did start may carry no failure '
         'from before it could start, and the software it ran and every input it was given must have '
         'measured as expected; an output the request asked for that the record does not list needs a '
         "failure at the 'outputs' stage naming that role and its path. A record can say 'the program "
         "returned 1 and produced no report'; it cannot say 'returned 1' with no failure, 'ran' on bytes "
         'that were never measured, or leave an output missing without saying so.\n'
         'The variation. The paired-search copy is the lighter one. A record with no failures must be a full '
         'success (exit code 0, the software and every input measured equal to what was expected, every '
         'output present); any non-empty failure code is accepted, and of a failure only its role, the path '
         'of an outputs failure and the exit code of the nonzero-exit failure are checked; a run with no '
         'exit code needs any failure at the software, inputs, staging or execution stage. Inputs are '
         'measured once, one per role. Digests may be in either case and are compared without regard to it. '
         "The attempt id and the attempt folder's derivation are checked when the capture ties the plan to "
         'its target, not in this function, so the later re-check from a kept record does not repeat them.\n'
         'The database-preparation copy adds, and each addition needs its record to carry the facts it '
         'relates:\n'
         '- in the plan, the attempt id must be the digest of the operation key, the attempt folder must sit '
         'beside the execution handle under its fixed name, and neither a supplied operand nor the program '
         'may lie inside the attempt folder;\n'
         '- the recorded operation (the effective settings, defaults included) is compared with the compiled '
         'one (recorded_operation_matches_compiled), and values are compared by the digest of their '
         'canonical text;\n'
         '- inputs are measured twice, as staged and as left at the end, and working copies as they began '
         'and as they ended: an input that changed or is gone at the end, or a working copy declared '
         'unchanging that changed, must have its own failure; where one physical file serves two roles (a '
         'working copy that is also an output) its two measurements must agree;\n'
         "- every failure must be a code of the producer's own table "
         '(tools/native_hmmer_preparation_driver.py _FAILURES), at a stage that code can occur at, with '
         'exactly the detail fields it allows, each of its type, naming a role and an ordinal the request '
         'really has; and some must be explained by the record itself (_validate_preflight_failure): an '
         "unsafe range must be one the request gave, a source-binding mismatch needs the request's source "
         'digests to differ from those its binding names, a layout incompatibility must show a difference '
         "between the producer's declared layout and the one recorded;\n"
         '- the software needs its specific failure when it could not be measured or measured differently, '
         'even if the run never started; a run with no exit code is explained also by a preflight failure, '
         'an unavailable command or a scratch limit;\n'
         "- the machine layout of the run that made the files (the record's native ABI) is checked for its "
         'form only and used only to explain a recorded layout failure; the module docstring says the '
         'recorded layout belongs to that original run, and a later reading never substitutes the current '
         "machine's or reopens the producer to recover it;\n"
         "- repeated operands are kept apart by role and ordinal, in the request's order; digests are "
         'lowercase only.\n'
         'A designer wants the stricter check where the producer measures before and after, keeps working '
         'copies, has a table of the failures it writes, and can refuse a run before it starts for reasons '
         'the record can show (preflight); the lighter one fits a producer whose record holds one '
         'measurement per input and a few ways to fail.\n'
         'Fixed numbers: a digest is 64 hexadecimal characters and a size a whole number from zero, which '
         "define a well-formed record; exit code 0 is the program's own success; the staged places "
         "('inputs/<role>.fa' for the paired-search program; 'inputs/models.hmm', 'inputs/models.hmm.ssi' "
         "and 'inputs/<role>/<ordinal>' for the preparation program) and the folder names 'tmp' and 'cache' "
         "are the producer's layout. None takes a decision of an Episode.",
 'seen_in': (('acquisition/native_hmmer_preparation_acquisition.py',
              'validate_original_bundle, _plan, _validate_failures, _validate_preflight_failure and _has: '
              "the strict variant, every failure held to the producer's table and to the fact that explains "
              'it'),
             ('acquisition/native_blast_acquisition.py',
              'validate_original_bundle and _plan: the lighter variant, one measurement per input and any '
              'failure code'),
             ('forms/native_blast_contracts.py',
              'validate_native_blast_requested_job and compile_native_blast_job: the request validator and '
              'the compiler whose output the paired-search record must equal'),
             ('forms/native_hmmer_preparation_contracts.py',
              'compile_native_hmmer_preparation_job and recorded_operation_matches_compiled: the rebuilding '
              'of the command and operation the preparation record is compared with'),
             ('tools/native_hmmer_preparation_driver.py',
              "_FAILURES, PREFLIGHT_FAILURE_CONTEXT and NATIVE_ABI_FIELDS: the producer's table of which "
              'failures exist, at which stage, with which fields'),
             ('tools/native_blast_driver.py',
              'the producer that writes the paired-search record with the same layout and the same compile '
              'call'),
             ('records/native_blast_result_publication.py',
              '_original_bundle: rebuilds the plan from the kept record and calls the check again without '
              'original paths'),
             ('records/native_record_identity.py',
              "native_record_digest: the digest of a value's sorted, compact JSON text, by which the strict "
              'copy compares')),
 'leads_to': [('acquisition/lessons/native_blast_acquisition/capture_local_bundle/custody_of_a_finished_run_is_taken_once_into_the_store_and_every_later_reading_is_a_check_of_what_was_kept.py',
               'where this check sits: custody of the files the record declares, taken once and replayed '
               'from the store'),
              ('forms/lessons/native_blast_contracts/compile_native_blast_job/the_command_is_compiled_from_the_job_and_a_request_must_equal_its_own_compilation.py',
               "the compiler whose output the record's command must equal, and why a request is the job "
               'compiled again'),
              ('forms/lessons/native_hmmer_preparation_contracts/compile_native_hmmer_preparation_job/the_operation_records_the_effective_settings_of_a_run_including_the_defaults_the_command_does_not_carry.py',
               'what the recorded operation of the stricter copy holds, the defaults the command does not '
               'carry included'),
              ('forms/lessons/native_blast_masking_contracts/validate_original_bundle/the_sealed_record_of_an_attempt_is_accepted_only_against_the_plan_held_outside_it_and_every_absence_carries_its_failure.py',
               'the same check built for other programs, where one function serves the producer and every '
               'later reader'),
              ('jobs/lessons/native_blast_local/prepare_local_blast/pathway_one_attempt_from_its_reservation_to_graded_facts.py',
               'the whole path of one attempt, from its reservation to the graded facts, with the step that '
               'seals this record and the steps that take it into custody and grade from it')]}
