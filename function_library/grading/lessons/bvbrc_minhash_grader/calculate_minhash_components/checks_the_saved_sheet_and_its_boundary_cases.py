LESSON = {'topic': 'How calculate_minhash_components checks a saved sheet against its native rows before calculating, '
          'what it gives at no overlap, full overlap and a zero denominator, and why its fixed numbers pass',
 'use_when': 'recalculating from a saved record that may have been edited or damaged, so that no number is '
             'computed from a cell that is not what the native response gives; reporting underflow, rounding '
             'and saturation of a computed probability or distance instead of passing a rounded zero or one '
             'as exact',
 'files': ('task.py',),
 'says': 'Before calculating, calculate_minhash_components checks what it is given, and reports every '
         'problem as a diagnostic; its inputs are deep-copied, never changed. Something that is not a dict '
         "with schema 'bvbrc_minhash_sheet' gives 'minhash_sheet_required' and no rows. It then parses the "
         "sheet's own native_result again, with the sheet's mode, request and provenance, and compares: a "
         "different number of rows gives 'sheet_native_row_count_mismatch' and no rows; an error in the "
         'outer contract (mode, request, provenance, result) gives all the parse diagnostics and no rows; a '
         'saved row whose cells are not exactly what its native row gives (the comparison tells 1 from 1.0 '
         "from True) gets 'sheet_native_row_mismatch' and nothing is calculated for it. So a saved cell "
         'changed by hand is never calculated on, and the native response stays the one source of every '
         'count. The boundary cases: no overlap (x=0) gives recomputed_distance 1.0 with '
         'unsaturated_distance null, and recomputed_pvalue 1.0, the native Mash special cases (the comment: '
         "'Native x=0 special case; all explicit metadata still retained'); full overlap (x=s) gives "
         'distance 0.0 and unsaturated 0.0; a zero union (s=0) gives no fraction, distance or p-value, with '
         "'zero_union_calculations_unavailable'. This last one departs on purpose from the native code, "
         'which can report distance 0 for 0/0: every derived quantity is unavailable at a zero denominator, '
         'while the parser keeps the native reported 0 and 1 unchanged rather than altering them to match. '
         'Counts that are missing, or whose shared count exceeds the union, give '
         "'valid_hash_counts_required'; a row without a genome id gives 'row_identity_unavailable'; neither "
         "is calculated. Its fixed numbers, and why they pass: min(1, ...) is the Mash distance's own cap, "
         "with a raw value above 1 kept as unsaturated_distance and the warning 'distance_saturated_at_one'; "
         '2**53 is where a double stops holding every integer, so counts above it stay exact in the sheet '
         "but the double-precision binomial call is not made ('binomial_integer_precision_unsupported'), so "
         "they are not silently rounded for that calculation; the special cases at 0 and s are the formula's "
         'own. They are properties of the formula and of floating point, which no Episode decides, and none '
         'selects or weighs a result. Where floating point gives an inexact 0 or 1 it says so with a warning '
         "rather than hiding it: 'shared_fraction_underflow_or_rounding', 'distance_underflow_or_rounding', "
         "'random_jaccard_underflow', 'random_jaccard_rounded_to_one', 'recomputed_pvalue_underflow', "
         "'recomputed_pvalue_rounded_to_one'; a positive tail too small for floating point stays zero with "
         'its underflow warning, and is not an exact probability of zero. When alphabet_size**k overflows a '
         'float, kmer_space is null, the finite log_kmer_space is kept and the p-value is still computed in '
         "log space ('kmer_space_overflow_log_calculation_used'); when even the logarithm or the distance "
         "cannot be held, that value is null with 'null_model_numeric_range_unsupported' or "
         "'distance_numeric_range_unsupported'.",
 'leads_to': (('grading/lessons/bvbrc_minhash_grader/calculate_minhash_components/recomputing_distance_and_pvalue_from_saved_counts_with_explicit_inputs.py',
               'what is calculated once the checks pass: the shared fraction, the Mash distance and the '
               'p-value, and the per-pair inputs each needs, kept apart from the reported values'),
              ('grading/lessons/sequence_translation_grader/calculate_translation_scores/a_saved_sheet_checks_the_same_later_its_rule_kept_with_it_and_a_changed_cell_made_unknown.py',
               'the design this check is one member of: a saved sheet checked again by the rule it was made '
               'by, a cell that disagrees made unknown and never repaired, and the other design that takes '
               'the saved values as the authority'))}
