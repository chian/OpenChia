LESSON = {'topic': "Recomputing a MinHash shared fraction, Mash distance and p-value from a saved sheet's counts, "
          "with the parameters supplied explicitly per pair and kept beside the service's own reported "
          'values',
 'use_when': 'a remote search reports its own distance and significance but not the parameters it used, and '
             'a design wants numbers it can recompute and explain from the saved counts; joining supplied '
             'per-row inputs to result rows without trusting list position; keeping recalculated values '
             'apart from reported ones',
 'files': ('task.py',),
 'says': 'calculate_minhash_components(sheet, *, pair_metadata=None) takes a sheet parse_minhash_result made '
         "(a saved one, read back from JSON, will do) and returns {'schema': 'bvbrc_minhash_components', "
         "'rows', 'diagnostics'}. Each row, in the sheet's order, has row_index and genome_id, "
         'reported_distance and reported_pvalue copied from the sheet, its own shared_hash_fraction, '
         'recomputed_distance, unsaturated_distance and recomputed_pvalue, calculation_inputs (the two '
         'counts, the four parameters used, the matched pair_metadata record, and null_model), and that '
         "row's diagnostics; the top-level diagnostics hold every row's diagnostics and those of pair "
         'records that match no row. The formulas, with x shared hashes of s compared: shared_hash_fraction '
         'j = x/s; recomputed_distance = min(1, -ln(2j/(1+j))/k), computed as log1p((s-x)/(2x))/k to avoid '
         'cancellation near full overlap, and unsaturated_distance is that value before the cap; '
         "recomputed_pvalue = P[Binomial(s, random_jaccard) >= x], from scipy's binom.sf(x-1, s, "
         'random_jaccard), where random_jaccard = 1/(1 + A/query_length + A/reference_length) and A = '
         'alphabet_size**k, worked in log space so that tiny k-mer probabilities do not underflow. '
         'null_model keeps kmer_space, log_kmer_space, query_random_kmer_probability and '
         'reference_random_kmer_probability (each length/(length + A)), random_jaccard and '
         'log_random_jaccard, so each step can be inspected. pair_metadata is a list of records {row_index, '
         'genome_id, kmer_length, query_length, reference_length, alphabet_size, provenance}. A record is '
         'joined to a row only when both its row_index and its genome_id match: matching never uses list '
         'position or genome id alone, and two native rows with the same genome id stay two pairs. The four '
         'values must be positive ints and the provenance structured JSON; nothing has a default (no default '
         'k of 21; the fraction never assumes a sketch of 1000). Without k there is no distance and no '
         'p-value; with k but lacking either length or the alphabet size there is a distance and no p-value; '
         "two or more records for one row are 'ambiguous_pair_metadata' and none is chosen, even when "
         "identical, the candidates kept in calculation_inputs; no record is 'pair_metadata_missing'. Called "
         "with no pair_metadata at all, every row gets 'pair_metadata_missing' (an error) and only "
         'shared_hash_fraction is filled; the readers of the saved grading take that as a publication made '
         "without pair inputs and require that diagnostic. When to use it: where the service's reported "
         'distance and p-value come from parameters it does not report, so a design that wants a distance or '
         'a p-value it can account for recomputes them from the counts with parameters it states. The '
         'recomputed values never replace the reported ones, and the parameters supplied are not taken to be '
         'the ones the service used: calculated values remain separate from service-reported values, and '
         'supplied parameters do not establish what the remote service used; the readers mark every '
         "calculation 'native_parameter_equivalence': 'unestablished'. The same saved counts can be "
         'recalculated with other explicit inputs: for example, x=2, s=3, k=1, lengths 2 and 2, alphabet 2 '
         'give distance ln(5/4) and p-value 7/27, and the same sheet with k=2 gives ln(5/4)/2 and 13/125, '
         'while the native reported values stay unchanged. Like parse_minhash_result it is a grader: it '
         'measures and assigns no credit, and no threshold is applied to what it computes, because a grader '
         'extracts information about the experiment and judging how good the experiment was belongs to the '
         'subscoring sheet that reads it. Where it is used: the service that publishes a retained Minhash '
         'response calls it right after parse_minhash_result, without pair_metadata, or with the '
         'pair_metadata of the publication inputs when its result operation is given a selector that carries '
         'pair inputs (forms/bvbrc_minhash_contracts.py validates them); a selector naming a saved result '
         'makes it recalculate from that saved sheet, which it first checks against the retained response, '
         "instead of parsing again; the result is kept as the 'components' of the tool's grading.",
 'leads_to': (('grading/lessons/bvbrc_minhash_grader/calculate_minhash_components/checks_the_saved_sheet_and_its_boundary_cases.py',
               'what is checked against the native rows before any number is calculated, and what comes out '
               'at no overlap, full overlap and a zero union'),
              ('forms/lessons/bvbrc_minhash_contracts/minhash_result_selector_schema/a_model_fills_a_closed_selector_and_code_fills_the_rest.py',
               'the closed selector by which a caller asks to recalculate from a saved result with its own '
               'pair inputs, each number tied to exactly one piece of evidence'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/from_a_raw_result_to_a_score_grader_subscoring_sheet_scoring_sheet.py',
               'why this grader judges nothing: where thresholds and judgements of how good a result is '
               'belong, and how the sheets that make them add up'),
              ('grading/lessons/sequence_composition_grader/grade_sequence_composition/a_tools_output_is_graded_in_two_steps_a_kept_sheet_then_scores_that_measure_and_judge_nothing.py',
               'the two steps this calculator is the second of, a sheet that keeps the native result whole '
               "and then scores worked out from it alone, and what each grader of one tool's output adjusts "
               'in them'))}
