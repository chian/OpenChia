LESSON = {'topic': 'The functions carried by the hits of one database search are weighed against each other from the '
          'best score each has in each group of hits, under a model (temperature, grouping, unknown '
          'relations, priors, census) that is one closed record handed in beside the saved sheet, so the '
          'same sheet can be weighed again under another model; the weight says how the hits divide among '
          'the candidates and is not a probability',
 'use_when': 'ranking the candidate labels (functions, classes, names) that the hits of one search carry, '
             "from the hits' scores, where several hits can be one sequence or one source and must not each "
             'count as a vote, where a label unknown for some hits is kept apart from the known ones, where '
             'the choices of the weighing (a temperature, priors, how sources are grouped, a reference '
             'population) are set for the case and may be changed after the data is in, and where the '
             'weighing is done from a saved sheet by exact arithmetic anyone can repeat and must tell zero '
             'from too small from not made',
 'files': ('task.py',),
 'with': ('validate_blast_vdb_function_model',),
 'says': 'calculate_blast_vdb_function_components(sheet, model=) weighs the candidate functions that the '
         'hits of one saved search carry. In each group of hits each function keeps only its best native bit '
         'score; a group counts once at most (but in the one case step 3 names) and less the further its '
         'best score is below the best score of any assigned function; inside a group the mass is shared '
         "among its functions by how far each is below the group's best; a prior times a function's summed "
         'mass, normalised over the functions, is its conditional function weight. Every choice of the '
         'weighing is one closed record, the model, checked by validate_blast_vdb_function_model and handed '
         'in beside the sheet, never stored in it. The sheet holds the measurements; the model is laid over '
         'them. So the same saved sheet is weighed again at another temperature, with other priors or '
         'another grouping, with nothing searched or extracted again, and the result carries the model that '
         'made it, the assumptions it made and the measurements it kept and did not weigh.\n'
         '\n'
         "The weighing, in the order the code does it, for each exact assignment scope ('whole_sequence' or "
         "'feature') and function namespace that the sheet holds assignments for or the model's census "
         "selection names (one stratum each). (1) The targets hit are put into groups by the model's "
         'grouping (the lesson on what the weighing rests on says how). (2) In each group a function keeps '
         'only the best bit score of its own qualified alignments, so a second alignment of the same group '
         'adds nothing; an alignment of a target with several functions counts under each of them. An '
         'alignment goes into a bucket with no function (the unknown bucket) only when its target carries no '
         "function in this namespace. (3) A bucket's kernel is 2 ** ((its score - the group's best) / T), T "
         "being the model's temperature in bits: at T = 1 one bit less is half the weight, and a larger T "
         "flattens the differences. A function's share of a group is its kernel over the sum of the group's "
         "kernels, times 2 ** ((the group's best - the best score of any assigned function) / T); so the "
         'best group counts 1 and a weaker group less, however many hits or functions it holds. That holds '
         "whenever a group's best bucket carries a function, as it always does under target_duplicates_only, "
         'where a target with a function makes no unknown bucket. Under known_source_blocks a block can join '
         'a target with no function to targets with functions; if that unknown bucket scores above every '
         "assigned function, the shares are still scaled up from the assigned best, and the block's "
         'functions together can count more than once (an unknown bucket 10 bits above two functions tied at '
         "the assigned best, at T = 1, gives each nearly 1). (4) A function's mass is the sum of its shares "
         'over the groups. The unknown bucket takes its share only inside its own group; its mass, and its '
         'fraction of the total measured against the best score of all buckets, are reported apart and never '
         "folded into the functions' weights (the code's comment: unknown mass has no meaning on the "
         "assigned functions' scale). (5) The prior: with function_priors None each candidate of a scope and "
         'namespace has one over the number of candidates; with a list, each row names a scope, a namespace '
         'and a function with a weight of zero or more, the weights of a scope and namespace are normalised '
         'among themselves, at least one is above zero, and the rows must name exactly the candidate '
         "functions the sheet has ('prior_candidate_set_mismatch' otherwise), so priors are written after "
         'the candidates are known. Prior times mass, over the sum of that over the functions, is the '
         'conditional function weight. Beside it a second, corrected weight is made only against a census '
         'that was shown to fit (the other lesson).\n'
         '\n'
         "The model record. Exactly six fields: 'version' ('vdb_function_kernel'), 'temperature_bits' "
         "(finite and above zero; the code has no default), 'grouping_model' ('target_duplicates_only' or "
         "'known_source_blocks'), 'unknown_source_dependency' ('qualify_separate' or 'withhold_weights'), "
         "'function_priors' (None or the list above) and 'census_selection' (a list of closed rows of scope, "
         'namespace and census key, at most one for each scope and namespace; an empty list selects no '
         'census). Anything else, missing, of a wrong type or outside these raises '
         "'blast_vdb_function_model_parameters_invalid' or 'blast_vdb_function_census_selector_invalid' "
         'before anything is weighed; the check returns a detached copy, unchanged. A request that asks a '
         'view for function rows, from captured inputs or from a saved sheet, carries a model, and the view '
         'checks it with this same function before anything runs. The result names its assumptions: '
         "'target_duplicate_equivalence', 'uniform_candidate_prior' or 'explicit_candidate_prior', "
         "'conditional_on_retained_output' always; 'source_block_mass_cap', 'unknown_dependency_separate' "
         "and 'complete_matching_census' when those choices were used; and it lists as kept but not weighed "
         'taxonomy, target compatibility, assembly quality, annotation evidence, native e-value, alignment '
         'coverage and alignment identity (and the sample and dependency relations under '
         'target_duplicates_only).\n'
         '\n'
         'How the numbers are kept. Every weight, mass and denominator is a record of value, base-2 log, '
         "unit, a linear status and a reason. 'available' has both; 'zero' is a true zero (no mass, or a "
         "prior of zero), value 0.0 and no log; 'underflow' is positive but below what binary64 holds (2 ** "
         "-1100 is one), so the value is empty, the log is exact and an issue names the cell; 'unavailable' "
         "and 'incompatible' were not made, with the reason. The module's docstring gives the reason: a "
         'positive value outside the linear range is distinct from mathematical zero, so a reader never '
         'takes a weight too small to hold, or one not made, for zero. The arithmetic is done on the logs '
         'with exact fractions, each step rounded once to binary64, and a score difference is divided by T '
         "before it is rounded (the code's comment: the quotient may be representable when the plain "
         'difference overflows). When a log itself cannot be held, the stratum empties every derived number '
         "with 'kernel_arithmetic_out_of_range' and the temperature, has status 'unavailable', and keeps its "
         'counts, groups and the best score of every function in every group.\n'
         '\n'
         'The circumstance. A weighing of what one hit list says about its functions, with every other '
         'measurement kept as data beside it, where the choices of the weighing are settings of the case '
         'that may be changed after the search. The labels need not exclude each other, and a function that '
         'is the only one represented gets weight 1 without being shown to be true: the result says '
         'calibrated_annotation_probability = False. Where a calibrated probability, or a weighing of '
         'taxonomy or source quality, is wanted, this is not the piece: it keeps those measurements and '
         'weighs none of them. It reads only the sheet and the model, runs nothing, and the same pair always '
         'gives the same result; a sheet or model that is not closed or not finite raises '
         "ValueError('blast_vdb_function_<code>'), while anything merely not shown to hold becomes an empty "
         'number with its reason.\n'
         '\n'
         "The three files are one code: they differ only in which reader's validate_blast_vdb_function_sheet "
         'checks the sheet first, the reader made for that kind of evidence. There is no variation to choose '
         'between.\n'
         '\n'
         "Fixed numbers. The temperature and the priors are the model's, settings tuned to the case with no "
         'value in the code: a larger temperature flattens the weights between scores, a more concentrated '
         'prior moves weight to its functions before the hits are read. The cut at 2 ** -1075 inside the sum '
         'of logs is the limit of binary64 arithmetic (a summand that far below the largest cannot change '
         'the sum; the logs themselves are kept whole). No decision of an Episode turns on any of these.',
 'shows': 'import function_library.calculations.sequence_homology_evidence_blast_vdb_function_calculators as '
          'm\n'
          '\n'
          'def bucket(function, bits):\n'
          '    return dict(function=function, best_bit_score=dict(value=bits))\n'
          '\n'
          'f1, f2 = dict(namespace="ec", value="3.1.1.1"), dict(namespace="ec", value="2.7.1.1")\n'
          'groups = [dict(function_contributions=[bucket(f1, 100.0), bucket(f2, 99.0)]),\n'
          '          dict(function_contributions=[bucket(f1, 98.0), bucket(None, 98.0)])]\n'
          'masses = m._mass(groups, 1.0)\n'
          'share = {key: 2 ** log for key, log in masses["masses"].items()}\n'
          '# the best group counts once, split 2:1 between its functions by the kernel 2 ** ((score - best) '
          '/ T)\n'
          'assert abs(share[m._token(f2)] - 1 / 3) < 1e-12\n'
          '# the weaker group counts 2 ** ((98 - 100) / 1) = 1/4, and the unknown bucket takes half of it, '
          'apart from the functions\n'
          'assert abs(share[m._token(f1)] - (2 / 3 + 1 / 8)) < 1e-12\n'
          'assert abs(2 ** masses["unknown"] - 1 / 8) < 1e-12\n'
          '# a larger temperature flattens the differences\n'
          'flat = {key: 2 ** log for key, log in m._mass(groups, 8.0)["masses"].items()}\n'
          'assert flat[m._token(f2)] > share[m._token(f2)]\n'
          '# with no priors given, each candidate of a scope and namespace has the same prior\n'
          'priors = m._priors(dict(function_priors=None), {("feature", "ec"): [f1, f2]})\n'
          'assert priors[("feature", "ec")] == {m._token(f1): -1.0, m._token(f2): -1.0}\n'
          '# a weight too small to hold keeps its log and is not a zero\n'
          'tiny, zero = m._kernel(-1100.0, "kernel_weight"), m._kernel(None, "kernel_weight")\n'
          'assert tiny["linear_status"] == "underflow" and tiny["value"] is None and tiny["log2_value"] == '
          '-1100.0\n'
          'assert zero["linear_status"] == "zero" and zero["value"] == 0.0\n'
          '# the model is a closed record checked before anything is weighed\n'
          'model = dict(version="vdb_function_kernel", temperature_bits=2.0, '
          'grouping_model="target_duplicates_only",\n'
          '             unknown_source_dependency="qualify_separate", function_priors=None, '
          'census_selection=[])\n'
          'assert m.validate_blast_vdb_function_model(model) == model\n'
          'try:\n'
          '    m.validate_blast_vdb_function_model(dict(model, temperature_bits=0))\n'
          'except ValueError as error:\n'
          '    assert str(error) == "blast_vdb_function_model_parameters_invalid"\n'
          'else:\n'
          '    raise AssertionError("a model with no temperature was accepted")\n',
 'runs': 'python',
 'seen_in': (('calculations/sequence_homology_evidence_blast_vdb_function_calculators.py',
              "validate_blast_vdb_function_model is the closed model; _buckets keeps each function's best "
              'qualified score in each group and makes the unknown bucket; _mass does the kernels, the group '
              "shares and the masses; _priors turns the model's priors into logs and refuses a candidate set "
              'that does not match; _kernel, _logsum and _scaled_difference keep the numbers as logs; the '
              'end of calculate_blast_vdb_function_components names the assumptions and the measurements not '
              'weighed'),
             ('calculations/evolutionary_history_evidence_blast_vdb_function_calculators.py',
              'the same code line for line; only the sheet is checked by '
              'evolutionary_history_evidence_blast_vdb_function_inputs, the reader of that kind of evidence'),
             ('calculations/gene_context_evidence_blast_vdb_function_calculators.py',
              'the same code line for line; only the sheet is checked by '
              'gene_context_evidence_blast_vdb_function_inputs, the reader of that kind of evidence'),
             ('readers/sequence_homology_evidence_blast_vdb_function_inputs.py',
              'the sheet this weighs: populate_blast_vdb_function_sheet makes it (one observation per '
              'alignment and assignment, plus one with no function), validate_blast_vdb_function_sheet is '
              'the first thing the weighing calls'),
             ('readers/sequence_homology_evidence_native_blast_database_result_views.py',
              'validate_native_blast_database_result_selector checks the vdb_function_model of every request '
              'for function rows with validate_blast_vdb_function_model; the vdb_function families of the '
              'metric table copy the saved cells (positive underflow empty with a finite log, zero stays '
              'zero) and never recompute them'),
             ('readers/evolutionary_history_evidence_native_blast_database_result_views.py',
              'the same check and the same copied cells, with the copies of that kind of evidence'),
             ('readers/gene_context_evidence_native_blast_database_result_views.py',
              'the same check and the same copied cells, with the copies of that kind of evidence')),
 'leads_to': (('calculations/lessons/sequence_homology_evidence_blast_vdb_function_calculators/calculate_blast_vdb_function_components/a_weighing_of_hits_says_what_it_rests_on_shared_sources_count_once_unknown_relations_are_assumed_or_withheld_and_a_census_corrects_only_when_shown_to_fit.py',
               'how the groups are made, what is done when relations are unknown, the corrected weight '
               'against a census, and when a stratum is complete'),
              ('readers/lessons/sequence_homology_evidence_blast_vdb_function_inputs/populate_blast_vdb_function_sheet/a_hit_is_attributed_to_a_function_only_by_measuring_the_original_alignment_against_the_target_and_keeping_each_failed_relation_as_a_named_reason.py',
               'how an alignment comes to carry a function before it is weighed'),
              ('grading/lessons/sequence_homology_evidence_blast_database_grader/calculate_database_probabilities/function_weights_summed_over_sequences_from_a_kept_sheet_not_the_value_of_a_claim.py',
               'the same kernel over the graded sheet of a search against a sequence database, and why a sum '
               'over sequences is not the value of a claim read from a ranked list'),
              ('readers/lessons/hmmer_native_result_views/validate_native_hmmer_result_selector/a_receiver_picks_families_rows_and_measures_in_a_closed_selector_refused_unless_the_run_behind_it_could_hold_them.py',
               'the closed selector a receiver fills to ask for function rows, which carries the model and '
               'can name a saved sheet so it is weighed again under another model'))}
