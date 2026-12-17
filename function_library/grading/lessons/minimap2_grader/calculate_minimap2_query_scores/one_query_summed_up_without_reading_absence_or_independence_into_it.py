LESSON = {'topic': 'Summing up every reported placement of one query: counts, unions of covered positions, repeated '
          'and alternative correspondences, and what the count may and may not be read as',
 'use_when': 'summarizing many reported hits or placements of one sequence without counting the same '
             'positions twice, keeping a search that found nothing apart from one whose output was partial '
             'or unknown, and keeping repeated reports of one correspondence apart from independent evidence',
 'files': ('task.py',),
 'says': 'calculate_minimap2_query_scores(sheets, query_metadata=..., output_complete=...) takes the '
         'placement sheets of one exact query (an iterable; None stands for a row whose sheet is missing), '
         "the query's name and length, and whether the mapping's output was complete (True, False, or None "
         "for unknown). It returns 'minimap2_query_scores': how many sheets were received, how many are "
         'valid placements of this query (same name and length), and how many were invalid, missing, joined '
         'to invalid metadata, or without geometry; counts by alignment type, strand and reference; the '
         'union of the query positions spanned and of those paired, with their sizes and coverage of the '
         'query; for each reference, the unions of what was spanned and paired on it and its coverage; exact '
         'duplicate rows; and, from the paired stretches, how many query positions carry the same '
         'correspondence more than once (repeated_correspondence_positions) and how many carry more than one '
         'different correspondence (alternative_correspondence_positions). Every union counts a position '
         "once: its definitions say 'repeated bases counted once'. It never turns missing data into a "
         'measured value. A malformed sheet, a missing one, or one of another query is counted and left out '
         'of the unions, with an issue naming its row. When any row was invalid, missing, badly joined or '
         'without geometry, the paired union, its coverage and the repetition counts are null, and the '
         'values from the rows that could be read stay beside them under their own names '
         '(observed_query_paired_union_positions, observed_geometry_subset). result_meaning says how the '
         'count may be read: no row at all from complete output '
         "is'complete_output_has_zero_reported_placements_not_biological_absence'; placements from complete "
         'output with every row read are '
         "'reported_placements_from_complete_output_not_independent_evidence'; anything else is "
         "'reported_placements_from_partial_or_unknown_output_no_absence_inference'. As its docstring says, "
         'completeness is declared through output_complete and never establishes biological absence; the '
         "reads.map action's description says the same: 'No report means no placement under this recorded "
         "search, not biological absence.' It has no fixed number; a zero denominator gives null. It raises "
         'ValueError for query metadata without a non-empty name and a non-negative integer length, for an '
         'output_complete that is not a bool or None, and for metadata or a result strict JSON cannot store. '
         'Where the owner used it: the reads.map action of the sequence homology evidence Episode calls it '
         'once per staged query, with output_complete True only when minimap2 exited cleanly, its output '
         'files exist and no row failed to project; the summaries are written to an artifact named in the '
         "source's grading ('query_scores_artifact_ref'). Nothing in the library reads that artifact back.",
 'shows': 'from function_library.grading.minimap2_grading_inputs import parse_minimap2_paf_row\n'
          'from function_library.grading.minimap2_grader import calculate_minimap2_query_scores, '
          'grade_minimap2_placement\n'
          '\n'
          'line = "read1\\t10\\t0\\t10\\t+\\tref1\\t20\\t5\\t16\\t9\\t11\\t60\\ttp:A:P\\tcg:Z:4M1D6M"\n'
          'sheet = grade_minimap2_placement(parse_minimap2_paf_row(line), preset="map-ont", '
          'native_version="2.31")["sheet"]\n'
          'query = {"name": "read1", "length": 10}\n'
          'twice = calculate_minimap2_query_scores([sheet, sheet], query_metadata=query, '
          'output_complete=True)\n'
          'assert twice["reported_placement_count"] == 2 and twice["exact_duplicate_row_count"] == 1\n'
          'assert twice["query_paired_union_positions"] == 10 and twice["repeated_correspondence_positions"] '
          '== 10\n'
          'assert twice["result_meaning"] == '
          '"reported_placements_from_complete_output_not_independent_evidence"\n'
          'gap = calculate_minimap2_query_scores([sheet, None], query_metadata=query, output_complete=True)\n'
          'assert gap["query_paired_union_positions"] is None and '
          'gap["observed_query_paired_union_positions"] == 10\n'
          'none = calculate_minimap2_query_scores([], query_metadata=query, output_complete=True)\n'
          'assert none["result_meaning"] == '
          '"complete_output_has_zero_reported_placements_not_biological_absence"\n',
 'runs': 'python',
 'leads_to': (('readers/lessons/read_mapping/project_output/what_the_program_finished_is_kept_and_what_failed_is_recorded_with_its_place.py',
               'where output_complete comes from: the run counted complete only when the mapping ran, '
               'returned 0, was not killed and refused no row'),
              ('grading/lessons/minimap2_grading_inputs/build_minimap2_placement_sheet/joining_operand_lengths_and_sequences_without_letting_them_change_the_placement.py',
               'what each placement sheet holds and why its coverage depends on the joined lengths'),
              ('grading/lessons/blast_grading_inputs/parse_blast_json/a_search_that_found_nothing_is_a_finding_kept_apart_from_a_report_that_says_nothing.py',
               'the same line drawn for a search report: a search that found nothing is a finding of zero, a '
               'report that does not say is never one'),
              ('grading/lessons/sequence_composition_grader/grade_sequence_composition/a_tools_output_is_graded_in_two_steps_a_kept_sheet_then_scores_that_measure_and_judge_nothing.py',
               "the two steps every grader of one tool's output takes, a kept sheet then a calculator that "
               "works only from it, and how a placement and a query are the read mapping's two units of "
               'them'))}
