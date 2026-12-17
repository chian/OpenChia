LESSON = {'topic': 'A path that crosses between steps is plain text already in its one normal form, absolute where it '
          'names a place on the machine and relative where it names a place inside an output folder, with no '
          'way out of its place; a file that crosses is a hash identity, not a location alone; a variation '
          'lets the caller say which kind of path is meant and hands back a path object to reason about '
          'places with',
 'use_when': 'a record handed from one step to another (a job, a plan, a capture of what a run left, a '
             'report going up) names files or folders, and the receiver must be able to trust that each name '
             'is one exact place and, for a file, one exact content, without looking at the disk; choosing '
             'between a check for absolute paths alone and one where the caller says whether the path must '
             'be absolute or relative',
 'files': ('task.py', 'messages/final_to_parent.py'),
 'with': ('validate_file', 'validate_retained'),
 'says': 'A path that crosses between steps is checked as text and only as text, and it is accepted only in '
         'the one spelling it already has as a normal path; anything else is refused, never corrected. A '
         'file that crosses is named by what it holds. Then a record that passes names exactly one place on '
         'every machine, and anything that later reads a file can be checked against the hash it was '
         'declared with. The native form says of itself that its validation performs no decoding and no file '
         'access; the result form says its checks decode no source data and grant no access to what a record '
         'names.\n'
         '\n'
         'The path check, the same in both forms: a non-empty string with no NUL, line feed, carriage return '
         'or backslash; its text equals what the path parser prints back (PurePosixPath), so there is no '
         "doubled slash, no trailing slash and no '.' step; no '..' part, so it cannot climb out of the "
         'place it names; and it is not the root. Every other text raises '
         "ValueError('invalid_fluorescence_path').\n"
         '\n'
         'The file identity, also the same wherever a file crosses: a closed record of artifact_ref, sha256, '
         "size_bytes and format, the sha256 64 lowercase hexadecimal characters, the reference 'artifact_' "
         'followed by that hash, the size a whole number (fluorescence_event_contracts._file). validate_file '
         "is that check, and with saved=True it also requires the format to be the sheet's own "
         '(saved_sheet_incompatible). Where a file and its place go together they go as one closed record of '
         'exactly a file and a path, each checked: validate_retained here, a support input of the job and a '
         'kept file of the capture in the native form; a report input carries the same file identity and '
         'absolute path among its other fields. The same identity goes up to a parent: a saved sheet is '
         'returned as its file identity only, checked again by validate_file on the way, and the return view '
         'grants no access with it.\n'
         '\n'
         'The variation. validate_path, in the result form, is for absolute places alone and hands back the '
         "text unchanged; it lets a leading '//' through, because the path parser keeps two leading slashes "
         "as written. It checks the folder of the later step's plan and the place of a retained saved sheet. "
         'The relative places this form deals in are not paths given by a caller at all: a result declares '
         'its five outputs under fixed names (sheet.json, calculations.json, projection.json, context.json, '
         'diagnostics.json), compared for equality, each present one with its hash and size made into a file '
         'identity. path_value, in the native job form, adds three adjustments. First, the caller says '
         'absolute=True or absolute=False and a path of the other kind is refused, so a relative path cannot '
         'stand where a place on the machine is meant: every input, support and report path, every software '
         'place (the Python home, the module root, each dependency root, each pinned file), the temporary '
         'folder, the execution id and the attempt directory are absolute; only the output prefix is '
         "relative. Second, it also refuses '.' and a leading '//'. Third, it hands back the path object, "
         'and the callers go on to ask questions of places: every output place is the attempt directory '
         'joined with a relative path under the output prefix, and the prefix may not begin with a dot-name, '
         "'tmp' or 'cache', the names the attempt directory's own entries take (the form's owner and started "
         'files are named with a leading dot, and fluorescence_environment sets the temporary and cache '
         'folders at <attempt>/tmp and <attempt>/cache); no input, support or report path may lie inside the '
         "folder of the execution or contain it; and a retained file's path must end in artifacts/<first two "
         "hex digits of its hash>/<hash>, so its place is derived from its content. The result form's "
         'validate_retained does not tie them: it checks the path and the file each on its own, so any valid '
         'absolute path passes with any valid file identity.\n'
         '\n'
         'A designer takes the native form when a record carries both places on the machine and places '
         'inside an output folder, or when the receiver must then reason about places (inside, overlapping, '
         'named by a hash); the absolute-only form is enough where a record carries only absolute places '
         'that are passed on as text. The storage code that opens and creates files '
         "(records/native_storage.path_value) runs the native form's check, with its own error code, so a "
         "path the native form accepts is one it accepts; the absolute-only form lets through '//x', which "
         'that check refuses.\n'
         '\n'
         'Fixed numbers: 64 hexadecimal characters is the length of a sha256; the two-character folder is '
         'how the store lays out kept files; the refused characters and parts are what make a path one text. '
         'None of them takes a decision from an Episode.',
 'shows': 'from function_library.forms.fluorescence_result_contracts import validate_path, '
          'validate_retained\n'
          'from function_library.forms.native_fluorescence_contracts import path_value\n'
          '\n'
          "assert validate_path('/data/run/sheet.json') == '/data/run/sheet.json'\n"
          "assert str(path_value('/data/run/x.fcs', absolute=True)) == '/data/run/x.fcs'\n"
          "assert str(path_value('out/run1', absolute=False)) == 'out/run1'\n"
          "for text in ('/data/../etc', 'relative/x', '/data//x', '/data/', '/'):\n"
          '    try:\n'
          '        validate_path(text)\n'
          '    except ValueError as error:\n'
          "        assert str(error) == 'invalid_fluorescence_path'\n"
          '    else:\n'
          '        raise AssertionError(text)\n'
          "for text, absolute in (('/data/../x', True), ('//x', True), ('out', True), ('/out', False), ('.', "
          'False)):\n'
          '    try:\n'
          '        path_value(text, absolute=absolute)\n'
          '    except ValueError as error:\n'
          "        assert str(error) == 'invalid_fluorescence_path'\n"
          '    else:\n'
          '        raise AssertionError(text)\n'
          "assert validate_path('//x') == '//x'\n"
          "sha = 'ab' * 32\n"
          "kept = {'file': {'artifact_ref': 'artifact_' + sha, 'sha256': sha, 'size_bytes': 3, 'format': "
          "'x'}, 'path': '/store/x'}\n"
          'assert validate_retained(kept) == kept\n'
          "kept['file']['artifact_ref'] = 'artifact_' + 'cd' * 32\n"
          'try:\n'
          '    validate_retained(kept)\n'
          'except ValueError:\n'
          '    pass\n'
          'else:\n'
          "    raise AssertionError('a reference that is not its own hash passed')",
 'runs': 'python',
 'seen_in': (('forms/fluorescence_result_contracts.py',
              'validate_path is the absolute-only form and returns the text; validate_file and '
              'validate_retained pair a place with a file identity; the plan validator checks its folder '
              'with validate_path and a saved sheet with validate_retained; the result validator declares '
              'its outputs by fixed relative names, each present one with a file identity'),
             ('forms/native_fluorescence_contracts.py',
              "path_value: the caller says absolute or relative, '.' and a leading '//' are refused, and the "
              'path object comes back; the job checks the output prefix as relative and its first part '
              'against tmp and cache, every other place as absolute; the run plan refuses an input inside '
              "the execution's folder; the capture requires a kept file's path to be "
              'artifacts/<hash[:2]>/<hash>'),
             ('forms/fluorescence_native_report_contracts.py',
              'validate_report_input imports path_value and checks a report input as a file identity with an '
              'absolute path'),
             ('forms/fluorescence_event_contracts.py',
              '_file is the file identity check every form here calls'),
             ('readers/fluorescence_return_views.py',
              'a saved sheet goes up to a parent as its file identity only, checked by '
              'validate_file(saved=True)'),
             ('findings/evolutionary_history_evidence_terminal_scientific_evidence.py',
              "a run plan's output places are the attempt directory joined with each relative path, listed "
              'beside the owner and started files the form names at the attempt directory'),
             ('records/native_storage.py',
              "path_value is the same code as the native form's, with its own error code; every function "
              'that opens or creates a file calls it first')),
 'leads_to': (('records/lessons/native_storage/read_json/a_file_from_outside_is_read_only_as_one_plain_whole_unambiguous_thing_at_a_path_in_its_one_spelling.py',
               'the same check where files are actually opened and created, with a root absolute and a name '
               'inside it relative'),
              ('records/lessons/native_storage/retain_input/an_outside_program_runs_once_in_its_own_directory_on_measured_input_and_leaves_one_record_published_once.py',
               'how the hash and size a file crosses with are made from its bytes'),
              ('forms/lessons/native_fluorescence_contracts/validate_fluorescence_native_capture/the_record_of_files_kept_from_a_run_answers_file_by_file_to_what_the_plan_says_the_run_should_leave.py',
               "the record of kept files, where a file's place is derived from its hash and each kept file "
               'answers to the plan'),
              ('forms/lessons/native_blast_utility_contracts/validate_native_blast_utility_plan/the_plan_of_one_attempt_fixes_its_identity_directory_paths_environment_and_files_before_it_runs.py',
               'the relative places under the output prefix, named in advance by role'))}
