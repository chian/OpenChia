LESSON = {'topic': 'Reading the CIGAR of a minimap2 PAF row into a list of operations, refusing anything that is not '
          'exactly that',
 'use_when': "turning an aligner's compact alignment path string into operations that a grader can count "
             'columns from, where a malformed string must fail with a code rather than be read in part',
 'files': ('task.py',),
 'says': "cigar_operations(cigar) returns [{'operation', 'length'}, ...] in order, for a CIGAR made only of "
         'runs of a positive length (no leading zero) and one of M, I, D, N, = and X, and raises ValueError '
         "'invalid_native_paf_cigar' for anything else: an empty string or None, a zero length, another "
         'letter (S, H, P are refused too), or text left over between runs. It reads the whole string or '
         'nothing. In this file it reads the cg tag of a PAF row; the placement path then merges M, = and X '
         'into M and checks that the path consumes exactly the query and reference intervals the row '
         "reports, and agrees with the cs tag's path when both are present. records/read_mapping_values "
         "wraps it, giving (operation, length) pairs and turning the code into that module's ContractError, "
         'for comparing reference sites along a retained placement. It holds no fixed number.',
 'shows': 'from function_library.grading.minimap2_grading_inputs import cigar_operations\n'
          '\n'
          'assert cigar_operations("5M1I4M") == [{"operation": "M", "length": 5}, {"operation": "I", '
          '"length": 1},\n'
          '                                      {"operation": "M", "length": 4}]\n'
          'for bad in ("", "5M0I", "3S7M", "5M x"):\n'
          '    try:\n'
          '        cigar_operations(bad)\n'
          '        raise AssertionError("accepted " + bad)\n'
          '    except ValueError as error:\n'
          '        assert str(error) == "invalid_native_paf_cigar"\n',
 'runs': 'python',
 'leads_to': (('grading/lessons/minimap2_grading_inputs/parse_minimap2_paf_row/reading_one_mapped_placement_row.py',
               "where the path read here must consume exactly the row's reported intervals, agree with the "
               "cs path and with the row's counts, and what in a row is refused and what kept as an issue"),
              ('grading/lessons/minimap2_grading_inputs/cs_operations/reading_a_paf_cs_string_strictly.py',
               'the other path string of a row, which also writes out the bases'),
              ('records/lessons/read_mapping_values/parse_paf_line/a_row_an_outside_program_prints_is_kept_tied_to_its_place_and_its_input_proved_against_the_input_bytes_and_what_it_lacks_says_why.py',
               'where the CIGAR is walked once over the original sequences to say of each asked position '
               'whether it is identical, substituted, a gap, skipped or outside the alignment'))}
