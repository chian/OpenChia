LESSON = {'topic': 'Reading the printed output of a search or alignment program in layers (every line with its exact '
          'text and place, typed records, one native result with a status), so that nothing is dropped or '
          'guessed, a damaged line costs only itself, and an output cut short is told from one that is empty',
 'use_when': 'a step of a go must act on what an outside program printed in a fixed text format or returned '
             'as JSON, where the program may have stopped half way, printed nothing, or printed a damaged '
             'line, and every number taken from it must be traceable to the bytes it came from',
 'files': ('task.py',),
 'with': ('iter_hmmalign_stockholm_events', 'iter_hmmalign_stockholm_records'),
 'says': "Point. Before anything is concluded from a program's output, it is read into controlled data by "
         'layers that each do one kind of work: every line once, with its exact text and its place (line '
         "number and byte interval in what was supplied); then typed records in the program's own units (an "
         'alignment, a query, a hit region, a table row); then one native result that keeps every supplied '
         'text whole and says, by a status, whether the output was whole. The sheet built next (joins and '
         'measures) starts from that native result and never reads the text again. The readers open no path '
         'and resolve no reference: they are handed text, bytes or lines. They select, rank, retry and '
         'conclude nothing.\n'
         '\n'
         'What every reader of the family does.\n'
         '- Every row has a record key and a locator back to its bytes, and the exact text stays beside the '
         'numbers (the alignment reader keeps a copy of every original line event; the table readers keep '
         'the raw columns beside the parsed ones), so a number that was made empty can still be seen as it '
         'was printed.\n'
         '- A fault of the output costs only itself. A field that cannot be read is empty, with an issue '
         "naming the field and the printed text, and the row's other fields stay: a hit with one unreadable "
         'E-value is still a hit with its score. In the alignment reader and the table readers a line that '
         "fits nothing is an issue with its place (the nucleotide table makes it an 'invalid' row), and "
         'reading goes on; the report readers keep a line that fits no marker as an annotation, statistic or '
         'header record with its place, except the protein bundle reader, which passes over such a line when '
         'it holds no colon. A value that cannot be read is empty, never 0 and never a default. A record cut '
         'short is still returned with the rows read so far.\n'
         '- A fault of the caller is refused: a program outside the family, an argument of the wrong kind, a '
         'stream that is not lines raise ValueError. What the program printed is reported; what the caller '
         'supplied wrongly stops the call.\n'
         "- Whether the output is whole is read from the program's own end markers and said apart from how "
         'many rows it holds, so the absence of a row is not read as a finding when the output may simply be '
         'unfinished.\n'
         "- The streaming readers hold at once no more than the program's own unit: one line, one alignment, "
         'one query, one target block or one locus, so an output of any size can be read; the parse '
         'functions that give the native result gather all of it.\n'
         '\n'
         'The layers and the status, reader by reader.\n'
         "- Profile alignment (Stockholm): iter_hmmalign_stockholm_events yields one event per line ('raw' "
         'exactly as supplied, 1-based line, 0-based half-open UTF-8 byte interval; a line that does not fit '
         'is its own kind, malformed_annotation or malformed_sequence); iter_hmmalign_stockholm_records '
         "gathers one alignment's events into rows, column annotations and issues, ending a record at '//', "
         'at a new header, or at the end of the text; parse_hmmalign_stockholm gives the result one status, '
         "the first that holds: 'missing' (no record), 'truncated' (a record without '//'), 'invalid' (no '# "
         "STOCKHOLM' header or a version other than 1.0), 'completed' (whole, with rows), 'completed_empty' "
         '(whole, no rows). The status is about the output, not the health of each row: a completed result '
         'can hold a row whose symbols or widths are invalid, and the row says so.\n'
         '- Protein searches: iter_hmmer_table_rows reads the hit and domain tables, '
         'iter_hmmer_stdout_queries reads the printed report one bundle per query, and '
         "parse_hmmer_search_artifacts puts the texts of one run together. A query not closed by '//' is "
         'returned with complete false and hmmer_query_terminator_missing. completion.output_complete is '
         "true only if every text carries the program's '[ok]' line; it is read from the marker alone, "
         'wherever it stands, so an unclosed query shows on the query and not there. hit_population_complete '
         "is left empty, and the sheet checks only a caller's claim of it. With no report given, the queries "
         'are made from the names the tables carry, with no length. Checkpoint texts are cut into records at '
         "each '//' and an unfinished last record is kept with complete false.\n"
         '- Nucleotide searches: iter_nhmmer_tblout_rows reads the table and iter_nhmmer_stdout_records the '
         'report as typed records (header, query_start, locus, query_end, completion); '
         "parse_nhmmer_artifacts keeps each file under its role with a status: 'complete' only if its last "
         "non-empty line is '[ok]' and, for the report, every query was closed by '//'; 'partial' otherwise, "
         "with an issue saying which; 'incompatible' when the file declares the other program, and then "
         "every row and locus read from it is marked invalid; 'unsupported' for any other role, kept and "
         'never read.\n'
         '\n'
         'Where the readers differ in what a damaged line becomes, and when each is wanted.\n'
         "- A table row with too few columns: the protein reader yields an 'issue' event and no row; the "
         "nucleotide reader yields the row with status 'invalid' and every field it could read, so every "
         "non-comment line of the table is a row with a status ('valid', 'partial', 'invalid'). Take the "
         'second when a later step must point at or count every line; the first when only usable rows should '
         'be rows.\n'
         '- In the protein report, a line of the hit list with too few fields or a number that cannot be '
         'read is passed over with no issue, so the hit is simply absent and a domain of that target finds '
         'no hit; the table reader, by contrast, reports a damaged field and keeps the row. Report it where '
         'a missing hit matters.\n'
         '- A dash where a number belongs: the protein readers leave the field empty with no issue; the '
         'nucleotide readers leave it empty with nhmmer_missing_native_field.\n'
         '- Text that is not UTF-8: the alignment reader takes only str and refuses text it cannot encode; '
         'the protein readers report the line (hmmer_native_not_utf8) and go on; the nucleotide readers read '
         "it with replacement characters, report nhmmer_invalid_utf8 and keep the line's bytes in hex.\n"
         '- A program printed in a file that differs from the one selected: the protein reader reports it '
         'and reads on; the nucleotide reader marks the file incompatible and its rows invalid. A version '
         'that differs is reported by both and the reading goes on. The alignment reader checks only the '
         "format's version.\n"
         '\n'
         "Fixed values: the markers ('# STOCKHOLM', '1.0', '//', '[ok]', 'Query:', '>>'), the column counts "
         "of the tables, and the status words are the formats' own; no decision of an Episode turns on them.",
 'shows': 'import io\n'
          'from function_library.readers.hmmalign_inputs import parse_hmmalign_stockholm\n'
          'from function_library.readers.hmmer_search_inputs import iter_hmmer_table_rows\n'
          'from function_library.readers.nhmmer_inputs import iter_nhmmer_tblout_rows\n'
          '\n'
          'text = "# STOCKHOLM 1.0\\n\\nseqA  ACDEF-GHik\\n#=GC RF  xxxxxxxx..\\n//\\n"\n'
          'whole = parse_hmmalign_stockholm(text, artifact_ref="out", engine_version="3.4")\n'
          'assert whole["status"] == "completed" and whole["artifacts"]["stockholm"] == text\n'
          'assert whole["alignments"][0]["rows"][0]["locator"]["line"] == 3\n'
          'cut = parse_hmmalign_stockholm(text.replace("//\\n", ""), artifact_ref="out", '
          'engine_version="3.4")\n'
          'assert cut["status"] == "truncated" and cut["alignments"][0]["rows"][0]["name"] == "seqA"\n'
          'assert cut["issues"][0]["code"] == "hmmalign_stockholm_terminator_missing"\n'
          'assert parse_hmmalign_stockholm("", artifact_ref="out", engine_version="3.4")["status"] == '
          '"missing"\n'
          '\n'
          'row = "contig1 - site1 - 1 8 101 108 99 110 500 + 1e-05 30.5 0.1 -\\n"\n'
          'rows = list(iter_nhmmer_tblout_rows(row + row.replace(" 101 ", " x ") + "contig2 - site1 - 1 '
          '8\\n",\n'
          '                                    program="nhmmer", artifact_ref="t"))\n'
          'assert [r["status"] for r in rows] == ["valid", "partial", "invalid"]\n'
          'assert rows[1]["raw_fields"]["ali_from"] == "x" and rows[1]["native"]["score_bits"] == 30.5\n'
          'short = list(iter_hmmer_table_rows(io.StringIO("sp|P3|Z - q1 -\\n"), program="phmmer", '
          'role="tblout", artifact_ref="t"))\n'
          'assert [e["kind"] for e in short] == ["issue"] and short[0]["data"]["code"] == '
          '"hmmer_truncated_table_row"\n',
 'runs': 'python',
 'seen_in': (('readers/hmmalign_inputs.py',
              'the three layers of the alignment reader: iter_hmmalign_stockholm_events, '
              'iter_hmmalign_stockholm_records, parse_hmmalign_stockholm and its five status words'),
             ('readers/hmmer_search_inputs.py',
              'iter_hmmer_table_rows and iter_hmmer_stdout_queries read the texts, '
              "parse_hmmer_search_artifacts puts them together and reads '[ok]' into completion; "
              "parse_hmmer_api_result gives a service's JSON the same native shape"),
             ('readers/nhmmer_inputs.py',
              'iter_nhmmer_tblout_rows (every row with a status) and iter_nhmmer_stdout_records (typed '
              'records, one locus held); parse_nhmmer_artifacts gives each file its status'),
             ('grading/hmmer_graders.py',
              'grade_hmmer_native_artifacts: parse, then the sheet, then the calculator, for each program of '
              'the family in one step'),
             ('readers/hmmer_alignment_preparation_data.py',
              "reads a run's alignment operand with the record layer (text after a bad byte is cut off, "
              "never guessed); a record that is invalid or has issues keeps that operand's population from "
              'being marked complete'),
             ('records/native_hmmer_*_values.py',
              '_stockholm reads operand alignments through parse_hmmalign_stockholm and takes a row as a '
              'valid operand only when its geometry, symbols and identity are valid'),
             ('jobs/native_hmmer_result_*.py',
              'grades the captured output of a native run through the same readers')),
 'leads_to': (('readers/lessons/nhmmer_inputs/build_nhmmer_sheet/two_accounts_of_one_thing_are_joined_only_where_exactly_one_matches_and_every_printed_number_agrees.py',
               'The next stage: the native result joined to the other files of the run and to what the '
               'caller declares, only where exactly one candidate matches and every printed number agrees.'),
              ('readers/lessons/hmmer_search_inputs/iter_hmmer_stdout_queries/one_reading_adjusted_to_each_program_how_rows_are_keyed_how_much_is_held_and_which_side_is_the_model.py',
               "What each program's reader adjusts in this reading: how rows are keyed where names repeat, "
               'the lighter forms that hold less at once, and which side is the model in a program and its '
               'dual.'),
              ('readers/lessons/hmmer_search_inputs/build_hmmer_search_sheet/from_the_program_s_text_to_scores_each_stage_does_one_kind_of_work.py',
               "The whole path from the program's text to scores, with the stage that builds the sheet, the "
               'calculators, and where the path is used.'),
              ('readers/lessons/hmmalign_inputs/posterior_bin_bounds/a_measure_taken_from_printed_output_claims_no_more_than_was_printed.py',
               'What the sheet measures from the rows this reading gives, and why a count that could not be '
               'read is left empty and not zero.'))}
