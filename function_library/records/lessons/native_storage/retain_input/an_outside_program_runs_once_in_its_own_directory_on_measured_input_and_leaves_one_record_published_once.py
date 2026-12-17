LESSON = {'topic': 'An outside program runs once, in an attempt directory of its own: its input is copied in while '
          'the copied bytes are measured, every file it leaves is pinned by hash and size, and the record is '
          'published once, whole and read-only; a file that must be rewritten is instead replaced whole in '
          'one step',
 'use_when': 'running a program outside the Episode whose input and output will be cited later as evidence, '
             'where the program must run on exactly the recorded input bytes and be the recorded program, an '
             'attempt must never run again over the files of another, what it left must be named by what it '
             'holds, and what went wrong must be written down and not guessed at; and, beside it, publishing '
             'a small handle, status, receipt or disposition file that other processes poll and that is '
             'written more than once',
 'files': ('task.py',),
 'with': ('directory', 'confined_file', 'file_pin', 'immutable_bytes', 'require'),
 'says': "The point. Custody of an outside run is kept in files: the attempt gets a directory nobody else's "
         'attempt can have, the input goes in as a copy whose hash and size are measured on the bytes '
         'actually written, the program is checked to be the recorded one before and after, each file it '
         'leaves is made read-only and named by its sha256 and size, and one record (a manifest) saying '
         'which bytes went in, which program ran, its return code, what it left and what did not happen is '
         'published once and can never be replaced. Afterwards anyone can check every byte the record '
         'names.\n'
         '\n'
         'The path, as the two programs that use this module walk it:\n'
         '1. The request file is read with the strict read (the lesson this one leads to) and checked at '
         'once as a closed form. The result path must sit beside the request, must not be the attempt '
         "directory's name, and must not exist or be a link.\n"
         '2. The program: a fresh file_pin of the executable must equal the {path, sha256, size_bytes} the '
         'request recorded, and the file must be executable.\n'
         "3. The attempt directory is claimed: holding the output directory's descriptor from the module's "
         'link-refusing walk, the code calls mkdir on one fixed name and turns FileExistsError into an '
         "'attempt exists' refusal, then fsyncs the parent. An attempt is never run over the files of "
         'another. directory(create=True), which makes missing directories with mode 0o700 and accepts '
         "existing ones, is used only for the 'tmp' and 'cache' directories inside the attempt: a claim that "
         'must fail when the name is taken needs the mkdir that fails.\n'
         "4. The input: confined_file names 'input.fasta' inside the attempt (nothing is there yet, so the "
         'path comes back), and retain_input copies the source into it with max_bytes set to the size the '
         'request recorded. retain_input opens the source as a plain file, refuses a file already larger '
         'than the limit, reads it in 1 MiB blocks, hashing and writing each and keeping the running total '
         "within the limit, and at the end requires the source's own record (device, inode, size, "
         'modification and change time) to be unchanged and the total to equal the size it reported. Any '
         'failure raises before the copy is linked to its name, so a copy that fails these conditions never '
         "appears as 'input.fasta'. It returns {sha256, size_bytes} of the bytes written, not of a second "
         'read of the source; the caller refuses unless both equal the recorded ones. So the program starts '
         'only on the recorded bytes; a source that grew, shrank, changed or was swapped stops the attempt '
         'before anything runs.\n'
         "5. The run: the program's temporary and cache locations are pointed at the attempt's 'tmp' and "
         "'cache'; standard output and error go to files created exclusively (no link followed, mode 0o600) "
         'that are fsynced and made read-only when the run ends, whatever happened; there is no shell and '
         'nothing on standard input; the return code is kept as it came, and a program that could not be '
         'started raises with no invented return code.\n'
         '6. Afterwards the program is pinned again. Each file the attempt is to hold (the staged input, the '
         'files the program was to write, and the two logs) is named with confined_file, opened with the '
         'plain-file open, made read-only (0o444) on that open descriptor, and pinned with file_pin: read in '
         "blocks, hashed with sha256, and refused if the file's record changed during the read. Its row in "
         'the manifest holds its role, its path inside the attempt, its format, its hash and its size.\n'
         "7. The manifest is checked by the program's own validator, which holds the issues to what the "
         'files and the return code show, and published with immutable_bytes.\n'
         '\n'
         'A refusal stops a step, an issue records it. Every check of this module is one call (require) that '
         'raises ValueError carrying one short code naming the check that failed. Before the run, a failed '
         'check ends the attempt: the programs catch OSError and ValueError around the program check and '
         "raise their own coded ValueError ('<program>_software_identity_conflict') with the first error "
         'chained. After the run nothing raises: a non-zero return code, a program changed after the run, an '
         'expected file missing or not plain or changed under the read, a staged input that no longer '
         "matches, an empty main output, each becomes one code in the manifest's list of issues, and the "
         'attempt is recorded whole. A failure is not hidden and not retried here, and the files the program '
         'did leave stay at their real paths.\n'
         '\n'
         'What differs between the two programs. They differ in the program, the files expected and the '
         'issue codes; the walk is the same. The alignment program wraps an error of the input copy in its '
         "own code ('<program>_input_identity_conflict'); the tree program codes only a mismatch of the "
         'copied input and lets an error of the copy itself go up as it came. The alignment program tells '
         "its main output 'missing' (the name was absent, so confined_file returned it and the open raised "
         "FileNotFoundError) from 'unavailable' (something other than a plain file stood there, or it "
         'changed while it was pinned); for its other files, and for every file of the tree program, both '
         "are 'unavailable'. The tree program marks some files as not required, and the absence of one of "
         'those is no issue.\n'
         '\n'
         "Publishing once: immutable_bytes(path, raw) takes bytes only. It makes the target's directory if "
         "needed, writes to a new file named '.fba-writing-' and a random string (opened exclusively, no "
         'link followed, mode 0o600), flushes and fsyncs it, makes it read-only (0o444), and only then links '
         'it to the target name, removes the temporary name and fsyncs the directory. A reader of the target '
         'finds nothing or the whole body. The link fails if the target exists, so a second publication '
         'raises FileExistsError and the first bytes stay; two writers at once need no lock, since each has '
         'its own temporary name and the first link wins. On any failure, a refused second publication '
         "included, the temporary file is left where it is, by design (the code: 'On failure the explicitly "
         "named unfinished bytes stay in the attempt'). The two programs build the manifest's JSON text "
         'themselves (sorted keys, compact separators, every non-ASCII character escaped, NaN refused) and '
         'publish it with immutable_bytes; immutable_json, which publishes a value in the canonical text a '
         'digest is taken of, is taught with the content keys.\n'
         '\n'
         'The variation: a file that is rewritten. atomic_json(path, body) in native_receipt_file.py (and a '
         'function of the same text in each local job file of the jobs folder) keeps the same core: the body '
         "goes to a file beside the target, which is flushed and fsynced, then takes the target's name in "
         'one step, and the directory is fsynced, so a reader finds the whole body or nothing and a file '
         'once seen survives a crash. It was adjusted in five ways. It replaces: os.replace puts the new '
         "body over an existing target. Its temporary name is fixed ('<name>.writing'), not unique, so two "
         'writers at once would share it: the callers whose files can have two writers (the service-exit '
         'receipt, the recovery receipt, the export and event dispositions) hold an exclusive lock on a '
         "'.lock' file beside the target, and a caller that wants the first bytes kept checks for the target "
         'under that lock before writing (a service-exit receipt found there is checked and kept; a recovery '
         'receipt found there is compared with the new one, and one that differs is a conflict). The request '
         'and the handle of a launch are written without a lock. It sets no mode: the file keeps the mode it '
         'was created with, not read-only. It takes a JSON value, written with allow_nan off, so NaN or '
         "infinity raises before the rename and the target stays as it was, with only the '.writing' file "
         'left. An I/O error goes up to the caller, who decides what it means: the event export and the '
         "recovery receipt turn it into a named 'unavailable' outcome, the exit hook of the launched process "
         'prints a coded line and goes on, and a launch is stopped by it. It refuses no link and does not '
         "check the path's spelling: its callers hand it paths their own code made (a job's request and "
         'handle, and receipt and disposition paths named in that handle).\n'
         'When a designer wants which. The record of what an attempt did, which is evidence later and must '
         'never change: publish once, as immutable_bytes does. A file whose existence is the signal and '
         'whose body may move on: replace whole, as atomic_json does. The job code writes the full request '
         'and then the handle, and its comment says a visible prepared handle therefore has its full request '
         'on disk and no backend call is made before that fsynced publication; the handle is then rewritten '
         "as the job moves from 'prepared' to 'submitting' to 'released'. The launched process leaves its "
         'ready, result and exit files the same way. The recovery code writes its receipt before it attempts '
         'the history write, so that a retry has something to retry from. A plain open and write in either '
         'place would let a poller or a restart take an empty or cut-off file for the answer, or lose a file '
         'that was reported written.\n'
         '\n'
         'Fixed numbers. The 1 MiB block is a read and copy buffer. The modes (0o700 for directories, 0o600 '
         'while a file is written, 0o444 after) and the fsyncs are what make a publication whole, durable '
         'and unwritable. max_bytes is not fixed: the caller states it, here the recorded size. None of '
         'these takes a decision from an Episode. How many times to run is not in this code: an attempt is '
         "one run, and whether to make another is the caller's choice.",
 'shows': 'import hashlib, json, os, stat, tempfile\n'
          'from pathlib import Path\n'
          'from function_library.records.native_storage import confined_file, file_pin, immutable_bytes, '
          'retain_input\n'
          'from function_library.records.native_receipt_file import atomic_json\n'
          '\n'
          'with tempfile.TemporaryDirectory() as root:\n'
          "    with open(root + '/source.fasta', 'wb') as stream:\n"
          "        stream.write(b'>a\\nACGT\\n')\n"
          "    recorded = {'sha256': hashlib.sha256(b'>a\\nACGT\\n').hexdigest(), 'size_bytes': 8}\n"
          "    staged = confined_file(root, 'attempt/input.fasta', create_parents=True)\n"
          "    assert retain_input(root + '/source.fasta', staged, max_bytes=8) == recorded\n"
          '    assert {key: file_pin(staged)[key] for key in recorded} == recorded\n'
          '    try:\n'
          "        retain_input(root + '/source.fasta', root + '/attempt/small.fasta', max_bytes=7)\n"
          '    except ValueError:\n'
          '        pass\n'
          '    else:\n'
          "        raise AssertionError('an input over the recorded size was copied')\n"
          "    assert not os.path.exists(root + '/attempt/small.fasta')\n"
          "    immutable_bytes(root + '/result.json', b'{}\\n')\n"
          "    assert stat.S_IMODE(os.stat(root + '/result.json').st_mode) == 0o444\n"
          '    try:\n'
          "        immutable_bytes(root + '/result.json', b'other')\n"
          '    except FileExistsError:\n'
          '        pass\n'
          '    else:\n'
          "        raise AssertionError('a published record was replaced')\n"
          "    assert open(root + '/result.json', 'rb').read() == b'{}\\n'\n"
          "    status = Path(root) / 'status.json'\n"
          "    atomic_json(status, {'stage': 'prepared'})\n"
          "    atomic_json(status, {'stage': 'released'})\n"
          "    assert json.loads(status.read_text()) == {'stage': 'released'}\n"
          "    assert not (Path(root) / 'status.json.writing').exists()",
 'runs': 'python',
 'seen_in': (('records/native_storage.py',
              'the module every step is made from: retain_input (the measured copy), file_pin (identity of a '
              'file in place), immutable_bytes and _exclusive_output (publish once), directory and '
              'confined_file (the attempt and the names inside it), require (one coded refusal per check)'),
             ('records/native_receipt_file.py',
              'atomic_json: the same whole-or-nothing publication adjusted to replace, with a fixed '
              'temporary name, no read-only mode and no link refusal, for a file written more than once'),
             ('tools/muscle_alignment_driver.py',
              'run_muscle_alignment_native and main are the whole path for a program that leaves an '
              'alignment; _reserve_native_directory claims the attempt, _stage_input wraps every error of '
              "the copy in its own code, _observed_files tells the alignment 'missing' from 'unavailable'"),
             ('tools/iqtree_phylogeny_driver.py',
              'run_iqtree_native and main are the same path for a program that leaves trees; an error of the '
              'input copy goes up as it came, and files marked not required raise no issue when absent'),
             ('records/experimental_activity_evidence_execution_recording.py',
              'imports atomic_json from native_receipt_file: the recovery receipt is written only if absent '
              'under a per-attempt lock, then the export disposition'),
             ('jobs/*_evidence_local_job_w*.py',
              'each holds an atomic_json of the same text, used for the ready, result and exit files the '
              'launched process leaves'),
             ('jobs/*_evidence_native_lifecycle.py',
              'the request file, then the handle, are published with atomic_json; the handle is rewritten as '
              "the job's stage moves on"),
             ('records/*_evidence_native_events.py',
              'the service-exit receipt is committed once under an exclusive lock, and the event disposition '
              'is replaced under its own lock'),
             ('records/*_evidence_execution_recording.py',
              'the recovery receipt and the export disposition, each written under a lock beside it')),
 'leads_to': (('records/lessons/native_storage/read_json/a_file_from_outside_is_read_only_as_one_plain_whole_unambiguous_thing_at_a_path_in_its_one_spelling.py',
               "how each file on this path is reached and read: the path's one spelling, the walk that "
               'follows no link, the check on the open file, the read refused if the file changed, the '
               'strict JSON'),
              ('tools/lessons/iqtree_phylogeny_driver/run_iqtree_native/one_attempt_kept_whole_and_failures_named_not_retried.py',
               "one program's run on this path, step by step, with every failure named in the manifest and "
               'never retried'),
              ('tools/lessons/iqtree_phylogeny_driver/validate_iqtree_native_manifest/the_manifest_must_agree_with_its_own_files_and_issues.py',
               "how the published record's issues are held to exactly what its files and return code show"),
              ('jobs/lessons/sequence_homology_evidence_native_lifecycle/prepare_job/pathway_a_protected_local_run_from_its_reservation_to_its_collected_outcome.py',
               'the replace-whole write in use: a slow job reserved in full on disk and its handle rewritten '
               'as it moves on, before and after anything is dispatched'))}
