LESSON = {'topic': 'Relative weights of the functions one database search names, summed over its sequences from a '
          'kept sheet with every setting and assumption returned; a spread of the matches, not the value of '
          'a claim read from the ranked list',
 'use_when': 'putting the candidate functions named by the hits of one database search side by side as '
             'relative weights, correcting for functions the database holds many more sequences of, '
             'recalculating with other settings without searching or grading again; and choosing between '
             'such a sum over every returned sequence and valuing one claim per function from the top hit, '
             'the undisputed run below it and the taxa of that run',
 'files': ('credit.py', 'task.py', 'messages/final_to_parent.py'),
 'says': 'calculate_database_probabilities(sheet, model=None) reads a sheet build_database_sheet made (any '
         'of its three schemas, kept and read back or not) and returns, under the model '
         "'conditional_reference_kernel', one weight per function from the sheet's sequence groups alone, "
         "with the parameters, the formulas as text, each group's contribution, the masses, a copy of the "
         "search limits, its assumptions and calibrated_annotation_probability False: 'These are "
         "model-conditional numbers, not calibrated probabilities of a correct annotation.' It answers how "
         'the returned matches spread over the candidate functions. It does not value what the search says '
         'about one function: for that the library reads the ranked list.\n'
         '\n'
         'The formula. A group g with bit score b_g (its best HSP, used once) weighs 2 ** ((b_g - B) / '
         'temperature_bits), B being the largest bit score among the groups that carry a function; a group '
         "with k distinct functions gives each w_g / k; summing gives each function's mass M_f. "
         'unadjusted_probabilities are prior_f * M_f normalised over the scored functions; '
         "representation_adjusted_probabilities are prior_f * M_f / N_f normalised, N_f being the function's "
         "count of sequences in the whole searched database, from the sheet's database_representation; the "
         "adjusted weight, in the docstring's words, approximates 'an average reference-kernel likelihood "
         "per function over reported matches only'. The correction answers a database in which some "
         'functions have many more sequences than others; it is given only when that representation is '
         'available (a census of exactly the searched database, release and scope: the lesson of '
         'build_database_sheet) and every scored function has a positive count, and otherwise it is null and '
         "representation_adjustment_unavailable_reasons says why ('database_profile_not_supplied' when there "
         'is no census).\n'
         '\n'
         'What lies outside the weights is returned beside them, never folded in. They are conditional on '
         "the functions the hits carry ('unreported or unannotated functions remain outside that "
         "distribution'), so a single function among the hits gets weight 1 whatever its score. "
         'unannotated_reference_kernel_mass and its fraction of all mass weigh the groups with no function '
         "against a second baseline, the largest bit score of any group, so that an unannotated hit 'much "
         "stronger than every annotated hit' does not underflow the comparison of the annotated ones and "
         'still shows: in the lines below the unannotated fraction is the only field that says the best '
         'match names no function. unscored_sequence_group_count and functions_without_measured_bit_scores '
         'count what had no bit score. retained_measurements_not_used_by_this_model names taxonomy, target '
         'taxonomy agreement, source quality, annotation evidence codes, alignment coverage, identity and '
         "shared studies: the sheet keeps them, and this first model 'does not invent weighting rules for "
         "them'. Its assumptions are returned: the kernel is 'a chosen reference-similarity kernel, not a "
         "measured functional likelihood'; a demonstrated duplicate contributes once; the equal split 'is "
         "not a claim that multifunctional proteins have only one function'; the correction 'uses "
         'independently supplied matching database sequence counts; it is not inferred from returned-hit '
         "counts'; and where the explicit way of joining left groups of unresolved identity, one more says "
         "that counting them apart 'is not measured sequence identity or evidence of independent "
         "experiments'.\n"
         '\n'
         "The circumstance is a grading kept apart from its calculation: the module holds 'deterministic "
         "database BLAST sheets and replaceable function calculations', and the calculation 'performs no "
         "native parsing or sheet population', so the model can be changed and run again on a kept sheet "
         'without searching or grading again. A population sheet is checked first: its kept relation to the '
         'database census and its representation must equal what they give recalculated, else '
         "'blast_database_population_saved_relation_conflict'.\n"
         '\n'
         'A sum over sequences is not the value of a claim. Each distinct sequence adds its weight whatever '
         'its rank, so ten close variants of one function from ten genomes, each a little weaker than one '
         'hit of another function at the top, together outweigh it (in the lines below they hold five times '
         'its mass), and the order of the list and the taxa enter nothing. Many hits of one search of a '
         'public database are slightly different variants of one sequence and so one claim, not many; the '
         'library values a claim from a ranked hit list by three things: the top-scoring hit with that '
         'function, how far the uninterrupted block of ranked hits with it runs before a different function '
         'appears (hits 1 to 10 the same with the first different function at 11 stand better than a '
         'different function at places 1 and 2, even with much stronger bit scores), and whether the taxa of '
         'that block sit together. That rule is grading/hit_list_claim.claim_value, which values the '
         'database claims of the sequence homology Episode (grading/differential_credit.py, over the hit '
         'rows grading/candidate_measurements.search_hits reads from the sheet) and of feature calling '
         '(grading/blast_claims.py). So to value a claim from a ranked list toward the score of a candidate '
         'answer, use the ranked-list rule; use these weights where the question is the spread of the '
         "returned matches over the candidates, or how that spread changes once a function's abundance in "
         'the database is allowed for. Neither is an exact probability: a number need only be directionally '
         'right, so that the Episodes tell the candidates apart and make the best call.\n'
         '\n'
         'Where the weights go. grading/blast_graders.grade_blast_result calls this for every database '
         'search it grades, so it runs on every BV-BRC BLAST search, with the default model and no census, '
         'and the adjusted weights are null there. grading/blast_database_features.py carries each '
         "function's unadjusted weight as conditional_weight ('not a probability'), the adjusted one as "
         'representation_adjusted_weight, and the unannotated fraction as unannotated_fraction, in the '
         "finding the BV-BRC BLAST Episodes return; the parent's read_from_child keeps a finding as "
         "'information for the summary, never added into this episode's credit'. The calculations of each "
         'kind of evidence (calculations/*_evidence_blast_sequence_database.py) return the result of their '
         'own copy as function_weights. The three copies of this file hold the same code (the lesson of '
         'build_database_sheet says how they differ).\n'
         '\n'
         'Its fixed numbers are settings of the formula, carried in the result and replaced through model '
         "({'temperature_bits', 'function_priors'}), which grade_blast_result passes on; a designer gives "
         'one to see the spread under another kernel width or other priors, on a kept sheet, and no decision '
         'of an Episode is taken by them: they shape a number that a finding carries. temperature_bits '
         'defaults to 1.0: with base 2, a group temperature_bits bits weaker than the best annotated group '
         'weighs half as much (one bit at the default), and a larger temperature spreads weight onto weaker '
         'groups. Priors default to uniform over the scored functions; given priors must name exactly the '
         'scored functions, be non-negative and not all zero, and are normalised. Measuring each weight from '
         'the best annotated group rather than from 0 changes no ratio and keeps the comparison from '
         'underflowing. The split by k is the assumption quoted above.\n'
         '\n'
         "It raises ValueError for what is no such sheet ('blast_database_sheet_required', "
         "'blast_sequence_groups_required'), a sheet whose way of joining disagrees with its schema, a model "
         'with other keys, a temperature that is not positive and finite, priors that do not cover exactly '
         'the scored functions or are negative or sum to 0, and a population sheet whose kept relation no '
         'longer agrees.',
 'shows': 'from function_library.grading.sequence_homology_evidence_blast_database_grader import (\n'
          '    build_database_sheet, calculate_database_probabilities)\n'
          '\n'
          'def hit(index, accession, bits):\n'
          "    return {'hit_index': index, 'length': 10, 'descriptions': [{'accession': accession}],\n"
          "            'hsps': [{'bit_score': bits, 'evalue': 0.01, 'query_from': 1, 'query_to': 10, "
          "'hit_from': 1,\n"
          "                      'hit_to': 10, 'qseq': 'MACDEFGHIK', 'hseq': 'MACDEFGHIK'}]}\n"
          '\n'
          'def search(hits):\n'
          "    return {'schema': 'blast_normalized_result', 'mode': 'database', 'query': {'length': 10},\n"
          "            'search': {'program': 'blastp', 'database': 'db1'}, 'hits': hits}\n"
          '\n'
          '# A1 and A2 carry F, B1 carries G, U1 carries nothing and is far stronger than every annotated '
          'hit\n'
          "hits = [hit(0, 'A1', 10), hit(1, 'B1', 9), hit(2, 'A2', 10), hit(3, 'U1', 30)]\n"
          "metadata = [{'accession': 'A1', 'functions': [{'function': 'F'}]},\n"
          "            {'accession': 'B1', 'functions': [{'function': 'G'}]},\n"
          "            {'accession': 'A2', 'functions': [{'function': 'F'}]}]\n"
          "census = {'database': 'db1', 'scope': 'searched_database', 'count_unit': 'unique_sequences',\n"
          "          'source': 'a whole-database count', 'total_count': 1000, 'function_counts': {'F': 200, "
          "'G': 50}}\n"
          'sheet = build_database_sheet(search(hits), reference_metadata=metadata, database_profile=census)\n'
          'weights = calculate_database_probabilities(sheet)\n'
          '# masses, measured from the best annotated group: F = 1 + 1, G = 2 ** (9 - 10) = 0.5\n'
          "assert weights['function_masses'] == {'F': 2.0, 'G': 0.5}\n"
          "assert weights['unadjusted_probabilities'] == {'F': 0.8, 'G': 0.2}\n"
          "assert weights['unannotated_reference_kernel_fraction'] > 0.999\n"
          '# F is four times as common in the database: corrected, the two weigh the same\n'
          "assert weights['representation_adjusted_probabilities'] == {'F': 0.5, 'G': 0.5}\n"
          "assert weights['calibrated_annotation_probability'] is False\n"
          '# the same kept sheet, recalculated under another setting\n'
          "warmer = calculate_database_probabilities(sheet, model={'temperature_bits': 2.0})\n"
          "assert round(warmer['representation_adjusted_probabilities']['G'], 4) == 0.5858\n"
          'plain = calculate_database_probabilities(build_database_sheet(search(hits), '
          'reference_metadata=metadata))\n'
          "assert plain['representation_adjusted_probabilities'] is None\n"
          "assert 'database_profile_not_supplied' in plain['representation_adjustment_unavailable_reasons']\n"
          '\n'
          '# a sum over sequences: rank 1 names F, ten distinct and slightly weaker variants of G follow\n'
          "ranked = [hit(0, 'F1', 12)] + [hit(i, 'G' + str(i), 11) for i in range(1, 11)]\n"
          "named = [{'accession': 'F1', 'functions': [{'function': 'F'}]}] + [\n"
          "    {'accession': 'G' + str(i), 'functions': [{'function': 'G'}]} for i in range(1, 11)]\n"
          'spread = calculate_database_probabilities(build_database_sheet(search(ranked), '
          'reference_metadata=named))\n'
          '# masses: F = 1, G = 10 x 2 ** (11 - 12) = 5; the many variants outweigh the top hit\n'
          "assert spread['function_masses'] == {'F': 1.0, 'G': 5.0}\n"
          "assert round(spread['unadjusted_probabilities']['G'], 4) == 0.8333\n"
          "assert 'taxonomy' in spread['retained_measurements_not_used_by_this_model']",
 'runs': 'python',
 'seen_in': (('grading/sequence_homology_evidence_blast_database_grader.py',
              'calculate_database_probabilities and _validate_saved_population: the copy run on every BV-BRC '
              'BLAST search through grading/blast_graders.grade_blast_result'),
             ('grading/evolutionary_history_evidence_blast_database_grader.py',
              'the same code; its weights are the function_weights of '
              'calculations/evolutionary_history_evidence_blast_sequence_database.py'),
             ('grading/gene_context_evidence_blast_database_grader.py',
              'the same code; its weights are the function_weights of '
              'calculations/gene_context_evidence_blast_sequence_database.py'),
             ('grading/blast_database_grading_inputs.py',
              'database_profile with database_identity: the census of exactly the searched database and '
              'release that the correction needs'),
             ('grading/blast_graders.py',
              'grade_blast_result: the weights calculated for every graded database search, with the model '
              'it is given'),
             ('grading/blast_database_features.py',
              'grading_features: conditional_weight, representation_adjusted_weight and unannotated_fraction '
              "in the finding, shown in the parent's summary among the child reports; the parent's credit "
              'reads its graded records'),
             ('grading/hit_list_claim.py', 'claim_value: the ranked-list rule that values a claim instead'),
             ('calculations/sequence_homology_evidence_blast_sequence_database.py',
              'calculate_blast_sequence_database_components: the weights returned as function_weights beside '
              'the sheet')),
 'leads_to': (('grading/lessons/sequence_homology_evidence_blast_database_grader/build_database_sheet/one_database_search_graded_into_a_sheet_each_reference_once_and_what_the_list_cannot_show.py',
               'The sheet these weights are worked out from: how each reference sequence becomes one group, '
               'and when a census of the database is admitted for the correction.'),
              ('grading/lessons/hit_list_claim/claim_value/reading_a_ranked_hit_list_into_claims_and_valuing_each.py',
               "The rule to use when a claim is to be valued toward a candidate's score: the top hit, how "
               'far the agreeing run below it goes, and whether its taxa sit together.'),
              ('grading/lessons/blast_database_features/context_features/the_context_of_a_hit_list_kept_as_counts_with_no_weight_or_verdict.py',
               'How the two weights and the unannotated fraction are carried in the finding beside the '
               'counts by sequence group, the weight said there not to be a probability.'),
              ('grading/lessons/blast_graders/grade_blast_result/one_entry_grades_every_report_of_a_tool.py',
               'The entry that works out these weights for every graded database search, with the model and '
               'the census it is handed.'))}
