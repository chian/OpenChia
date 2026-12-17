LESSON = {'topic': 'The record of the files kept from a finished run of an outside program answers, file by file, to '
          'what the plan says the run should leave: each kept file is named by its digest and must match a '
          'file the plan names, what could not be kept is a failure row beside the kept files, and the '
          'record says nothing about whether the run succeeded; a variation lists every promised file with '
          'its kept copy or null when the plan alone names every file, and keeps only the kept rows against '
          "a list rebuilt from the plan and the sealed record when the run's files are known only afterward "
          'or copies could pass for originals',
 'use_when': 'building the form that says which files of a finished long run (its inputs, the copies made '
             'for it, what it wrote, the reference data it read) were kept, so that a later step builds only '
             'on bytes that are the ones the run was meant to use or leave, and can tell a missing file from '
             'one never asked for; choosing between a record with one entry for each promised file and a '
             'record of kept rows checked against a list rebuilt from the plan',
 'files': ('task.py',),
 'says': 'A record of kept files is never taken on its own word. It is checked against the plan of the run '
         'it is a record of, and every file in it must answer to a file that plan says the run should leave '
         'or use. Four things hold in both records here (validate_fluorescence_native_capture and '
         'validate_native_blast_utility_capture), and a designer keeps them in any record of this kind:\n'
         '\n'
         "1. A kept file is named by what it contains. Its reference is 'artifact_' followed by its own "
         'sha256 (64 hexadecimal characters), and its size is a whole number from zero up, given together '
         "with the digest. A kept copy's reference therefore cannot point at bytes other than its own.\n"
         '\n'
         "2. The record is tied to what it records and holds kept files only once the run's writer is "
         'closed. The fluorescence record names its plan by digest (original_plan_sha256 must equal the '
         'digest of the plan passed beside it) and must carry two receipt references, one for the action '
         'that produced the run and one for the closing of its writer; without them it is refused. The other '
         "record holds the plan and the run's sealed record (the bundle) inside it; when it says the bundle "
         'was validated, the bundle is checked whole against the plan, its writer must be closed, and a '
         "reference to the bundle is required, which the reader then requires to be 'artifact_' plus the "
         "digest of the bundle's encoded bytes.\n"
         '\n'
         '3. What could not be kept is a failure row beside the kept files, in a closed row with a code from '
         'a closed list, and it points at a file the plan names or at none (a failure of the run as a '
         'whole). Two identical failure rows are refused in both. Where the pointing is checked differs: the '
         "fluorescence validator requires the row's input index to lie inside the list its role's kind "
         'points to (support_input to the support inputs, report_input and report_batch to the report '
         'inputs, the three preparation roles to the preparations, the rest to the inputs), so a failure '
         "naming input 7 of a job with three inputs is refused; the other record's validator checks only "
         "that the row's keys fit its direction (wholly empty for a failure of the run, never half empty), "
         'and its reader requires each failure to name a selected file that was not kept.\n'
         '\n'
         '4. The record says what bytes were kept and where they came from, and nothing about whether the '
         'program succeeded or its files are good: no field of either record is a verdict. The fluorescence '
         'record carries only whether the driver started (true, false or null); the BLAST utility record '
         'holds the sealed bundle, and how the run ended is worked out from that bundle by its reader, not '
         "by the record's validator.\n"
         '\n'
         'The variation is in how the files the run should leave are known, and so in where a missing file '
         'shows.\n'
         '\n'
         'One entry for each promised file (the fluorescence record). The plan holds the list of every file '
         'the run will leave, derived from the job alone before it runs (fluorescence_output_files: a copy '
         'of each input, each support input and report input, the parsed batch of each input, three files '
         "for each preparation, a batch for each report, and a manifest), and the plan's validator requires "
         "the plan's list to equal it. The record's 'files' has exactly one entry for each of them, in the "
         "plan's order, and each entry's role, relative path and format must equal the plan's. Its "
         "'retained' is null (not kept) or the kept file's identity with the absolute path where the copy "
         "sits; the kept file's format must equal the entry's, and the path must end in artifacts/<first two "
         'characters of the digest>/<digest>, so the copy is found by what it contains. A missing file is '
         'visible in place, as an entry whose retained is null. The validator does not require a failure row '
         'for a null entry, nor tie a failure to an entry beyond its role and index, and it does not compare '
         'a kept copy of an input with the identity the job declares for that input; the closed list of '
         'failure codes has codes for a kept file whose digest does not match and for an input whose '
         'identity does not match, and the code that compares the bytes and writes those rows is not in this '
         "file. The fluorescence result's plan validator checks this record with its plan before any result "
         'is read from it.\n'
         '\n'
         'Kept rows against a list rebuilt from the plan and the sealed record (the BLAST utility record). '
         'Here the plan cannot name every file: an output declared as a prefix stands for a family of files '
         'known only when the run has written them, and the database files read are many. So the record '
         'holds only the kept rows and the failures, and the list of what should have been kept is rebuilt '
         'by code, never read from the record (_selected_files: from the plan alone before there is a '
         "bundle, from the bundle's own inputs, outputs and database files with their measurements once "
         'there is one). The adjustments this asks for:\n'
         '- A measurement is held only against a validated bundle. If the record says the bundle was not '
         'validated it may hold failures but no bundle, no source reference and no kept files; a measurement '
         'with no validated bundle under it is refused, not kept with a warning.\n'
         "- A file's identity is where it came from, kept apart from where its bytes are read now (the code: "
         "'Keep original-path identity distinct from the actual staged-read location'): an input staged for "
         "the run is read from its staging place and is still known by the path it came from. A kept row's "
         'place is six values (direction, input key, database key, role, ordinal, original path), unique in '
         'the record; the original path is absolute and checked as a path, never opened. An input has an '
         'input key and no database key, a database file the reverse, an output neither, and a '
         'materialization an input key unless its role is database_file, which has a database key. Each row '
         'also says its completeness: complete, partial or unknown.\n'
         '- A copy must never stand for an original. A selected input is original only when its final, '
         'staged and expected measurements are the same size and digest; a database file only when its '
         'final, before-the-run and expected measurements are the same; an output of the bundle is original '
         'when there is a bundle. A selected file that is not original stays in the selection, marked not '
         'original with completeness unknown. The reader (qualified_utility_context) accepts a kept row only '
         'if it is in the selection, is original, and equals the selected row in every field but its '
         'artifact reference; a failure with a code saying the bundle or its owner file is unusable, or that '
         'a file was not sealed, is refused there whatever it names, and so is a failure of the run as a '
         "whole; 'input not original' must name a file that is not original, and it and 'identity mismatch' "
         'must carry a diagnostic file. A selected file with a measured digest that is neither kept nor '
         'failed makes the whole refuse, so nothing measured drops out silently: a measured file that is not '
         'original must be named by a failure. The record is complete only when it has no failures and the '
         "kept rows are exactly the selection, and the result's inventory is complete only when the bundle's "
         'inventory and the record are both complete.\n'
         "- One record serves several kinds of run by widening closed lists for the kind the plan's job "
         'version names, never by loosening one list for all. The plain kind has the directions input, '
         'output and database, and the input roles sequence, taxonomy map and mask. The preparation kind '
         "adds the direction 'materialization' (the staged inputs, the copies of database files and the "
         'lists rewritten for the run, listed apart from the originals they came from: a copy is original '
         'only if its expected, staged and final measurements agree, a rewritten list unless the bundle '
         'records a failure for it), input roles for identifier, database and profile lists and profile '
         'inputs, and output roles for what a preparation writes. The database-reading kind replaces the '
         'input roles by an entry batch and a database list and adds three formats that no other kind may '
         'carry. A record of a plain run that names a role or format of another kind is still refused.\n'
         '\n'
         'When to take which. Where the job alone determines every file the run will leave, list the '
         'promises in the plan and give each its entry in the record: a missing file is then seen in its '
         'place, with no rebuilding. Where some files are known only after the run (families of outputs, a '
         "database's files) or copies are made along the way that are easy to mistake for what was supplied, "
         'keep the kept rows only, rebuild the selection from the plan and the validated sealed record, and '
         'accept a kept row only when it matches a selected original field for field. A third form of the '
         'same record, for preparing profile databases, keeps files whose bytes did not match the declared '
         "ones in a list of their own instead of dropping them, and carries a 'complete' field that must "
         "equal 'no failures': take that adjustment where a file that was kept but did not match must still "
         'be held for inspection.\n'
         '\n'
         'Fixed numbers: none that takes a decision. The 64-character digest, the whole-number size and '
         'ordinal, and the two leading characters of the digest that name a folder of the store are what the '
         "words sha256, size, ordinal and the store's layout mean; the lists of roles, formats, directions "
         "and failure codes are each record's vocabulary.",
 'shows': 'from function_library.forms.native_fluorescence_contracts import _failures\n'
          'from function_library.forms.native_blast_utility_capture_contracts import _association\n'
          '\n'
          "job = {'inputs': [{}, {}, {}], 'support_inputs': []}\n"
          "_failures([{'code': 'capture_file_unavailable', 'stage': 'capture', 'input_index': 2, 'role': "
          "'event_batch:2'}], job)\n"
          'try:\n'
          "    _failures([{'code': 'capture_file_unavailable', 'stage': 'capture', 'input_index': 7, 'role': "
          "'event_batch:7'}], job)\n"
          'except ValueError as error:\n'
          "    assert str(error) == 'invalid_fluorescence_failure_index'\n"
          '\n'
          "row = {'direction': 'input', 'input_key': 'query', 'database_key': None, 'role': 'entry_batch',\n"
          "       'ordinal': 0, 'original_path': '/data/entries.txt'}\n"
          '_association(row, vdb=True)\n'
          'try:\n'
          '    _association(row)\n'
          'except ValueError as error:\n'
          "    assert 'capture_role_invalid' in str(error)\n"
          'try:\n'
          "    _association({**row, 'database_key': 'nr'}, vdb=True)\n"
          'except ValueError as error:\n'
          "    assert 'capture_key_invalid' in str(error)\n"
          '_association({key: None for key in row}, nullable=True)',
 'runs': 'python',
 'seen_in': (('forms/native_fluorescence_contracts.py',
              "validate_fluorescence_native_capture: one entry for each promised output in the plan's order, "
              'the kept copy or null, the content-named store path, the plan digest and the two receipt '
              "references; _failures checks each failure's index against the list its role points to; "
              'fluorescence_output_files is the list of promises the entries are matched to'),
             ('forms/native_blast_utility_capture_contracts.py',
              'validate_native_blast_utility_capture: kept rows and failures only, measurements only with a '
              'validated bundle, the six-value place (_key), the keys and roles each direction may have and '
              'their widening by job version (_association); _selected_files and _materialized_files rebuild '
              "the selection and decide which files are originals, and set each selected file's format, "
              "which a kept row must equal (a database file of a database of kind 'vdb' is given 'unknown')"),
             ('jobs/native_blast_utility_*_context.py',
              'qualified_utility_context: the reading side of the BLAST utility record, where each kept row '
              'is matched to the selection, each failure to a selected file not kept, the bundle reference '
              "to the bundle's digest, and completeness is decided"),
             ('forms/native_blast_utility_contracts.py',
              'validate_native_blast_utility_bundle, which a validated bundle must pass; measurement_pair (a '
              'size and digest given together or both absent); database_file_selections and staged_relative, '
              'which the selection is built from; the job versions the lists are keyed on'),
             ('jobs/fluorescence_execution_common.py',
              'validate_failure and FAILURE_CODES: the closed failure row of the fluorescence record'),
             ('forms/fluorescence_result_contracts.py',
              'the plan validator of a native result checks the fluorescence record with its original plan '
              'before a result is read from it'),
             ('forms/native_hmmer_preparation_capture_contracts.py',
              "a third form of the record: a list invalid_artifacts beside artifacts, and a 'complete' flag"),
             ('acquisition/native_hmmer_preparation_acquisition.py',
              'where that third form is made and checked: a kept file whose bytes do not match the sealed '
              "record goes to invalid_artifacts with a failure, and 'complete' is set to, and required to "
              "equal, 'no failures'")),
 'leads_to': (('forms/lessons/native_blast_utility_contracts/validate_native_blast_utility_plan/the_plan_of_one_attempt_fixes_its_identity_directory_paths_environment_and_files_before_it_runs.py',
               'how the list of promises the fluorescence record answers to is derived from the job'),
              ('forms/lessons/native_blast_masking_contracts/validate_original_bundle/the_sealed_record_of_an_attempt_is_accepted_only_against_the_plan_held_outside_it_and_every_absence_carries_its_failure.py',
               'the sealed record a BLAST utility record must hold validated before it may carry a '
               'measurement'),
              ('forms/lessons/native_hmmer_preparation_capture_contracts/native_hmmer_preparation_capture_contracts/a_record_of_kept_files_keeps_matched_and_unmatched_bytes_apart_names_every_loss_and_takes_paths_only_in_canonical_text.py',
               'the form that keeps mismatched bytes apart and is checked again when read back'))}
