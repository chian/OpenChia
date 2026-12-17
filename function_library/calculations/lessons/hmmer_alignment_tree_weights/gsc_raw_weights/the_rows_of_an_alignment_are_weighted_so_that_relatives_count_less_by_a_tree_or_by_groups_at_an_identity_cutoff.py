LESSON = {'topic': 'Weighting the rows of an alignment so that close relatives count less: by a tree built from '
          'pairwise identities, with branch length shared out down the tree (the base), or by groups of rows '
          'linked at an identity cutoff, each group counting once (the variation); both return raw weights '
          'with their evidence and leave normalising to the caller',
 'use_when': 'a count, a consensus or a model is built from many aligned sequences and near-identical rows '
             'must not count as independent evidence, the weights must be worked out by code anyone can '
             'inspect and repeat from the saved rows, and a designer must choose between a weight that '
             "varies with how crowded a row's neighbourhood is and a plain rule that each group of relatives "
             'above a cutoff counts once',
 'files': ('task.py',),
 'says': "The point: a row's weight falls with how many close relatives it has, and the evidence for the "
         'weight is returned with it. Both functions take rows already turned into capital residue letters '
         "and the gap symbols '-', '~', '*', and share their input check (_validated_residues) and their "
         'identity (_native_pair_identity: positions where both rows hold the same residue, over the smaller '
         "of the two rows' residue counts; a degenerate code matches only itself, gaps and non-residues "
         'count toward nothing, and a row with no residues gives 0.0). Both give raw operands only and '
         'normalise nothing: the caller owns the ordered sum, the divide-then-scale step and the case of a '
         "zero sum, and picks the method by the program's own setting. Both give a single row 1.0, raise "
         "only the closed codes ValueError('settings_invalid'), ValueError('alignment_invalid') (an empty "
         'list, rows of unequal or zero width, symbols outside the residues and gaps) and '
         "ValueError('weight_invalid') (a negative or non-finite weight), and set no limit on the work and "
         'pick no other algorithm, since the calculation must be the native one.\n'
         '\n'
         "The base, gsc_raw_weights(sequences, residue_symbols=...), gives {'raw_weights', 'tree': "
         "{'children', 'branches', 'clade_sizes'}}. The distance between two rows is 1 minus their identity; "
         'rows are joined by UPGMA (the closest pair joins, the new node sits at half their distance, and '
         'its distances to the rest are means weighted by clade size). The weight of a row is found by '
         "walking the tree twice: up, to total the branch length below each node; down, handing each node's "
         'inherited weight to its two children in proportion to the branch length below each (by clade size '
         "when both are zero) and adding each child's own branch. Rows that share branches get small "
         'weights; a row far from all others gets a large one. Rows that are all identical give all-zero raw '
         "weights, which the caller's normaliser turns into equal weights and records as a zero sum. The "
         'port keeps the native order of operations: the scan for the closest pair, the two swaps that move '
         'the joined rows to the end, multiply-then-divide in the share. The work is cubic in the number of '
         'rows. The branch lengths are auxiliary units of the weighting, not a phylogeny.\n'
         '\n'
         'The variation, blosum_raw_weights(sequences, residue_symbols=..., identity_cutoff=c), swaps the '
         'tree for single-linkage groups: two rows are linked when their identity is at least c, a group is '
         "every row reachable through links, and each row weighs 1 over its group's size, so a group's "
         'weights add up to 1 and ten copies of one sequence weigh as much as one. It returns '
         "{'raw_weights', 'clusters': {'assignment', 'sizes', 'identity_cutoff'}}. What was adjusted: no "
         "tree; a cutoff, which is the caller's setting and is checked here (a finite number from 0 to 1 "
         "inclusive, else 'settings_invalid'); at 0 every row links to every other, at 1 only rows where "
         'every residue of the row with fewer residues matches the other row at the same position, and a row '
         "with no residues links to none above 0. The group numbers follow the native routine's own stack "
         'and swap order and are not renumbered by the lowest row; the weights do not depend on the '
         'numbering. A single row still gets its one group in the diagnostics though the native weighting '
         'returns early. The work is quadratic in the number of rows.\n'
         '\n'
         'When a designer wants which. The tree gives a weight that varies smoothly with the distances to a '
         "row's neighbours and returns the tree as its evidence; the groups give a rule a reader can check "
         'by eye (rows at or above c are one group, which counts once) and return the groups as evidence, at '
         "the price of a cutoff to set. The same caller has a third way, the program's default "
         'position-based weight (a row holding symbols that are rare in their columns weighs more), which '
         'needs no comparison of pairs; it is taught with the map it serves. In the code these are not a '
         "designer's choice but the program's setting being reproduced ('--wgsc', '--wblosum' with '--wid', "
         'or neither).\n'
         '\n'
         'How the caller uses them (reconstruct_alimask_model_map): it passes the digitised rows and the '
         "alphabet's residue symbols, the cutoff from '--wid' (0.62 when not set), normalises the raw "
         'weights with _normalize_easel_weights, turns the three closed codes into an incompatible result '
         'and raises any other error on, and keeps the raw weights, the normalisation and the tree or the '
         "groups in its 'weighting_trace'.\n"
         '\n'
         'Fixed values: none is chosen in this module. The 1.0 and one half in the distance and the height, '
         "the scan order and the swap order are the native definition; the cutoff's default is the caller's. "
         'No decision of an Episode turns on them.',
 'shows': 'from function_library.calculations.hmmer_alignment_tree_weights import gsc_raw_weights, '
          'blosum_raw_weights\n'
          '\n'
          'rows = ["ACDE", "ACDE", "ACDF", "WWWW"]\n'
          'residues = "ACDEFGHIKLMNPQRSTVWY"\n'
          'tree = gsc_raw_weights(rows, residue_symbols=residues)\n'
          'weights = tree["raw_weights"]\n'
          'assert len(weights) == 4 and weights[3] > weights[0] == weights[1] and '
          'len(tree["tree"]["children"]) == 3\n'
          'assert gsc_raw_weights(["ACDE"], residue_symbols="ACDE")["raw_weights"] == [1.0]\n'
          'assert gsc_raw_weights(["ACDE", "ACDE"], residue_symbols="ACDE")["raw_weights"] == [0.0, 0.0]\n'
          '\n'
          'groups = blosum_raw_weights(rows, residue_symbols=residues, identity_cutoff=0.62)\n'
          'assert groups["clusters"]["sizes"] == [3, 1]\n'
          'assert groups["raw_weights"][0] == groups["raw_weights"][2] == 1 / 3 and groups["raw_weights"][3] '
          '== 1.0\n'
          'assert sum(blosum_raw_weights(rows, residue_symbols=residues, '
          'identity_cutoff=0.0)["raw_weights"]) == 1.0\n'
          'try:\n'
          '    blosum_raw_weights(rows, residue_symbols=residues, identity_cutoff=1.5)\n'
          'except ValueError as error:\n'
          '    assert str(error) == "settings_invalid"\n',
 'runs': 'python',
 'seen_in': (('calculations/hmmer_alignment_tree_weights.py',
              'gsc_raw_weights with _upgma_tree (the base); blosum_raw_weights (the variation: '
              'single-linkage groups at a cutoff in place of the tree); _validated_residues and '
              '_native_pair_identity are shared by both'),
             ('calculations/hmmer_alignment_preparation_calculations.py',
              "the caller: reconstruct_alimask_model_map picks the method by the run's setting, passes the "
              'cutoff, normalises with _normalize_easel_weights and keeps the evidence; its default branch '
              'is the position-based weight')),
 'leads_to': (('calculations/lessons/hmmer_alignment_preparation_calculations/reconstruct_alimask_model_map/a_program_s_choice_at_a_threshold_is_rebuilt_in_its_own_steps_order_and_width_and_its_random_sample_from_its_own_generator_and_seed.py',
               "the reconstruction these weights feed: the normalisation in the program's order, the third, "
               'position-based weighting, and the threshold they decide'),)}
