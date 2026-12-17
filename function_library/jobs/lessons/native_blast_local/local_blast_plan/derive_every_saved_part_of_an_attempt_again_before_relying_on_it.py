LESSON = {'topic': 'Nothing saved is believed because it exists: before a step relies on a saved part of an attempt, '
          'code derives that part again from the assignment or the sealed record, and it must come out equal',
 'use_when': 'a later step (capture of what a job produced, a replay, grading, a restart) must rely on files '
             'that describe an attempt or an action (a reservation, a request, an owner record, a context, a '
             'plan, a manifest, a receipt), and a well-formed identifier or a file that merely exists must '
             'not be enough to stand for what the Episode selected',
 'files': ('task.py',),
 'says': 'The point. A saved part is never a source of facts, only a copy that must agree. Before anything '
         'relies on it, code works out again what it has to be, from the assignment that asked for the work '
         'or from the record that was sealed, and compares; a part that differs raises a code that names '
         'which part. A saved record is read back only if its bytes are exactly what its writer produces, '
         "and every name a record holds is checked to stay inside the attempt's folder before it is used. \n"
         '\n'
         'The reservation reopened. local_blast_plan(assignment, execution_id) returns the plan of one '
         'reserved attempt and dispatches nothing. The reservation calls it on itself right after writing, '
         'and the capture step calls it before it takes custody, so what is captured is the reservation that '
         'matches this assignment on every part. The execution id must be an absolute path named '
         "native.json, and its folder is the root. Then: the saved plan must pass the program's own plan "
         "validator; its requested job must equal the assignment's; the resource must be local and the "
         "plan's; the plan's execution id must be the handle's path; the root must be the one derived from "
         'the run, the Episode and the operation key; the attempt id must be the digest of the operation '
         "key; the handle's command, working folder and recorded policy must be what the plan implies; the "
         "attempt folder must be the root's; invoke.json must equal the invoke file rebuilt from the request "
         '(native_blast_original_attempt_conflict for any of these, except that the plan validator raises '
         'its own codes and a resource that is not local raises native_blast_local_resource_required). Every '
         'path the handle records must lie inside the root and be a plain file where it exists, and stdout '
         "and stderr must be the root's two logs (..._driver_path_conflict, or the file check's own code for "
         'a path that resolves elsewhere or is not a plain file). The request file must match the sha256 the '
         'handle recorded (..._driver_request_digest_conflict) and equal the request rebuilt from the plan: '
         "the command, the folder, the policy's scratch bytes as the file-size limit, the ready, release and "
         "result paths, no standard input, and the program's environment (..._driver_request_conflict). If "
         'the program has already begun, its owner record must equal the plan '
         '(..._attempt_owner_conflict). \n'
         '\n'
         'Reading back exactly. _read (practical_execution_state) refuses a record whose bytes are not its '
         'canonical text (practical_record_bytes_changed), so a record edited by hand, even only '
         're-indented, is found. _read_json(path, sealed=False) of native_*_files opens only a plain file, '
         'without blocking so that a pipe given as a file does not hang the check, and refuses JSON that is '
         'not finite; with sealed=True it also requires the bytes to equal what _encoded gives for the value '
         'read (native_infernal_sealed_record_bytes_changed). The sealed read is for records only their '
         'writer ever writes (an owner record, a bundle); the plain read is for a file another step writes '
         "in its own form, such as the lifecycle's request file, which is held instead to the sha256 the "
         "handle recorded. _digest_file measures a plain file's size and sha256 in blocks, so a file of any "
         'size is checked without holding it. \n'
         '\n'
         'Names checked before use. _absolute_directory accepts a folder only as an absolute path already in '
         "plain form (no double or trailing slash, no '..', not '/', no NUL, line break or backslash), that "
         'resolves to itself (no link on the way) and is a folder if it exists. _confined_file(root, '
         'relative) accepts a name only as plain relative text whose path resolves to itself, is not a link, '
         'lies inside the root and is a plain file if it exists; it returns the path, which need not exist '
         'yet, so the same check serves before a write and before a read. The check is on the name; what the '
         'content is, is for the digest and the contract that follow. \n'
         '\n'
         'The same rule elsewhere in the family. PracticalState keeps no pointer to how far it got: each '
         'time it is needed it reads every intent and receipt and checks each (an intent named by its '
         "ordinal and its content's digest, a receipt by its content's digest; the run, the Episode and the "
         'assignment digest must match; the context an intent began from must be exactly the context the '
         'receipts before it reached; a receipt must restate its intent; a receipt without an intent, two '
         "intents of one key or a second pending intent are refused; the context's revision rises by one "
         'exactly when the working folder or the environment changed), under one lock file for every reader '
         'and writer; and verify_completion recomputes a completion proof from the records before believing '
         'it. The program, started on an attempt that exists, holds the owner record to the plan and the '
         "sealed bundle to the plan's identity and request before returning it. A utility program's plan for "
         'reading the outputs of a captured run must carry the context recomputed from its capture and a '
         'bundle file whose digest and size are those of the encoded bundle, and the manifest it returns '
         "must name the digest of that plan and carry every original failure; an isolated utility run's "
         "receipt must say what recomputing the launcher's argv, the selected runtime files and the status "
         'records gives. \n'
         '\n'
         'The variation: the reopening of a preparation reservation (local_hmmer_preparation_plan) does the '
         'same with four adjustments. (a) It reads the owner record sealed, byte for byte as the program '
         'wrote it; the paired search reads it as plain JSON, which accepts the same value written in '
         "another layout. Read sealed where the owner record is written by the program's own canonical "
         'writer, as both programs here do. (b) It takes the folder and file checks of native_*_files, which '
         'also require each file name to be relative text already in plain form with no NUL, line break or '
         "backslash; the paired search checks its folder with the contracts' _absolute and a resolve, and "
         "its file names with its own program's _confined_file (tools/native_blast_driver.py), which looks "
         'at the resolved path only (it must be itself, inside the root and not the root). (c) It requires '
         'the handle to record a request path and lets the rebuilt request catch a missing ready, release or '
         'result path; the paired search requires all six control paths (request, ready, release, status, '
         'result, launcher) and refuses two roles that share a file. (d) It compares no constraint of the '
         'assignment with the policy; the paired search raises native_blast_original_allocation_conflict '
         'when one differs, so where an assignment can state resource bounds of its own, the stricter '
         'reopening is the one to copy: two statements are never merged. \n'
         '\n'
         "No number is involved; the fixed set of control paths is the lifecycle's own layout and no "
         'decision of an Episode turns on it.',
 'shows': 'from pathlib import Path\n'
          'from function_library.tools.native_blast_driver import _confined_file\n'
          'from function_library.forms.native_blast_contracts import native_blast_digest\n'
          "root = Path('/attempts/example-root')\n"
          "print(_confined_file(root, 'native.json'))  # inside the root: the path, which need not exist "
          'yet\n'
          "for name in ('../elsewhere.json', '/etc/passwd'):\n"
          '    try:\n'
          '        _confined_file(root, name)\n'
          '    except ValueError as error:\n'
          '        print(name, error)  # native_blast_output_path_escape\n'
          "saved = {'operation_key': 'search-7', 'attempt_id': native_blast_digest('search-7')}\n"
          "print(saved['attempt_id'] == native_blast_digest(saved['operation_key']))  # derived again: "
          'equal\n'
          "print(native_blast_digest('search-8') == saved['attempt_id'])  # another operation: another "
          'attempt\n',
 'runs': 'python',
 'seen_in': (('jobs/native_blast_local.py',
              'local_blast_plan: every part derived again and compared; _policy, the six control paths and '
              'the owner record read plain'),
             ('jobs/native_hmmer_preparation_local.py',
              'local_hmmer_preparation_plan: the same, with the owner record read sealed and only the '
              'request path required of the handle'),
             ('jobs/native_*_files.py',
              '_read_json (plain and sealed), _encoded, _digest_file, _regular_reader, _absolute_directory, '
              '_confined_file'),
             ('jobs/practical_execution_state.py',
              '_read and _load: the state rebuilt from every record, each checked against what came before; '
              'verify_completion'),
             ('tools/native_blast_driver.py',
              "_validate_plan, _confined_file and _read_json used by the paired search's reopening; "
              'run_native_blast holds a found attempt to the plan'),
             ('tools/native_hmmer_preparation_driver.py',
              'validate_preparation_plan, and OWNER_NAME, the record the preparation reopening reads sealed'),
             ('jobs/sequence_homology_evidence_native_lifecycle.py',
              'NativeJobHandle and prepare_job: the handle, its control paths and the request digest that '
              'are checked'),
             ('acquisition/native_blast_acquisition.py',
              'capture reopens the reservation with local_blast_plan before custody, then _target_plan holds '
              "the plan's identity (run, Episode, resource, execution id, request digest) to the target that "
              'asked for it'),
             ('acquisition/native_hmmer_preparation_acquisition.py',
              'capture reopens the reservation with local_hmmer_preparation_plan before custody, then '
              "_target_plan holds the plan's identity to the target that asked for it"),
             ('forms/native_blast_contracts.py',
              "_absolute: the plain-form check of the paired search's folder; native_blast_digest: the "
              'digest its identity is made with'),
             ('jobs/native_blast_utility_*_context.py',
              "the validators of the plan for reading a captured run's outputs and of its manifest: the "
              "context recomputed from the capture, the plan's digest in the manifest, no original failure "
              'dropped'),
             ('jobs/native_blast_vdb_utility_execution.py',
              'validate_vdb_offline_receipt: the receipt recomputed from the job; _digest_file and '
              "_confined_file of native_*_files used on the utility's files")),
 'leads_to': (('jobs/lessons/native_blast_local/prepare_local_blast/run_an_outside_program_at_most_once_record_before_seal_after_and_never_rerun_what_is_uncertain.py',
               'how the parts checked here are written once, and why an attempt begun but not sealed is '
               'reported as uncertain and never run again'),
              ('jobs/lessons/native_blast_local/prepare_local_blast/pathway_one_attempt_from_its_reservation_to_graded_facts.py',
               'the whole path of one paired search, in which this reopening of the reservation comes just '
               'before custody of the sealed attempt is taken'),
              ('acquisition/lessons/native_blast_acquisition/capture_local_bundle/custody_of_a_finished_run_is_taken_once_into_the_store_and_every_later_reading_is_a_check_of_what_was_kept.py',
               'the next check on the path: custody of the sealed bundle taken once, and every later reading '
               'a check of what was kept'),
              ('records/lessons/native_blast_result_publication/validate_native_blast_publication/what_is_handed_back_is_trusted_only_by_making_it_again_from_what_is_kept_and_comparing.py',
               'the same rule at the end of the path, for what is handed back'))}
