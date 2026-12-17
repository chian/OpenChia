LESSON = {'topic': "Variation: one way of reading a program's output, adjusted to each program of a family: how a row "
          'is keyed where names repeat, how much is held at once, which side is the model in a program and '
          'its dual, and what the program prints of itself',
 'use_when': 'writing the reader for another program whose output repeats names, interleaves one item over '
             'several blocks, runs in rounds, is too large to hold, comes from a web service as JSON, or '
             'swaps the roles of query and target with a sister program',
 'files': ('task.py',),
 'with': ('iter_hmmer_stdout_events', 'parse_hmmer_api_result'),
 'says': 'The reading itself is the same for every program of the family (lines with their places, typed '
         'records, a native result with a status; see the lesson it leads to). What is adjusted, program by '
         "program, answers a property of that program's output. A designer makes the same adjustment when "
         "the new program's output has the same property.\n"
         '\n'
         '1. How a row is keyed where names alone do not identify it.\n'
         '- One item printed in pieces over several blocks (an interleaved alignment): a row is the pieces '
         'of one name joined in block order, keyed by name and occurrence (the 0-based count of that name '
         'inside a block). When the blocks hold different counts of a name, the row is still returned, but '
         'identity_unambiguous is false and no record of the caller is joined to it by its name (the '
         'docstring: never used to join metadata); its place can still match it to a carried-over seed row. '
         'A per-residue annotation is attached only where, in that block, its lines for the name and tag are '
         'as many as the rows of that name; per-sequence annotations are listed with '
         "sequence_annotations_joined saying whether they are certainly that row's. A block's width is "
         'measured (from its column mask line, else the one most common width of its rows, else unknown), '
         'never assumed.\n'
         '- Rounds of an iterative search: a target is told apart by its round and the order of its block in '
         "the round, since it can appear in every round. The round's own numbers are read from the '@@' "
         "lines (new targets, model size, the new alignment's size, converged or continuing); a hit is "
         'marked included or not by the threshold line and, for the iterative program, new or dropped by its '
         'printed flag. A domain is given its hit only when exactly one hit of the same round has that '
         "target's name, and a printed alignment is attached only to exactly one domain; otherwise an issue "
         "says so. Checkpoint texts (the model at a round's start, the alignment included at its end) are "
         'kept with their round.\n'
         "- A web service's JSON (parse_hmmer_api_result): the nesting is exact, so a domain needs no join "
         "to its hit; every row keeps its JSON pointer and its index in the provider's arrays and nothing is "
         'renumbered or filtered, so a later filtered list can point back to the exact element. The query is '
         'not given as a label, so its name and length are taken from the first alignment display (the '
         "sequence's name for a scan of models, the model's for a search of sequences), and a later display "
         "that disagrees gets an issue. The provider's flags are kept as given (true, false or null), its "
         'units named as given (domain bias and envelope score in nats, not turned into bits), and '
         'completion is left unknown (output_complete and hit_population_complete null, beside the '
         "provider's status and page count); the sheet checks a caller's claim of a whole hit population "
         "against the service's own count. Want this whenever a program can be reached both by running it "
         'and through a service: one native shape, so the same sheet builder and grader read both.\n'
         '- The nucleotide report keys a query by its occurrence in the report and a locus by its order '
         "under the query; the first word after '>>' is the target's name, or its accession when the "
         "report's header says accessions were preferred, and the printed word is kept as target_display_id "
         'either way.\n'
         '\n'
         '2. How much is held at once. Each reader has a lighter form, and the adjustment is what that form '
         'must carry so nothing is lost:\n'
         "- iter_hmmalign_stockholm_rows yields the rows one by one, each carrying its alignment's "
         'completeness, column annotations and issues: a row alone cannot say its alignment was cut short, '
         'so the facts of the whole travel on each part. For a consumer that works row by row.\n'
         '- iter_hmmer_stdout_events yields query, hit, domain, iteration, statistic, annotation and issue '
         'events and holds at most one target block. A hit is made from its own line by giving the query '
         "reader the context it needs (the query header, the round, the hit list's header and, past the "
         'threshold, a copy of the threshold line); a domain is made when its block ends. The domain-to-hit '
         "association is left out: the domain carries its target's name and block ordinal, and the docstring "
         "leaves the join to the caller's exact, ambiguity-aware join. A query event cannot yet know whether "
         'the query ended, so its complete is null and the end comes later as an annotation with '
         "native_query_terminated. The query's 'Accession:' line comes as a statistic event with its raw "
         'text and is not put on the query or its hits, as the bundle form does. For a caller that writes '
         "each row to a store as it goes (the docstring names a database) and should not hold a query's hit "
         'list; take the bundle form (iter_hmmer_stdout_queries, one query at a time) when hits, domains and '
         'rounds are wanted together.\n'
         '- iter_nhmmer_stdout_queries keeps only the query summaries of the report (locus count, '
         'statistics, terminated) and never collects the loci, for a step that needs how many hit regions '
         'each query had.\n'
         'No other code of the library calls these three lighter forms (it uses the record layer or the '
         'whole parse); they are the forms to copy for a consumer that works piece by piece.\n'
         '\n'
         '3. A program and its dual. Two programs print one layout but swap which side is the model: nhmmer '
         '(a profile against sequences) and nhmmscan (a sequence against profiles); hmmscan and the other '
         'protein programs. One set of functions serves both, chosen by the program argument, and what swaps '
         'is written on the data. Nucleotide: every table row and report locus says what its length column '
         "means (length_field_meaning, 'sequence_length' for nhmmer, 'model_length' for nhmmscan); a table "
         "header that shows the other program's length column, or lacks the hmmfrom or strand column, makes "
         "every row after it invalid, so the column is never read on the wrong axis; the 'Query:' line is "
         'expected to print a model length for nhmmer and a sequence length for nhmmscan; the model line of '
         "a printed alignment carries the query's name in nhmmer and the target's in nhmmscan; the sheet's "
         "model_metadata and sequence_metadata take the query's or the target's record by program. Protein: "
         'joins.model and joins.sequence are the target and the query for hmmscan and the other way round '
         "otherwise, and coordinate_convention names which axis is which; hmmscan's report query is the "
         'sequence, so the model length of round one is not printed there. In both families the hmm '
         'coordinates are model positions and the ali and env coordinates sequence positions, so the '
         'intervals mean the same; only the length column, the labels and the joins move. In later rounds of '
         'the iterative search the model is learned from the round before: the supplied query is not joined '
         'to it and its display name is not checked.\n'
         '\n'
         "4. What a program prints of itself. The nucleotide reader turns the settings in the report's "
         'header into entries with their units and the line they came from: the search-space size (in '
         "million nucleotides from 'database size', or in targets from 'sequence search space'; one name, "
         'two meanings, and the unit says which), the strands searched (watson or crick), and each threshold '
         'with its quantity, operator, number and unit; an unreadable number is empty with an issue, never a '
         'default, and nothing is judged. For a later step that needs the settings a run actually used, from '
         'what the program printed rather than what the caller remembers asking for. The protein reader '
         'reads only the program and version from header comments, and population counts from the pipeline '
         'summary.\n'
         '\n'
         "The markers, column positions, flags and unit names are the programs' own print format; no "
         'decision of an Episode turns on them.',
 'shows': 'import io\n'
          'from function_library.readers.hmmalign_inputs import iter_hmmalign_stockholm_records\n'
          'from function_library.readers.hmmer_search_inputs import iter_hmmer_stdout_events\n'
          'from function_library.readers.nhmmer_inputs import iter_nhmmer_tblout_rows\n'
          '\n'
          'text = ("# STOCKHOLM 1.0\\n\\nseqA ACD\\nseqA ACD\\nseqB ACD\\n#=GR seqB PP 999\\n\\n"\n'
          '        "seqA DE\\nseqB DE\\n#=GR seqB PP 99\\n//\\n")\n'
          '(record,) = iter_hmmalign_stockholm_records(text, artifact_ref="out", engine_version="3.4")\n'
          'first, second, other = record["rows"]\n'
          'assert (first["identity_unambiguous"], second["identity_unambiguous"], '
          'other["identity_unambiguous"]) == (False, False, True)\n'
          'assert other["aligned_sequence"] == "ACDDE" and other["column_annotations"]["PP"]["valid"]\n'
          '\n'
          "report = '''Query:       q1  [L=10]\n"
          'Scores for complete sequences (score includes all domains):\n'
          '    1e-30  100.5   0.1    2e-30   99.0   0.1   1.0   1  sp|P1|X  some protein\n'
          '\n'
          'Domain annotation for each sequence (and alignments):\n'
          '>> sp|P1|X  some protein\n'
          '   1 !   99.0   0.1   2e-30   3e-30       1      10 []       1      10 []       1      10 [] '
          '0.99\n'
          '\n'
          '//\n'
          '[ok]\n'
          "'''\n"
          'events = list(iter_hmmer_stdout_events(io.StringIO(report), program="phmmer", artifact_ref="s"))\n'
          'query = next(e["data"] for e in events if e["kind"] == "query")\n'
          'domain = next(e["data"] for e in events if e["kind"] == "domain")\n'
          'assert query["complete"] is None and domain["target_occurrence"] == 0 and "hit_record_key" not in '
          'domain\n'
          'assert any(e["kind"] == "annotation" and e["data"].get("native_query_terminated") for e in '
          'events)\n'
          '\n'
          'HDR = ("# target name accession query name accession hmmfrom hmm to alifrom ali to envfrom env to '
          'sq len "\n'
          '       "strand E-value score bias description\\n")\n'
          'ROW = "contig1 - site1 - 1 8 101 108 99 110 500 + 1e-05 30.5 0.1 -\\n"\n'
          'scan = list(iter_nhmmer_tblout_rows(HDR.replace("sq len", "modlen") + ROW, program="nhmmscan", '
          'artifact_ref="t"))[0]\n'
          'assert scan["status"] == "valid" and scan["native"]["length_field_meaning"] == "model_length"\n'
          'wrong = list(iter_nhmmer_tblout_rows(HDR.replace("sq len", "modlen") + ROW, program="nhmmer", '
          'artifact_ref="t"))[0]\n'
          'assert wrong["status"] == "invalid" and wrong["issues"][0]["code"] == '
          '"nhmmer_incompatible_tblout_header"\n',
 'runs': 'python',
 'seen_in': (('readers/hmmer_search_inputs.py',
              'iter_hmmer_stdout_queries is the plainest form (one bundle per query, rounds and block '
              'ordinals); iter_hmmer_stdout_events feeds the same private query reader small pieces and '
              'leaves the domain-to-hit join out; parse_hmmer_api_result keeps JSON pointers and array '
              'indices; build_hmmer_search_sheet sets joins.model and joins.sequence by program'),
             ('readers/hmmalign_inputs.py',
              "_parse_record keys interleaved rows by name and occurrence and measures each block's width; "
              "iter_hmmalign_stockholm_rows carries the alignment's facts on each row"),
             ('readers/nhmmer_inputs.py',
              'length_field_meaning on every row and locus, the header check in iter_nhmmer_tblout_rows, the '
              'query axis and alignment labels in iter_nhmmer_stdout_records, the header settings in '
              'parse_nhmmer_artifacts, iter_nhmmer_stdout_queries for summaries without loci'),
             ('grading/hmmer_graders.py',
              "grade_hmmer_api_result grades a service's JSON into the same sheet a local run's texts give")),
 'leads_to': [('readers/lessons/hmmalign_inputs/parse_hmmalign_stockholm/a_program_s_printed_output_is_read_in_layers_with_every_place_kept_and_a_status_that_says_whether_it_is_whole.py',
               'The reading these adjustments are made to: lines with their places, typed records, and one '
               'native result with a status.'),
              ('readers/lessons/nhmmer_inputs/build_nhmmer_sheet/two_accounts_of_one_thing_are_joined_only_where_exactly_one_matches_and_every_printed_number_agrees.py',
               "The rule the caller's own join follows where the event form leaves it out: two accounts are "
               'joined only where exactly one candidate matches and every identifier and printed number '
               'agrees, and rows are joined to what the caller declares by every identifier it gives.'),
              ('grading/lessons/blast_graders/grade_blast_result/one_entry_grades_every_report_of_a_tool.py',
               "How a service's JSON, once read into the same native shape, is graded by the same entry as a "
               "local run's texts."),
              ('readers/lessons/hmmer_search_inputs/build_hmmer_search_sheet/from_the_program_s_text_to_scores_each_stage_does_one_kind_of_work.py',
               'The whole path these readers are the first stage of: the sheet that joins the rows to the '
               'supplied inputs, then the calculators, each stage doing one kind of work.')]}
