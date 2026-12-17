LESSON = {'topic': "A measure taken from a program's printed output claims no more than was printed: a binned "
          'probability kept as an interval with its ends, an unread count empty and never zero, a count kept '
          'as numerator and denominator with the rows it was counted over, a printed fraction kept with what '
          'it is a fraction of',
 'use_when': 'turning what an outside program printed coarsely or partly (a probability as one digit, a mask '
             'of columns, a rounded fraction beside a count) into numbers a later grader will average, '
             'compare or divide, where a single number, a zero or a ready-made ratio would claim more than '
             'the program said',
 'files': ('task.py',),
 'with': ('build_hmmalign_sheet',),
 'says': 'Point. The sheet keeps each measure as exactly as the output supports and forms no judgement: the '
         'grader makes the ratios and means, a scoring step judges. Four forms of the same care:\n'
         '\n'
         '1. A binned probability is an interval. posterior_bin_bounds(symbol) turns one character of a '
         'posterior line into whole hundredths with a flag for each end: a digit k stands for max(0, 10k-5) '
         "to 10k+5, lower end included, upper not; '*' for 95 to 100, both included; any other symbol gives "
         "None, never 0. A row's posterior is kept as a lower and an upper sum in whole hundredths (so the "
         'sums are exact), the count of each bin, the residues with no usable symbol counted as unavailable '
         'rather than as low, and a flag that the upper bound is attained only when every counted symbol is '
         "'*'; a symbol over a column with no residue is an issue and adds nothing. The consensus posterior "
         'is not bounded over a column the mask marks as an insert. The grader turns the sums into a lower '
         'and an upper mean.\n'
         '\n'
         '2. An unread count is empty, a measured none is 0. The alignment sheet reads its counts from the '
         "program's own column mask ('#=GC RF': a column is a model column when its symbol is not . - _ or "
         "~): residues in model columns, deleted model positions (a gap there), missing positions ('~'), "
         "nonresidue positions ('*', which the code's comment calls Easel's nonresidue, not an observed "
         'residue), insertions between the first and last model column, unaligned residues outside them, and '
         "retained residues. When the mask, the row's geometry or symbols, or the header cannot be read, "
         "every count but the retained residues is null, and 'availability' says which parts were usable. "
         "The protein sheet does the same for a printed alignment that failed its checks: {'valid': False, "
         "'reason': ...} and no count; and a printed number that cannot be read is empty with an issue in "
         'the tables, the summary lines and the settings of every reader of the family (in the protein '
         'report a hit-list line whose numbers cannot be read is passed over, and an unreadable search-space '
         'size is left out, both without an issue).\n'
         '\n'
         '3. A count keeps its population. For every column the alignment sheet gives, for each population '
         '(all rows, newly aligned, carried over, unknown origin, fragments, non-fragments), the occupancy '
         'numerator (rows with a residue), the denominator (rows not marked missing), the missing rows, the '
         "row count and the rows' keys; no ratio is formed. A row is a fragment when it holds the program's "
         "missing-data mark '~' (native_missing_data) or when the caller declares it one, and is otherwise "
         "'not_declared'. The consensus posterior of a model column carries its own population, "
         'pp_cons_observed_denominator: the newly aligned rows with a posterior symbol in that column. The '
         'grader can then measure new support apart from rows carried over from an earlier alignment, which '
         'it says are not new support. Each row also has its column-by-column correspondence (model '
         'position, retained and original position, and the relationship: match, deletion, missing, '
         "nonresidue, terminal, insertion, insertion gap). The protein sheet likewise keeps a service's "
         'identity figure as a numerator and a denominator beside its own counts.\n'
         '\n'
         "4. A printed fraction keeps what it is a fraction of. The nucleotide report's statistics are kept "
         'with their units (models and model nodes, sequences and nucleotides searched, loci, nucleotide '
         "positions). The fraction printed beside 'Total number of hits' is the sum of aligned sequence "
         "positions over the residues searched times the models (the code's docstring), not the hit count "
         'over the search space, and that sum is not printed; so its numerator is empty with the reason '
         "summed_aligned_position_count_not_printed, a filter line's numerator is its count, the denominator "
         'is set only when exactly one count of residues and one of models were printed, the fraction stays '
         'as printed (three significant digits, said in fraction_precision), and fraction_input_fields names '
         'what it stands for. The protein reader takes only the counts the program prints directly and '
         "leaves its fractions alone. Units are named as given: a service's domain bias and envelope score "
         'stay in nats.\n'
         '\n'
         'Use this wherever a later step would otherwise read a coarse value as exact, an unmeasured value '
         'as none, or ratios over different rows as comparable. Fixed numbers: 5, 10, 95 and 100 say which '
         "range each posterior symbol stands for; the gap and mask characters are the program's; no decision "
         'of an Episode turns on them.',
 'shows': 'from function_library.readers.hmmalign_inputs import posterior_bin_bounds, '
          'parse_hmmalign_stockholm, build_hmmalign_sheet\n'
          'from function_library.readers.nhmmer_inputs import iter_nhmmer_stdout_queries\n'
          '\n'
          'assert posterior_bin_bounds("9") == {"lower_hundredths": 85, "upper_hundredths": 95, '
          '"lower_inclusive": True, "upper_inclusive": False}\n'
          'assert posterior_bin_bounds("*")["upper_inclusive"] is True and posterior_bin_bounds(".") is '
          'None\n'
          '\n'
          'text = "# STOCKHOLM 1.0\\n\\nseqA  ACDEF-GHik\\nseqB  ~~~~~~~HIK\\n#=GC RF xxxxxxxx..\\n//\\n"\n'
          'sheet = build_hmmalign_sheet(parse_hmmalign_stockholm(text, artifact_ref="out", '
          'engine_version="3.4"),\n'
          '                             inputs={"profile": {"length": 8, "alphabet": "amino"}})\n'
          'a, b = sheet["sequences"]\n'
          'assert (a["measurements"]["match_state_residues"], a["measurements"]["deleted_model_positions"]) '
          '== (7, 1)\n'
          'assert b["measurements"]["missing_model_positions"] == 7\n'
          'column = sheet["columns"][0]["populations"]["all"]\n'
          'assert (column["occupancy_numerator"], column["occupancy_denominator"], column["missing_rows"]) '
          '== (1, 1, 1)\n'
          'no_mask = build_hmmalign_sheet(parse_hmmalign_stockholm("# STOCKHOLM 1.0\\n\\nseqA  ACD\\n//\\n", '
          'artifact_ref="out",\n'
          '                               engine_version="3.4"), inputs={})\n'
          'assert no_mask["sequences"][0]["measurements"]["match_state_residues"] is None\n'
          'assert no_mask["sequences"][0]["measurements"]["retained_residues"] == 3\n'
          '\n'
          'report = "\\n".join(["Query:       site1  [M=8]", "Internal pipeline statistics summary:",\n'
          '    "Query model(s):                              1  (8 nodes)",\n'
          '    "Target sequences:                            1  (1000 residues searched)",\n'
          '    "Residues passing SSV filter:               500  (0.5)",\n'
          '    "Total number of hits:                        1  (0.008)", "//", "[ok]"]) + "\\n"\n'
          '(query,) = iter_nhmmer_stdout_queries(report, program="nhmmer", artifact_ref="s")\n'
          'stats = {s["name"]: s for s in query["statistics"]}\n'
          'total = stats["Total number of hits"]\n'
          'assert total["native_fraction"] == 0.008 and total["fraction_numerator"] is None and '
          'total["fraction_denominator"] == 1000\n'
          'assert total["fraction_numerator_unavailable_reason"] == '
          '"summed_aligned_position_count_not_printed"\n'
          'assert stats["Residues passing SSV filter"]["fraction_numerator"] == 500\n',
 'runs': 'python',
 'seen_in': (('readers/hmmalign_inputs.py',
              'posterior_bin_bounds and _posterior (the interval sums); build_hmmalign_sheet: the counts '
              'from the column mask, null when unread, the correspondence, and the per-column populations '
              'with no ratio formed'),
             ('readers/hmmer_search_inputs.py',
              "_alignment_quantities gives no count from a display that failed; the service's identity kept "
              'as numerator and denominator; _statistic_fields takes only printed counts; nats kept as nats '
              'in parse_hmmer_api_result'),
             ('readers/nhmmer_inputs.py',
              '_statistic and _finish_query_statistics: counts with units, the printed fraction with what it '
              'is a fraction of and an empty numerator with its reason'),
             ('grading/hmmalign_grader.py',
              'makes the ratios and the lower and upper posterior means, per population, and says '
              'carried-over rows are not new support')),
 'leads_to': (('grading/lessons/sequence_composition_grader/grade_sequence_composition/a_tools_output_is_graded_in_two_steps_a_kept_sheet_then_scores_that_measure_and_judge_nothing.py',
               'How the grader turns these counts, populations and intervals into ratios and lower and upper '
               'means, measuring and judging nothing.'),
              ('readers/lessons/hmmalign_inputs/stockholm_digital_checksum/rows_carried_over_from_an_earlier_alignment_count_as_carried_over_only_after_the_program_s_own_checksum_and_their_symbols_agree.py',
               "How a row's origin, carried over from an earlier alignment or newly aligned, is decided, "
               'which is what separates the populations counted here.'),
              ('readers/lessons/nhmmer_inputs/build_nhmmer_sheet/two_accounts_of_one_thing_are_joined_only_where_exactly_one_matches_and_every_printed_number_agrees.py',
               'Why a length or a sequence that depends on joining two accounts can also stay empty: the '
               'join is made only where exactly one candidate matches.'))}
