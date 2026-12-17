LESSON = {'topic': 'Running one attempt of an outside program at most once: reserve it exactly and start nothing, '
          'record before and seal after, and treat anything begun but not sealed as uncertain, never as a '
          'reason to run again',
 'use_when': 'an Episode selects an outside program whose run costs much or changes data, a crash, a restart '
             'or a second call must all lead back to the same attempt, and a second run must never happen or '
             'be taken for the first; an action with side effects that must be known afterwards as done, '
             'unfinished or never begun',
 'files': ('task.py', 'episode.py'),
 'says': 'The point. At every layer something is written down before the work and sealed after it, the '
         'identity of the work is computed from what the work is, and anything with a record before and no '
         "seal after is uncertain: it is reported, never answered by running again. The code's own reasons: "
         'a killed program can leave an unsealed attempt, and that uncertainty never permits another '
         'invocation of the selected command; missing evidence never licenses a replacement physical '
         'identity; no exactly-once recovery from lost evidence is claimed. Use it where a repeated run '
         'would do harm or cost (starting a job twice, a second result that could be mistaken for the '
         'first); where an action is safe to repeat it is more than is needed. \n'
         '\n'
         "The same rule at four places. (1) The Episode's action. PracticalState has no executor on purpose. "
         'The caller calls begin(operation_key, tool, arguments) before it acts and finish(operation_key, '
         'outcome, validations, context_after) after; each writes one record that is never replaced. An '
         'intent with no receipt is uncertain work for the caller to reconcile: reading or replaying it '
         'never repeats the side effect, and begin refuses any new action while it stands '
         '(practical_unfinished_intent_requires_reconciliation). Each action has an explicit operation key: '
         'begin with a key already used and the same tool and arguments acts on nothing and returns what '
         "happened ('completed' with its receipt, or 'pending' with its intent); the same key with another "
         'tool or other arguments is a conflict; finish given the same outcome, validations and context '
         'again returns the original receipt and a different one is refused. No new action begins once the '
         'assignment is complete. The state belongs to one run and one Episode, both named (no default), and '
         'to one assignment whose baseline validations are frozen when the state is made: they cannot be '
         'given again later, a baseline outcome that already holds a requested_job fact is refused, and a '
         'folder holding intents or receipts but no manifest is never adopted as a fresh state. (2) The '
         'reservation. prepare_local_blast(state, operation_key, root=, policy=) writes everything that '
         'identifies one attempt and starts nothing: selection and dispatch belong to the Episode and the '
         'job lifecycle, and reading or preparing the reservation never starts, retries or grades work. The '
         'identity is computed, not chosen: the attempt id is the digest of the operation key, the requested '
         'job is stored with its digest, and the root must equal <workspace>/.episode-operations/<digest of '
         'run and Episode>/<digest of the operation key>, so one operation key is always one folder and '
         'asking again finds the same attempt. The plan is checked by the plan validator of the program that '
         'will run it, so what is reserved is exactly what the program will accept. It writes the plan and '
         "invoke.json, then has the lifecycle's prepare_job publish the handle native.json last, for a "
         'command that runs the program on the plan with a small fixed environment (the library on the path, '
         'no bytecode, the temporary and cache folders inside the root); the lifecycle dispatches that '
         'handle once. When the handle is missing but a plan, an invoke file or the attempt folder exists, '
         'it raises native_blast_missing_reservation_execution_uncertain and prepares nothing; a new '
         'selected repair reserves a different operation key explicitly. A repeated call with the same '
         'reservation writes nothing new and returns the same handle, after reading the whole reservation '
         'back (local_blast_plan). (3) The attempt folder. The program claims its folder by creating it '
         '(mode 0o700), which fails if it exists, and its first write is the owner record, which is the '
         "plan. It makes the inputs, tmp and cache folders, checks the program file's digest, copies each "
         'input and checks its size and digest, and runs the one command with no standard input only if '
         'nothing has failed so far. A fault in any of these steps (a missing input, a digest that differs, '
         'the scratch limit, a command that cannot start or exits nonzero) becomes a failure row (stage, '
         'code, role, details) and the bundle is sealed all the same: bundle.json, naming every input and '
         'output with its size and digest, is written last and once, and its existence is the seal. The '
         "program's exit status is 1 when the bundle holds failures and 0 when it holds none. (4) A second "
         'start. Started again on a folder that exists, the program never runs the command again: the owner '
         'record must be a plain file equal to the plan (otherwise attempt_not_exclusively_owned or '
         'attempt_identity_conflict); no bundle means the earlier run ended without sealing, and it raises '
         'unsealed_attempt_execution_uncertain; a bundle whose identity or request differs from the plan '
         'raises sealed_manifest_identity_conflict; a sealed bundle is returned after its files are checked '
         'against the sizes and digests it records. The capture step afterwards reopens the reservation and '
         'takes custody of the sealed bundle; a bundle that is not there is a failure row, not a guess. '
         "Without a valid bundle the paired search's capture still keeps the staged inputs that match their "
         'expected digest and any partial outputs it finds, the outputs marked invalid, so what a failed run '
         "left is not lost; the preparation's capture then keeps no file of the attempt but the bundle "
         'itself, when that could be read. The capture is itself done once: its intent is written before and '
         'capture.json after, and a second call returns the saved capture after checking that what it '
         'retained is still there, without reading the attempt folder again. \n'
         '\n'
         'Two ways of writing once, for two kinds of record. A record that a repeated call writes again (the '
         'plan, invoke.json, an intent, a receipt, the capture records) goes through _immutable: the '
         'canonical text is written whole to a temporary file, flushed and fsynced, hard-linked to its name '
         'and the folder fsynced; a name that exists already must hold exactly the same bytes, so writing '
         'the same record again does nothing and anything else is practical_immutable_record_conflict. A '
         "record that only the folder's one owner writes (the owner record and the bundle) goes through "
         '_atomic_new, where any existing name is an error: only the program that created the folder writes '
         'them, each once. Both write one text for one value (sorted keys, a final newline), so a record can '
         'be read back and compared byte for byte. \n'
         '\n'
         'Scratch. Everything an attempt writes lands inside its folder, where its disk use is counted. The '
         'program points TMPDIR, TMP, TEMP and XDG_CACHE_HOME into the folder for the command; _scratch adds '
         'the bytes allocated under the folder (blocks actually allocated, links not followed, not a quota '
         'of the file system) to the bytes about to be added and raises _ScratchLimit with both numbers past '
         "the policy's scratch_bytes. Both programs check before each input copy with that input's size, "
         'after each one-megabyte block, and before and after the command, and record a scratch_limit '
         'failure with the observed and the limit bytes instead of going past; while the program runs, the '
         "job service counts the reservation's folder, which holds the attempt folder, against the same "
         'scratch bytes and stops the program when it passes them. The policy is a LocalJobPolicy (a '
         "TypeError otherwise): its memory and scratch bytes are the caller's resource setting, validated "
         'and never replaced. \n'
         '\n'
         'The variation: a program that prepares data for later searches (prepare_local_hmmer_preparation '
         'and run_native_hmmer_preparation) follows the same path with four adjustments. (a) Its plan '
         'validator (validate_preparation_plan) also refuses a plan whose operands or program file lie '
         'inside the attempt folder, and compiles the job, so a plan whose command cannot be built is never '
         'reserved; copy this where a request names its inputs by path and they could otherwise lie in the '
         'folder the program claims and writes. (b) The program checks its own bundle against its files '
         '(validate_preparation_bundle_files) before it seals it, and on a second start reads the owner '
         'record and the bundle sealed, byte for byte as written; the paired search reads them as plain JSON '
         "and checks the bundle's version, and checks the bundle against its files only when it returns a "
         "sealed one. (c) Of the temporary and cache variables, the reservation's environment names TMPDIR "
         'and XDG_CACHE_HOME only, while the paired search also names TMP and TEMP; the job service sets '
         "TMPDIR, TMP and TEMP to the reservation's folder for the program in either case, so the program "
         'sees the same, and the preparation program sets all four inside the attempt folder for the command '
         'it runs. (d) It compares no constraint of the assignment with the policy; the paired search raises '
         "native_blast_original_allocation_conflict when the assignment's constraints carry an allocation, "
         'or a memory or scratch value, that differs from the policy. Copy (d) where an assignment can carry '
         'resource bounds of its own: two statements of the bounds are never merged, and one that differs is '
         'refused. \n'
         '\n'
         "No number here takes a decision from an Episode: the folder mode 0o700 keeps the attempt's files "
         'to their owner, the one-megabyte block is the size of a read, the twelve-digit ordinal in an '
         "intent's file name only keeps the order when files are listed, and the file names and the "
         '.episode-operations folder are the layout of the reservation.',
 'seen_in': (('jobs/native_blast_local.py',
              'prepare_local_blast: the run, the Episode and the assignment read from the PracticalState it '
              "is given, the identity computed from the operation key, the root that is not the caller's "
              'choice, the refusal of a missing reservation, _policy (the constraint check of the '
              'assignment), and _environment with TMP and TEMP'),
             ('jobs/native_hmmer_preparation_local.py',
              'prepare_local_hmmer_preparation: the same reservation, with the comment on missing evidence, '
              'no constraint check and a shorter environment'),
             ('jobs/practical_execution_state.py',
              'begin and finish: intent before, receipt after, an unfinished intent blocks new work; '
              '_immutable: a record written again must be the same bytes; the frozen baseline and the folder '
              'never adopted without a manifest'),
             ('jobs/native_*_files.py',
              '_atomic_new (no second write at all), _encoded, _validate_identity (the seven identity '
              'fields, the attempt id as the digest of the operation key), _environment and _scratch: what '
              "the preparation program uses; the module's error codes begin native_infernal_ whichever "
              'program uses them'),
             ('tools/native_blast_driver.py',
              'run_native_blast: the claim of the folder, the owner record first, failure rows, the bundle '
              'last, the refusal to run an unsealed attempt again; its own _atomic_new, _scratch and '
              '_stage_input'),
             ('tools/native_hmmer_preparation_driver.py',
              'run_native_hmmer_preparation: the same, with validate_preparation_plan refusing inputs inside '
              'the folder and the bundle checked against its files before it is sealed'),
             ('jobs/sequence_homology_evidence_native_lifecycle.py',
              'prepare_job publishes the handle last; start_prepared dispatches it once'),
             ('jobs/sequence_homology_evidence_local_jobs.py',
              'LocalJobPolicy: the memory and scratch bytes'),
             ('acquisition/native_blast_acquisition.py',
              'capture: capture-intent before, capture receipt after, each written once with _immutable; '
              'with no valid bundle the staged inputs and the partial outputs kept, the outputs as invalid; '
              'a second call only checks what was retained'),
             ('records/practical_execution_records.py',
              'canonical, the one text _immutable writes and _read requires; validate_assignment, '
              'validate_outcome and validate_receipt: the closed forms of what the state stores'),
             ('acquisition/native_hmmer_preparation_acquisition.py',
              'capture: the same records for the preparation attempt')),
 'leads_to': (('jobs/lessons/native_blast_local/local_blast_plan/derive_every_saved_part_of_an_attempt_again_before_relying_on_it.py',
               'what was written once here is believed later only when it is derived again and comes out '
               'equal'),
              ('jobs/lessons/native_blast_local/prepare_local_blast/pathway_one_attempt_from_its_reservation_to_graded_facts.py',
               'the whole path of one paired search, from this reservation to the graded facts'),
              ('jobs/lessons/practical_execution_state/PracticalState/completion_and_credit_come_from_the_receipts.py',
               'what the receipts written here are used for: credit and completion worked out from their '
               'validations'),
              ('jobs/lessons/sequence_homology_evidence_native_lifecycle/prepare_job/pathway_a_protected_local_run_from_its_reservation_to_its_collected_outcome.py',
               "the lifecycle's half of the reservation: the handle published last, and the dispatch made "
               'once'))}
