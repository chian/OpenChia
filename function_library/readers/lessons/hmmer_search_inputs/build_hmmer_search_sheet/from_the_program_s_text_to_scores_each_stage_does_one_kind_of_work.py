LESSON = {'topic': 'Pathway: the output of a search program becomes controlled rows, then a sheet joined to the '
          'inputs that were supplied, then inspectable measures, in three stages that each do one kind of '
          'work',
 'use_when': "building the path from an outside program's saved output to numbers an Episode can be told, "
             'where the output may be damaged, the inputs are known only from outside it, and the measures '
             'must be inspectable and repeatable',
 'files': ('task.py',),
 'says': "The path, with what each stage does and does not do. (1) Reading (this file's parsers: "
         "parse_hmmer_search_artifacts for the program's texts, parse_hmmer_api_result for a hosted "
         "service's JSON, the iter_ readers for large texts) turns saved output into rows of one native "
         "shape, each with its record key, its locator back to the bytes, the program's own numbers, and its "
         'issues. It selects nothing, retries nothing, concludes nothing, and what it could not read is an '
         'issue on the row or on the result, never a guess (one exception: a line of the printed hit list '
         'that cannot be read is passed over without an issue). (2) The sheet (build_hmmer_search_sheet) '
         "adds what only the caller's inputs can give: the operands joined by exact identity, lengths, "
         'intervals in one convention, the alignment quantities, and the contradictions between what the '
         'caller says of the fetch and what was read. It leaves the scores to stage three. (3) The '
         'calculators (grading/hmmer_search_grader.py) turn the sheet into scores, each with its inputs, '
         'formula, units and population written beside it, and with a stated reason where an input was '
         'missing; the default settings are empty and a setting it does not know is an error (its docstring: '
         'no overall confidence, E-value transform, native rerun or acquisition occurs). The dispatch that '
         'picks the reader, sheet and calculator for each program of the family is '
         'grading/hmmer_graders.py.\n'
         '\n'
         'Where the path is used. The native result job of the library reads the captured files, grades them '
         'with the dispatch and then, when a result held several queries, rebuilds the sheet and the scores '
         "once for each query with that query's own supplied description (records/native_hmmer_*_values.py), "
         'since the single query slot of the inputs cannot serve several. The profile scan tool grades the '
         'texts of its scan in the same step that ran it. Beyond the sheet the rows are selected by the '
         'projections of the native result views, which grade and publish nothing.\n'
         '\n'
         'Each stage reports the faults it can see: a bad line is an issue of the reader (but see the '
         'exception above), a length that two sources give differently is an issue of the sheet, an input a '
         'measure lacks is a stated reason in the calculator. The nucleotide programs and the profile '
         'alignment program have their own reader, sheet and calculator of the same three stages.',
 'seen_in': (('readers/hmmer_search_inputs.py',
              'stage one (the parsers) and stage two (build_hmmer_search_sheet)'),
             ('grading/hmmer_graders.py', 'the dispatch that runs the three stages for each program'),
             ('grading/hmmer_search_grader.py',
              'stage three: the calculators and the written definition of each measure'),
             ('jobs/native_hmmer_result_*.py',
              'grades the captured output of a native run and selects its rows'),
             ('records/native_hmmer_*_values.py',
              '_join_multiple_queries: the sheet rebuilt once for each query'),
             ('tools/hmmer_profile_scan.py',
              'grades the three texts of a profile scan in the unit that ran it')),
 'leads_to': (('readers/lessons/hmmalign_inputs/parse_hmmalign_stockholm/a_program_s_printed_output_is_read_in_layers_with_every_place_kept_and_a_status_that_says_whether_it_is_whole.py',
               "Stage one: how the program's texts are read in layers into rows with their places kept and a "
               'status that says whether the output is whole.'),
              ('readers/lessons/nhmmer_inputs/build_nhmmer_sheet/two_accounts_of_one_thing_are_joined_only_where_exactly_one_matches_and_every_printed_number_agrees.py',
               'Stage two: how the native result is joined to the inputs the caller supplied, only where '
               'exactly one candidate matches and every printed number agrees.'),
              ('grading/lessons/sequence_composition_grader/grade_sequence_composition/a_tools_output_is_graded_in_two_steps_a_kept_sheet_then_scores_that_measure_and_judge_nothing.py',
               'Stage three: how the calculator works out the scores from the saved sheet alone, each with '
               'its definition, measuring and judging nothing.'),
              ('grading/lessons/blast_graders/grade_blast_result/one_entry_grades_every_report_of_a_tool.py',
               'The one entry that picks the reader, the sheet and the calculator for each program, so that '
               'grading is done by code and never chosen.'),
              ('readers/lessons/hmmer_native_result_views/validate_native_hmmer_result_selector/a_receiver_picks_families_rows_and_measures_in_a_closed_selector_refused_unless_the_run_behind_it_could_hold_them.py',
               'What is done with the rows after the sheet: a receiver picks families, rows and measures in '
               'a closed selector.'))}
