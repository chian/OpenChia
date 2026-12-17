LESSON = {'topic': 'Variation: refusing, at the boundary of a step whose sheet is saved and read again, any value '
          "that is not plain strict JSON, in three forms: by the caller's code, by a default code at every "
          'entry, or by a code naming the path to the offender with a checked copy to go on with',
 'use_when': 'a reader, a sheet builder or a grader takes data from another step (a native result, '
             'references, declared facts, settings) and keeps it inside a record that is saved as JSON, '
             'compared later or used in a key, so that a value of another type, a non-finite number or a key '
             'that is not text must stop at the door and not travel on',
 'files': ('task.py',),
 'says': 'Point. A value may enter a kept sheet only if it is built of dicts whose keys are all text, lists, '
         'null, text, whole numbers, finite decimal numbers and true or false, each of exactly that type: a '
         'tuple, a set, bytes, a subclass of a number, any other object, a number used as a key, NaN and '
         'infinity are refused with ValueError. The check is by exact type, not by what json.dumps would '
         'quietly coerce, so what is saved reads back as the same thing. It refuses loudly and changes '
         "nothing it accepts. Only what the caller supplies is refused this way; a fault in the program's "
         'own output is reported on its row instead (see the lesson on reading in layers). Past this check, '
         'each sheet builder checks the shape of every row of the native result it is handed and sets a row '
         'of the wrong shape aside with an issue rather than refusing the call: the protein sheet keeps the '
         'row whole inside hmmer_native_row_identity_invalid and empties a native number that is not a '
         'number with an issue naming the field; the nucleotide sheet names the row by its index '
         '(nhmmer_invalid_native_row); the alignment sheet gives hmmalign_native_sequence_row_invalid.\n'
         '\n'
         'The three forms, and when each adjustment is wanted.\n'
         '- require_finite_json(value, code) (alignment): returns nothing and raises the code the caller '
         'passes, so the failure says which input was refused. It also runs strict json.dumps with '
         'non-finite numbers forbidden, so a value nested too deep is refused with the same code; the other '
         "two let Python's RecursionError through. build_hmmalign_sheet checks the native result and the "
         'inputs on entry and its own sheet on exit, the only one of the three readers that checks what it '
         'gives as well as what it takes; the alignment grader checks its sheet, its parameters and its '
         "scores the same way. Take this form when the step's own output is what is saved.\n"
         '- finite_json(value, code=...) (protein searches): returns nothing, with one default code '
         '(hmmer_nonfinite_or_nonjson_input). Every public entry of the reader calls it first on what the '
         "caller supplied (artifact references, the provider's whole payload, the texts, checkpoints, the "
         'engine version, and in the sheet the native result and the inputs), so a bad supplied value is a '
         'refusal of the call and never a row with a hidden fault. The protein grader imports it for its '
         'sheet and parameters, and for its own result under a code of its own.\n'
         '- finite_json(value, name=...) (nucleotide searches): returns a deep copy, and the error names the '
         "path of the first offender ('nhmmer_nonfinite_json:inputs/a/0', "
         "'nhmmer_invalid_json_type:inputs/a'). The reader calls it on the texts and their references, the "
         'sheet on the native result and the inputs, and the sheet works on the copy, so what it keeps '
         "shares nothing with the caller's object; the nucleotide grader imports it for its sheet and "
         'parameters. Take this form when the structure is large, so a refusal must say where, and when the '
         'step goes on to change or keep what it was handed.\n'
         '\n'
         'No fixed numbers.',
 'shows': 'from function_library.readers.hmmalign_inputs import require_finite_json\n'
          'from function_library.readers.hmmer_search_inputs import finite_json as protein_check\n'
          'from function_library.readers.nhmmer_inputs import finite_json as nucleotide_check\n'
          '\n'
          'require_finite_json({"a": [1, 2.5, None, True, "x"]}, "not_json")\n'
          'protein_check({"artifact": "a1", "span": [0, 10]})\n'
          'data = {"a": [1, 2.5, None, True, "x"]}\n'
          'copy = nucleotide_check(data, name="inputs")\n'
          'assert copy == data and copy is not data and copy["a"] is not data["a"]\n'
          'for check, bad, code in ((lambda v: require_finite_json(v, "not_json"), {"a": float("nan")}, '
          '"not_json"),\n'
          '                         (protein_check, {1: "a"}, "hmmer_nonfinite_or_nonjson_input"),\n'
          '                         (lambda v: nucleotide_check(v, name="inputs"), {"a": [float("nan")]}, '
          '"nhmmer_nonfinite_json:inputs/a/0"),\n'
          '                         (lambda v: nucleotide_check(v, name="inputs"), {"a": (1, 2)}, '
          '"nhmmer_invalid_json_type:inputs/a")):\n'
          '    try:\n'
          '        check(bad)\n'
          '    except ValueError as error:\n'
          '        assert str(error) == code\n'
          '    else:\n'
          '        raise AssertionError(bad)\n',
 'runs': 'python',
 'seen_in': (('readers/hmmalign_inputs.py',
              "require_finite_json: the caller's code, strict json.dumps, and the check on entry and on exit "
              'of build_hmmalign_sheet'),
             ('readers/hmmer_search_inputs.py',
              'finite_json with its default code, called first by every public entry'),
             ('readers/nhmmer_inputs.py',
              'finite_json returning a checked copy and naming the path of the offender'),
             ('grading/hmmalign_grader.py',
              'imports require_finite_json for its sheet, parameters and scores'),
             ('grading/hmmer_search_grader.py',
              'imports the protein finite_json for its sheet, its parameters and its result'),
             ('grading/nhmmer_grader.py', 'imports the nucleotide finite_json for its sheet and parameters')),
 'leads_to': (('readers/lessons/hmmalign_inputs/parse_hmmalign_stockholm/a_program_s_printed_output_is_read_in_layers_with_every_place_kept_and_a_status_that_says_whether_it_is_whole.py',
               "How a fault in the program's own output is reported on its row and the reading goes on, "
               'instead of being refused at the boundary as a bad input is.'),
              ('readers/lessons/blast_hsp_site_inputs/validate_blast_hsp_column_sheet/a_saved_sheet_carries_its_inputs_and_is_made_again_from_them_and_refused_unless_identical.py',
               'What the strict check serves: a saved sheet is made again and compared exactly, where true '
               'is not 1 and 1 is not 1.0.'))}
