LESSON = {'topic': 'Reading one mapped minimap2 PAF row: strict about its structure, keeping an odd optional value as '
          'an issue instead of rejecting the row',
 'use_when': "reading one line of an aligner's tabular output into typed fields, where a line whose "
             'structure is broken must be refused with a code but a single optional value outside its range '
             'should be kept and marked, so one bad tag does not lose the placement',
 'files': ('task.py',),
 'says': 'parse_minimap2_paf_row(line, native_version=None) takes one PAF line (str or ASCII bytes, at most '
         'one trailing newline) and returns query_name, query_length, query_interval, strand, '
         'reference_name, reference_length, reference_interval, matching_bases, block_length, '
         'mapping_quality, mapping_quality_available, the typed tags, base_alignment_available (a cg tag is '
         'present), cigar, cs, native_alignment_type (the tp tag: P, S, I or i), native_line (the line '
         'itself) and issues. Two kinds of fault are kept apart, as its docstring says: malformed syntax or '
         'types reject the row, an invalid optional value is kept with an issue. It raises ValueError for '
         'fewer than 12 columns, a non-integer number, an empty name or one with spaces, a strand other than '
         "'+' or '-', an interval outside its sequence or empty, matching bases above the block length, a "
         "mapping quality above 255, a malformed or repeated tag ('native_paf_duplicate_tag:NM'), and a base "
         'path from cg or cs that does not consume exactly the reported intervals, that differs between cg '
         'and cs, or whose counts contradict matching_bases and block_length. It does not raise, but adds an '
         'issue, for a tp outside P, S, I, i, for a known tag of the wrong type, and for a known tag outside '
         'its domain (dv or de outside 0 to 1, zd above 3, a negative NM, cm, rl, nn or zd); negative AS and '
         'ms are valid, as its comment says, since they are alignment scores. An unmapped row (--paf-no-hit) '
         "is outside what it reads and is refused by the interval check. Its fixed numbers are the format's "
         'own and pass for that reason: the 12 mandatory PAF columns, mapping quality 0 to 255 with 255 read '
         'as \'not available\' (mapping_quality_available False; the read-mapping document: "MAPQ255 remains '
         'missing"), the value ranges of SAM-typed tags (printable characters, the B-array integer widths), '
         "and the ranges of minimap2 2.31's own tags, to which the module pins its reading. No decision of "
         'an Episode turns on any of them. The mapping code shares it as its reader of a PAF row: '
         'records/read_mapping_values.parse_paf_line calls it (its docstring: "Shared native parser for '
         'publication, admission and later site use") on each line of a mapping\'s output, and a row it '
         "refuses is written to the mapping's error file with its line number, byte window and code while "
         'the other rows go on (the read-mapping document: "Independent malformed rows retain exact '
         'source/error windows while valid siblings survive"); the sequence site comparison reads the '
         'retained row again with it and checks the row still names the same operands, strand, quality and '
         'type as the published placement, and build_minimap2_placement_sheet parses with it.',
 'shows': 'from function_library.grading.minimap2_grading_inputs import parse_minimap2_paf_row\n'
          '\n'
          'line = '
          '"read1\\t12\\t0\\t10\\t+\\tref1\\t20\\t5\\t14\\t8\\t10\\t60\\ttp:A:P\\tNM:i:2\\tnn:i:0\\tcg:Z:5M1I4M\\tcs:Z::5+a:2*ga:1"\n'
          'row = parse_minimap2_paf_row(line, native_version="2.31")\n'
          'assert row["query_interval"] == [0, 10] and row["reference_interval"] == [5, 14]\n'
          'assert row["native_alignment_type"] == "P" and row["issues"] == []\n'
          'odd = '
          'parse_minimap2_paf_row("r\\t10\\t0\\t10\\t+\\tref\\t10\\t0\\t10\\t10\\t10\\t255\\ttp:A:X\\tdv:f:1.5")\n'
          'assert odd["mapping_quality_available"] is False\n'
          'assert [issue["code"] for issue in odd["issues"]] == ["native_alignment_type_invalid", '
          '"native_tag_value_out_of_domain"]\n'
          'try:\n'
          '    parse_minimap2_paf_row(line.replace("\\t8\\t10\\t60", "\\t8\\t11\\t60"))\n'
          '    raise AssertionError("a block length that contradicts the path was accepted")\n'
          'except ValueError as error:\n'
          '    assert str(error) == "native_paf_block_length_mismatch"\n',
 'runs': 'python',
 'leads_to': (('records/lessons/read_mapping_values/parse_paf_line/a_row_an_outside_program_prints_is_kept_tied_to_its_place_and_its_input_proved_against_the_input_bytes_and_what_it_lacks_says_why.py',
               'how the mapping code wraps this reader: each row kept with its place, the input it stands on '
               'and a reason for every value it lacks'),
              ('readers/lessons/read_mapping/project_output/what_the_program_finished_is_kept_and_what_failed_is_recorded_with_its_place.py',
               'what happens to a row this reader refuses: it goes to an error file with its place while its '
               "siblings go on, and how the run's ending is recorded"),
              ('grading/lessons/minimap2_grading_inputs/build_minimap2_placement_sheet/joining_operand_lengths_and_sequences_without_letting_them_change_the_placement.py',
               "what is built from a parsed row: the placement sheet, with the caller's names, lengths and "
               'sequences checked against it'))}
