LESSON = {'topic': 'Rebuilding what an outside program would choose at a threshold (which columns become model '
          "positions) from the saved input: the program's steps in its own order, its arithmetic in its own "
          'order and number width, its random sample drawn again with its own generator and the seed it '
          'used, every intermediate kept, and a step that cannot be rebuilt refused with a closed code',
 'use_when': 'a later step must know what an outside program chose, before it runs (to refuse a request it '
             'would handle unsafely) or after (to check its output), the choice is a yes or no from '
             'comparing a calculated number with a threshold, and the rebuilt answer must equal the '
             "program's even for a value that sits on the threshold, even where the program sampled rows at "
             'random',
 'files': ('task.py',),
 'says': 'The point: where a yes or no at a threshold is to be compared for equality with what a program '
         'decided, the program is reproduced, not approximated. reconstruct_alimask_model_map(alignment, '
         'settings=..., map_reconstruction_context=None) rebuilds which alignment columns the program makes '
         "model positions, from the saved alignment and the program's own settings, and returns {'state', "
         "'map', 'basis', 'weights', 'marked_sequences', 'column_occupancy', 'pb_consensus_columns', "
         "'issues'} (with 'weighting_trace' when weights were worked out). 'map' is the list of one-based "
         'columns; a map that could not be worked out is None and an observed empty map is [], and the two '
         "are never the same. It answers a refusal by a closed code in 'issues' with a state (missing, "
         'incomplete or incompatible), never by guessing. The result authorises nothing: the same function '
         'serves the preflight that refuses an unsafe request before the program runs and the check of a '
         "finished run, and a producer can use it without importing the driver's internals.\n"
         '\n'
         'The steps, in the order in which they refuse. Settings must be a dict. The effective alphabet is '
         'read back from the saved facts, and an incompatible one refuses. The alignment must be valid; its '
         "own issue codes decide between 'incomplete' (structure faults) and 'incompatible' (a weight "
         'fault). A map context supplied, or retained on the alignment, must be valid, and equal if both '
         "exist. With '--hand' the map is the columns where the RF line is not a gap, whatever the weights "
         "and fragments; no RF line is 'rf_missing'. Otherwise the alphabet fixes the residue symbols, and "
         "any symbol but those, gap, '~' and '*' is 'alphabet_incompatible'; '--symfrac' and '--fragthresh' "
         "must lie in [0, 1]; at most one weighting flag may be set, and with none the program's default, "
         'position-based weights, applies. Weights: none gives all ones; given weights come from the '
         "alignment's WT lines (no line at all gives all ones, the native default; a partial or negative set "
         "is 'weight_invalid'); the tree and cluster weightings come from the weighting module; the default "
         "is below. Fragment marking: a sequence with at most '--fragthresh' times the width in residues has "
         "every symbol outside its first to last residue replaced by '~', which is neither residue nor gap. "
         'Then for each column the weighted residue count over the weighted residue-plus-gap total is the '
         'occupancy, and the column is a model position when its weighted residue count is above zero and '
         "its occupancy reaches '--symfrac'. Every column's two sums, its occupancy and the threshold are "
         'kept, so any reader can recompute any column.\n'
         '\n'
         "The program's arithmetic, where the threshold decides. The module says it mirrors the retained "
         "program's digital semantics: the span rule comes before the fragment marking, and the occupancy "
         'accumulators and the threshold are single precision. _f32 rounds a number to single precision by '
         "packing and unpacking it; each addition to a column's sums is rounded so, the fraction is a "
         'single-precision division, and it is compared with the single-precision threshold, kept as '
         "'threshold_float32'. The position-based span rule uses a minimum span of the single-precision half "
         'of the single-precision width, rounded up, and its consensus test is a single-precision gap share '
         'against one half. _normalize_easel_weights turns raw weights into weights that sum to their count '
         "in the program's order: a compensated (Kahan) sum in the order given, each weight divided by the "
         'sum, then, as a separate step, multiplied by the count; a sum of zero gives every sequence an '
         'equal share. A negative or non-finite weight, an empty list or a non-finite sum is '
         "'weight_invalid'. The sum, the count and whether it was zero are kept. Where a number is only "
         "reported, or compared with a stated tolerance (the model builder's printed summary), the code uses "
         'ordinary arithmetic and the tolerance is the setting.\n'
         '\n'
         "The default weighting. Counts are made over each sequence's span: a sequence whose residues span "
         'at least half the width counts over the whole width, any other is a fragment that counts inside '
         'its span. Consensus columns are those whose gap share is under one half, or every column if there '
         "are none. A sequence's raw weight is the mean, over the consensus columns where it holds a "
         'canonical residue, of 1 over (the number of distinct canonical symbols in the column times how '
         'many sequences hold its symbol); with no such column it weighs 0. One sequence alone weighs 1.\n'
         '\n'
         'The random sample. Above 50000 sequences the program takes its consensus columns from a random '
         'sample of rows. The rebuild draws the same rows only when the context binds the recorded '
         "executable to the retained profile (else 'map_context_unavailable'), with the sample size, "
         "fragment limit and seed of the sampler's own configuration (10000, 5000 and 42), never with the "
         'seed typed on the command line. sample_easel_pb_rows(population_size, sample_size=m, seed=s) is '
         "pure arithmetic: the native library's 64-bit Mersenne Twister and its Vitter sampler (method D, "
         "falling back to method A) written out step by step in the order of the source's floating "
         'operations, returning the sorted zero-based ordinals of m rows drawn without replacement. Its '
         'docstring says the ordinals are calculated, not observed native output, and that agreement with '
         "the native result also rests on the platform's double and math library (it calls exp and log). It "
         "refuses with ValueError('settings_invalid') what the native program does that cannot be rebuilt "
         'from its inputs: anything but plain integers (booleans too), a sample larger than the population, '
         'a sample of zero (the native sampler still writes one element), a seed of zero (the native '
         'generator then seeds from the clock), and values past the native integer bounds, among them a '
         'sample above the signed maximum divided by 13 because the native setup multiplies it by 13; these '
         "are the native definition's bounds, not a resource limit. A draw of exactly zero gives minus "
         'infinity from the logarithm, as in C, where Python would raise. The sample is counted to choose '
         "consensus columns, and the record names its basis 'deterministic_source_reconstruction' (a "
         'calculation from the saved rows, never output the program wrote) and keeps the seed, the ordinals, '
         "the rows' keys, the fragment count and whether the sample was rejected (more fragments than the "
         'limit). The counts the weights are made from are then made again over every row, because the '
         'native program resets its matrix after the sample. A rejected sample, or one giving no consensus '
         "column, falls back to all rows, and 'consensus_basis' says which basis was used.\n"
         '\n'
         'The split to copy when porting a native step. The generator and sampler, and the tree and cluster '
         'weightings, are small pure modules with no policy: they return raw operands and their evidence, '
         'and raise only closed codes. The decision to use them, the seed, the normalisation and the record '
         'belong to the code that owns the calculation, which turns those closed codes into a refusal and '
         'raises any other error on as an error of the code.\n'
         '\n'
         "Fixed numbers. The defaults 0.5 and 0.5 of '--symfrac' and '--fragthresh', the default weighting, "
         "the cluster cutoff 0.62 when '--wid' is not set, the one half of the span and gap rules, the 50000 "
         'rows above which the sample is taken (written in this function; the configuration also carries it '
         "as 'sampthresh'), and the generator's constants and the 13 at which the sampler switches method "
         "are the program's own definition, which the rebuild has to equal. The sample size, fragment limit "
         'and seed come from the bound configuration. None of them is a choice of an Episode.',
 'shows': 'from function_library.calculations import hmmer_alignment_preparation_calculations as m\n'
          'from function_library.calculations.hmmer_alignment_pb_sampling import sample_easel_pb_rows\n'
          '\n'
          'rows = [{"record_key": "k/sequence/%d" % i, "name": "s%d" % i, "occurrence": 1, '
          '"aligned_sequence": text,\n'
          '         "geometry_valid": True, "symbols_valid": True, "identity_unambiguous": True}\n'
          '        for i, text in enumerate(["ACD-F", "ACDEF", "AC--F"])]\n'
          'alignment = {"kind": "alignment", "record_key": "k", "header_valid": True, "complete": True, '
          '"column_count": 5,\n'
          '             "rows": rows, "issues": [], "column_annotations": {}}\n'
          'fast = m.reconstruct_alimask_model_map(alignment, settings={"--amino": True})\n'
          'assert fast["state"] == "present" and fast["map"] == [1, 2, 3, 5] and fast["basis"] == '
          '"fast_wpb"\n'
          'assert m.reconstruct_alimask_model_map(alignment, settings={"--amino": True, "--symfrac": '
          '0.9})["map"] == [1, 2, 5]\n'
          'by_hand = m.reconstruct_alimask_model_map(alignment, settings={"--amino": True, "--hand": True})\n'
          'assert by_hand["map"] is None and by_hand["issues"][0]["code"] == "rf_missing"\n'
          'alignment["column_annotations"] = {"RF": {"text": "xx.xx", "valid": True}}\n'
          'assert m.reconstruct_alimask_model_map(alignment, settings={"--amino": True, "--hand": '
          'True})["map"] == [1, 2, 4, 5]\n'
          '\n'
          'weights, trace = m._normalize_easel_weights([1.0, 2.0, 3.0])\n'
          'assert weights == [0.5, 1.0, 1.5] and trace["zero_sum"] is False\n'
          'assert m._normalize_easel_weights([0.0, 0.0])[0] == [1.0, 1.0]\n'
          'assert m._f32(0.1) != 0.1 and m._f32(m._f32(0.1)) == m._f32(0.1)\n'
          '\n'
          'sample = sample_easel_pb_rows(100000, sample_size=10000, seed=42)\n'
          'assert len(sample) == 10000 and sample == sorted(set(sample)) and sample == '
          'sample_easel_pb_rows(100000, sample_size=10000, seed=42)\n'
          'try:\n'
          '    sample_easel_pb_rows(100, sample_size=10, seed=0)\n'
          'except ValueError as error:\n'
          '    assert str(error) == "settings_invalid"\n',
 'runs': 'python',
 'seen_in': (('calculations/hmmer_alignment_preparation_calculations.py',
              'reconstruct_alimask_model_map with _pb_counts, _pb_consensus, _f32 and '
              '_normalize_easel_weights; _mask calls it for every masking or mapping mode but masking by '
              'columns and compares the output with its map and its fragment-marked rows'),
             ('calculations/hmmer_alignment_pb_sampling.py',
              'sample_easel_pb_rows: the generator and sampler ported operation by operation; the caller '
              'supplies the seed and decides whether to sample'),
             ('calculations/hmmer_alignment_tree_weights.py',
              'gsc_raw_weights and blosum_raw_weights give the raw weights of the tree and cluster settings, '
              'which _normalize_easel_weights then normalises'),
             ('readers/hmmer_alignment_preparation_data.py',
              'valid_alignment, annotation, effective_hmmer_alignment_alphabet and '
              "alimask_map_context_valid, and _PB_CONFIG with the sampler's sample size, fragment limit and "
              'seed'),
             ('tools/native_hmmer_preparation_driver.py',
              '_alimask_preflight_shared rebuilds the map before the program runs and turns each refusal '
              'code into a reason')),
 'leads_to': (('calculations/lessons/hmmer_alignment_tree_weights/gsc_raw_weights/the_rows_of_an_alignment_are_weighted_so_that_relatives_count_less_by_a_tree_or_by_groups_at_an_identity_cutoff.py',
               'the tree and cluster weightings this calls for its raw weights, and when each is wanted'),
              ('calculations/lessons/hmmer_alignment_preparation_calculations/calculate_hmmer_alignment_preparation_components/what_a_program_did_is_worked_out_again_from_its_saved_sheet_and_every_agreement_with_what_it_printed_is_a_check_that_may_be_unknown.py',
               'the whole check of a run this map is one step of, and how the executable is bound before the '
               'sample may be drawn'),
              ('readers/lessons/hmmer_alignment_preparation_data/alimask_map_context_valid/a_fact_the_bytes_in_hand_cannot_settle_is_carried_as_a_closed_operand_and_checked_where_it_is_received_never_found_again.py',
               "why the sampler's configuration and seed are carried as a closed saved operand and checked "
               'where received, never found again'))}
