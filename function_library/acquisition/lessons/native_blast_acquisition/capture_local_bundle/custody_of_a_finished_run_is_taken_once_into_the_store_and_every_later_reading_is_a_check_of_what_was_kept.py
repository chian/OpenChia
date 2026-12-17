LESSON = {'topic': 'The files a finished run of an outside program left are taken into the store once, under receipts '
          'that are never replaced, and every later reading comes from the receipts and the store, never '
          "from the run's folder; a stricter variant opens each file without following links and measures "
          'the store again by its bytes',
 'use_when': 'an outside program was run by a separate step that sealed a record of its run and left files '
             'in an attempt folder, and an Episode or a later step must rely on what that run produced after '
             'the folder may have changed, been cleaned or been asked about again; taking custody of partial '
             'or failed output without letting it pass for the sealed result',
 'files': ('task.py',),
 'says': 'The point. Custody of a finished attempt is taken once and fixed in three receipts in a folder of '
         "the capture's own (capture-intent.json, capture-plan.json, capture.json), each written once: "
         'writing the same content again is allowed, different content raises. Every later call, and every '
         'later step, works from those receipts and the content-addressed store; the attempt folder is not '
         'read again, so the answer does not change if the folder does. The other obvious design, reading '
         'the folder each time it is needed, lets a later change in the folder change what an earlier '
         'decision rested on. Both copies of this file (one for the paired-search program, one for the '
         "database-preparation program) take the same path in the same order. In both, 'complete' means the "
         'record validated and every declared file was kept as declared. It is custody, not success (the '
         'docstrings: complete means custody, not success; failed commands may have complete captures of '
         'their genuine partial output). Neither capture nor replay starts a job or parses what the program '
         "reported: they keep files, and reading them is a later step's work.\n"
         "The path. (1) A strict recogniser routes the target: it answers yes only when the target's "
         "assignment holds a requested job under this program's key, it reads nothing, and capture raises on "
         'a no before it touches anything, so a target of another kind is never half-taken by the wrong '
         'code. The kind is named by the request itself, the same request the plan is later derived from, so '
         'routing and custody agree on what the attempt is. (2) The whole target is saved as '
         "capture-intent.json before the reservation is read (the code's comment: bind every original target "
         'field before any reservation read). (3) If capture.json exists, this is a replay (below). (4) '
         "Otherwise the plan is derived again from the target's assignment by the jobs code, which reads the "
         "reservation left beside the attempt, and tied to the target: the plan's run, Episode, resource, "
         "execution and request digest must equal the target's, and its attempt folder must be the one "
         "derived from the assignment's workspace ('.episode-operations', the digest of run and Episode, the "
         "attempt id which is the digest of the operation key, then the program's attempt folder name). The "
         'plan is saved as capture-plan.json and later calls read that plan and no other. (5) The sealed '
         'record, bundle.json, is put into the store, and it is the stored copy that is parsed and validated '
         'against the plan, not the file on disk. (6) Each file the record declares is put into the store '
         "and its stored size and digest compared with the record's. A problem does not raise: it becomes a "
         "row {stage: 'capture', code, record_key: none} in 'failures', and the result keeps three lists, "
         "'artifacts' (kept and matching), 'invalid_artifacts' (kept, not matching, so the evidence of the "
         "difference stays and is never read as original) and 'failures'. 'bundle_validated' says whether "
         "the record passed; 'complete' is true only when it did and nothing failed. (7) capture.json is "
         'written last.\n'
         'Replay, when capture.json exists: the intent is written again with the target in hand (a different '
         'target raises, since a receipt is never replaced), the saved plan is tied to the target again '
         'without reading the reservation, each saved receipt must be byte for byte the canonical text of '
         'its own value, every kept reference must still be in the store, and a validated record is '
         'validated again from the store and its kept files matched to its rows. The saved result is '
         'returned; nothing is taken a second time.\n'
         'Use this shape when the step that runs a program and the step that reads its result are separate '
         'and may be run, repeated or resumed at different times: acquisition happens once, and every other '
         'step is a check on what was kept. Partial evidence is kept and named, so a reader can tell its '
         'standing from the record alone; the design that raises on the first mismatch keeps nothing of a '
         'run that went wrong, and the design that keeps every file in one list lets a damaged file read as '
         'original.\n'
         'The variation. The database-preparation copy is the stricter one; each adjustment, and when a '
         'designer wants it:\n'
         '- How a file is opened. The paired-search copy (_file) resolves the path, checks that it stays '
         'under the attempt folder and is a regular file, then hands the store the path, so the name is read '
         'again after the check. The preparation copy (_confined_reader) opens the attempt folder, each '
         'folder on the way and the file one relative to the other, never following a link and without '
         'waiting on the file, refuses anything that is not a regular file by the open descriptor, and hands '
         'the store /proc/self/fd/<n>: the bytes stored are the bytes of the file that was opened and '
         'checked (Linux only, since it relies on /proc). It also reads its saved receipts this way, refuses '
         'to write a receipt whose path is a link or not a file, and refuses a capture folder that is not '
         'its own resolved path. Want this when the folder was written by something else, and a planted '
         'link, a file swapped between the check and the read, or a special file must not be able to put '
         'bytes from elsewhere in the store.\n'
         '- How the store is measured again. The paired-search copy (_retained) compares the stored length, '
         'found by seeking to its end, with the size the store records. The preparation copy requires the '
         "reference to be 'artifact_' plus the digest, reads the stored bytes back in blocks of one mebibyte "
         'and measures size and digest again; it does this to the record right after storing it, so a '
         "corrupted store raises (the code's comment: store corruption is not a manifest validation outcome) "
         'and is told apart from an output that did not match, which is recorded. Want this when the store '
         'itself may be damaged between the capture and a later reading. The block size is how much is held '
         'in memory at a time and changes no outcome.\n'
         '- The owner record. The paired-search capture reads the owner file in the attempt folder and '
         'requires it to equal the plan before taking the record; a missing or different owner file is '
         'recorded as a failure, no record is kept, and the files on disk are still kept as the next point '
         'says. The preparation capture does not read it itself; the plan derivation it calls refuses an '
         'owner record that differs from the plan and passes when there is none, as the paired-search plan '
         'derivation does too.\n'
         '- A record that does not validate. The paired-search copy keeps what is on disk without presenting '
         'it as sealed (its comment: preserve supplied input bytes and unsealed partial outputs without '
         'presenting an unqualified manifest or report as original sealed data): each staged input is '
         'compared with the hash and size the request declared, and every output file found is kept, always '
         'as invalid and with a failure, since with no trusted record there is no digest to hold it to. The '
         'preparation copy writes the result with exactly one failure (the validation error, or '
         "'sealed_bundle_unavailable') and keeps no file but the record's bytes; its files are selected from "
         'the record, so without a trusted record there is nothing declared to match. On replay it validates '
         'the stored record again and requires the saved failure to be exactly the error it gives now, and '
         'the capture to hold no file and not be complete; the paired-search replay of such a capture only '
         'checks that each kept reference is still held. Choose the first when the partial evidence of a run '
         'whose record is lost or broken is worth keeping; the second when every part of a saved capture is '
         'to be recomputed on replay.\n'
         '- Which files are selected. The paired-search copy keeps the inputs and the outputs the record '
         'lists, one input per role, rows keyed by role and path; an input with no measured digest and no '
         'file is skipped (its comment: the producer recorded no staged file, not an empty file), and an '
         'output the record does not list is not looked for. The preparation copy (_selected_files) lists '
         'every input by role and ordinal, every working copy, and every output the request asked for, the '
         'last with no digest when the record lists none; it reads each physical path once and stores it '
         'once, but keeps each association (direction, role, ordinal, path) as its own row (its docstring: '
         'repeated operands and working-copy and output roles remain separate associations even when their '
         'bytes coincide). A declared file that is absent is a failure only if the record gave it a digest; '
         "a file present where none was declared is kept as invalid with 'unlisted_file_present'; a link, a "
         'special file or an escaping path is always a failure. Want this when one role may be given several '
         'times, or one file serves two roles.\n'
         '- The result checked before it is written. The preparation copy runs on its new result the same '
         "check replay will run (_validate_rows: rows in the record's order, each matching or not as "
         'measured, the failures exactly those recomputed from the rows) and writes it only then; the '
         'paired-search copy writes it and checks its form and rows on replay and at publication.\n'
         "- The recogniser and the manifest's text. The paired-search recogniser wants exactly a dict whose "
         "resource kind is 'local'. The preparation recogniser also admits 'hpc' (its docstring: it "
         'recognises the branch and does not establish an HPC binding), and capture then refuses a target '
         'that is not local: being recognised is not being accepted, which suits one request form routed to '
         'more than one place of running. The preparation copy also refuses a record in which a key appears '
         'twice, where the paired-search copy lets the last one win; saved receipts are refused in both, '
         'since a repeated key cannot be canonical text.\n'
         "Fixed numbers: the receipt names, the attempt folder layout and the 'capture' stage are the layout "
         'and vocabulary of the producer and the capture; no decision of an Episode turns on them.',
 'with': ['is_native_blast_target'],
 'shows': 'from function_library.acquisition.native_blast_acquisition import is_native_blast_target\n'
          'from function_library.acquisition.native_hmmer_preparation_acquisition import '
          'is_native_hmmer_preparation_target\n'
          "local = {'resource_kind': 'local', 'assignment': {'requested_job': {'native_blast': {}}}}\n"
          "elsewhere = {'resource_kind': 'hpc', 'assignment': {'requested_job': {'native_hmmer_preparation': "
          '{}}}}\n'
          "print(is_native_blast_target(local), is_native_blast_target({**local, 'resource_kind': 'hpc'}))\n"
          'print(is_native_hmmer_preparation_target(elsewhere), is_native_blast_target(elsewhere))',
 'runs': 'python',
 'seen_in': (('acquisition/native_blast_acquisition.py',
              'is_native_blast_target and capture_local_bundle: the plain variant; _file opens by path, '
              '_retained measures length only, the owner file is required to equal the plan, and with no '
              'valid record the staged inputs and the outputs found are still kept'),
             ('acquisition/native_hmmer_preparation_acquisition.py',
              'is_native_hmmer_preparation_target, capture_local_bundle, _saved_capture, _confined_reader, '
              '_retained, _selected_files and _validate_rows: the strict variant; descriptors that do not '
              'follow links, bytes measured again, one failure and no files when the record does not '
              "validate, separate associations for one physical file, and the result checked by the replay's "
              'rules before it is written'),
             ('tools/native_blast_driver.py',
              'run_native_blast: the producer writes the owner file holding the plan first and bundle.json '
              'last, which seals the attempt; an attempt that has an owner file and no bundle.json is '
              'refused, never run again'),
             ('jobs/native_blast_local.py',
              'local_blast_plan and OWNER_NAME: the plan derived again from the reservation, and the owner '
              'file capture checks'),
             ('jobs/native_hmmer_preparation_local.py',
              'local_hmmer_preparation_plan: the same derivation for the preparation program; it checks the '
              'owner record only when one is there'),
             ('jobs/practical_execution_state.py',
              '_immutable and _read: a receipt written once and never replaced, read back only if its bytes '
              'are canonical'),
             ('forms/native_hmmer_preparation_capture_contracts.py',
              "_shape and _path: the closed form of the preparation capture's result and the one canonical "
              'text of a path'),
             ('records/native_blast_result_publication.py',
              '_original_bundle and _captured_custody: a later step that works from the kept capture alone')),
 'leads_to': (('acquisition/lessons/native_hmmer_preparation_acquisition/validate_original_bundle/a_finished_runs_own_record_is_trusted_only_when_what_the_request_implies_is_recomputed_and_every_failure_is_accounted_for.py',
               'the check capture and replay both make of the sealed record before any file is trusted'),
              ('acquisition/lessons/native_blast_acquisition/original_source_payload/the_source_of_a_kept_run_is_named_by_the_original_attempt_and_published_only_after_everything_it_cites_is_measured_again.py',
               'the next step: the capture becomes the Source later results cite'),
              ('jobs/lessons/native_blast_local/prepare_local_blast/pathway_one_attempt_from_its_reservation_to_graded_facts.py',
               'the whole path this step is one part of, from the reservation to the graded facts'),
              ('jobs/lessons/native_blast_local/prepare_local_blast/run_an_outside_program_at_most_once_record_before_seal_after_and_never_rerun_what_is_uncertain.py',
               "the producer's side: the attempt reserved exactly, its record sealed last, and an unsealed "
               'attempt never run again'))}
