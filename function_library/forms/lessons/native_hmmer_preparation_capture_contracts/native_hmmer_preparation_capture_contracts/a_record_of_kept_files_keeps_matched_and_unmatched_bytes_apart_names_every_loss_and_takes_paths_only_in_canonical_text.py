LESSON = {
    "topic": "A record of the files kept from a finished run is a closed form: files whose bytes matched what the run "
    "declared are listed apart from files whose bytes did not, every loss is a failure row, 'complete' is a field "
    "that must equal 'no failures' and means custody, not success, and every path in it is accepted only in its "
    "one canonical text",
    "use_when": "building the form that proves which bytes of a finished run of an outside program were kept (the "
    "inputs it was given, the copies it worked on, the files it wrote), so that a later step builds on kept bytes "
    "only, can tell a file that matched its declared measurement from one that did not and a missing file from one "
    "never declared; and checking a path that crosses a boundary as text before any file is opened or two paths "
    "are compared",
    "files": ("task.py",),
    "says": (
        "The point. This form file holds the two checks that can be made on a received record alone, with no store "
        "and no bundle in hand: _shape, the form of the record of kept files, and _path, the form of a path text. "
        "Every caller that is handed a record runs _shape on it first (the publication of the source, the payload "
        "of the source, the read-back of a saved record); what needs the run's sealed bundle and the store (whether "
        "the parts agree with one another and with the bytes) is checked by the steps that hold them, in the "
        "acquisition file.\n\n"
        "What the form says. _shape returns a copy holding only finite plain data, so the record can be written and "
        "compared as text. The record has exactly seven fields: its own version, the reference of the run's sealed "
        "bundle or none, whether that bundle was validated, artifacts (kept files whose size and digest equal the "
        "declared ones), invalid_artifacts (kept files whose bytes did not match, kept in their own list rather "
        "than dropped), failures, and complete. Booleans must be true booleans (0 is refused). "
        "A file row has exactly six fields: direction ('input', 'working_copy' or 'output'), role, ordinal (a whole "
        "number from zero; an output's is zero), format, relative path, and the reference of the bytes kept. A "
        "failure row has exactly stage 'capture', a non-empty code, and record_key none. Each part that is wrong "
        "raises its own error name (capture_receipt_invalid, capture_artifact_row_invalid, capture_failure_invalid), "
        "so a reader knows which part broke. The acquisition file builds each row it makes from this file's own "
        "field set (_ROW_FIELDS) and names its errors and failure codes with this file's prefix, so the rows made "
        "and the rows checked come from one field set.\n\n"
        "What the parts must agree on, checked where the bundle and store are held (_validate_rows, _saved_capture, "
        "and capture_local_bundle, which makes the record): every row is one of the files the bundle declares "
        "(each input, each working copy, each requested output, in that order), at most once, in that order, of "
        "the declared format, its bytes still in the store and measuring what the reference says (the reference "
        "is 'artifact_' followed by the digest); a row is in artifacts exactly when it matches; two rows sharing a "
        "path share the bytes. Each loss is one failure whose code carries the file's direction, role, ordinal and "
        "path after a colon: 'sealed_artifact_digest_mismatch' for bytes that differ from a declared digest, "
        "'unlisted_file_present' for a file found at a path the run's record gives no final measurement for (an "
        "output it does not list, or an input or working copy it records as unavailable at the end), 'bundle_file_unavailable_or_escaped' for a file that is absent though "
        "a digest was declared, or that cannot be opened safely. An absent file with no declared digest adds no "
        "failure: a requested output the program never wrote is already a failure in the run's own record, not a "
        "loss of custody. The recorded failure codes must equal, in any order, those recomputed from the rows, and "
        "complete must equal 'no failures'. A record whose bundle was not validated must hold no files, not be "
        "complete, and hold exactly the one failure that says why (the bundle could not be read, or its "
        "validation's error). Nothing is repaired: a disagreement raises. The form alone accepts an unvalidated "
        "record that lists files; that refusal is made by the read-back and by the source payload, which take "
        "only a record whose bundle was validated.\n\n"
        "What complete covers. Custody only: every file the run's record measured was kept as measured, and nothing "
        "unmeasured was found. It says nothing about whether the program succeeded or its output is good; a "
        "command that ended with an error can have a complete capture of the files it left.\n\n"
        "Paths. _path takes a text and the kind wanted (relative by default, absolute when asked) and returns a "
        "pure path, or raises 'native_hmmer_preparation_capture_path_invalid'. It refuses what is not a non-empty "
        "text, a text holding NUL, carriage return, line feed or backslash, one starting with two slashes, any '..' "
        "component, '.' and '/', the other kind than asked, and any text that is not exactly what the path prints "
        "as. That last refusal makes it strict: a doubled slash, a trailing slash or a './' would print "
        "differently, so such a text is refused instead of being read as the place it resembles, and two passed "
        "paths are equal as paths exactly when their texts are equal. It reads the text only and opens nothing. "
        "Here it is applied to each row's relative path, to the run plan's attempt directory, execution "
        "identifier, operands and executable, to the workspace of the target, to path fields of the bundle's failure details, and to a directory "
        "before a file is read through it; whether the place is a plain file inside its directory and not a link "
        "is decided by the step that opens it.\n\n"
        "When to build a record this way: a later step must decide from files an outside program left behind and "
        "must not trust a file that cannot be shown to be the one the run declared, and it must still see what was "
        "lost and what did not match. The checks that need the bundle and the store run where those are held, and "
        "run again each time the record is read back or published.\n\n"
        "Fixed numbers: none that takes a decision. The values of direction, stage and version are the record's "
        "vocabulary; the characters and components _path refuses are the definition of a safe path text; the "
        "one-mebibyte block in which _retained reads kept bytes to measure them is how much is read at a time and "
        "changes no outcome."
    ),
    "shows": (
        "from function_library.forms.native_hmmer_preparation_capture_contracts import _path, _shape\n"
        "\n"
        "failed = {'version': 'native_hmmer_preparation_capture', 'bundle_artifact_ref': None,\n"
        "    'bundle_validated': False, 'artifacts': [], 'invalid_artifacts': [],\n"
        "    'failures': [{'stage': 'capture', 'code': 'native_hmmer_preparation_sealed_bundle_unavailable',\n"
        "        'record_key': None}], 'complete': False}\n"
        "assert _shape(failed) == failed\n"
        "try:\n"
        "    _shape({**failed, 'complete': 0})\n"
        "except ValueError as error:\n"
        "    assert 'capture_receipt_invalid' in str(error)\n"
        "else:\n"
        "    raise AssertionError\n"
        "assert str(_path('bundle/out.hmm')) == 'bundle/out.hmm'\n"
        "assert str(_path('/work/run', absolute=True)) == '/work/run'\n"
        "for bad in ('a/../b', 'a//b', 'a/', './a', '/a'):\n"
        "    try:\n"
        "        _path(bad)\n"
        "    except ValueError:\n"
        "        pass\n"
        "    else:\n"
        "        raise AssertionError(bad)"
    ),
    "runs": "python",
    "seen_in": (
        ("forms/native_hmmer_preparation_capture_contracts.py",
         "_shape, the closed form of the record and of its file and failure rows; _path, the canonical path text; "
         "_ROW_FIELDS and _PREFIX, which the acquisition file builds its rows and names its codes from"),
        ("acquisition/native_hmmer_preparation_acquisition.py",
         "capture_local_bundle makes the record (artifacts or invalid_artifacts by whether the bytes match, one "
         "failure per loss, complete as 'no failures'); _validate_rows and _saved_capture check the parts against "
         "the declared files, the store and one another; original_source_payload and publish_original_source run "
         "_shape and take only a record whose bundle was validated; _plan, _target_plan and _validate_failures "
         "apply _path, and _directory and _confined_reader apply it before walking down from the directory one "
         "component at a time without following links"),
        ("records/native_record_identity.py",
         "finite_json_copy, which gives _shape a copy holding only finite plain data"),
    ),
    "leads_to": (
        ("acquisition/lessons/native_blast_acquisition/capture_local_bundle/"
         "custody_of_a_finished_run_is_taken_once_into_the_store_and_every_later_reading_is_a_check_of_what_was_kept.py",
         "the whole path that makes this record, saves it once and reads it back, and how a file whose path passed "
         "_path is opened without following links and its stored bytes measured again"),
        ("acquisition/lessons/native_blast_acquisition/original_source_payload/"
         "the_source_of_a_kept_run_is_named_by_the_original_attempt_and_published_only_after_everything_it_cites_is_measured_again.py",
         "where the record is checked again before a source citing its files is published"),
        ("acquisition/lessons/native_hmmer_preparation_acquisition/validate_original_bundle/"
         "a_finished_runs_own_record_is_trusted_only_when_what_the_request_implies_is_recomputed_and_every_failure_is_accounted_for.py",
         "the validation of the run's sealed bundle that this record depends on, which is why an output the program "
         "never wrote is already a failure there"),
        ("forms/lessons/native_fluorescence_contracts/validate_fluorescence_native_capture/"
         "the_record_of_files_kept_from_a_run_answers_file_by_file_to_what_the_plan_says_the_run_should_leave.py",
         "the same kind of record for two other program families, where the form itself is tied to its plan (by "
         "the plan's digest and two receipts, or by holding the plan and the sealed bundle), refuses two identical "
         "failure rows, and has no complete field and no list of unmatched files"),
    ),
}
