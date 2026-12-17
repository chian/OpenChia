LESSON = {'topic': 'How much one kind of experiment can count at most (its evidence magnitude) is set per kind, from '
          "what the method's readout shows of the claim, and placed on one scale against its neighbours",
 'use_when': 'several kinds of experiment or methods bear on one claim and a result of a stronger method '
             'must count for more than a result of a weaker one; setting how much the best result of a '
             'method can ever count, for a measured number, a sentence in words and a stated absence alike; '
             'adding a new method to a scoring scale and deciding where it sits against the methods already '
             'there; deciding whether a doubt about a method belongs in its fixed value or in the weight of '
             'each experiment',
 'files': ('task.py', 'credit.py'),
 'seen_in': (('literature/literature_row_contract.py',
              "block (5), QUALITATIVE_LOG_RATIO: the rule 'a weaker assay carries less evidence' at its "
              'head, one value per kind with its reason beside it, many of them naming the values they sit '
              'between, and the rule some classes state again at the head of their own entries; then '
              'STATED_ONLY_STRENGTH and stated_strength, which scale it for a result in words; '
              'WEIGHT_UNKNOWN_BY_TYPE, its sibling per kind, with the check at import that this table does '
              'not have'),
             ('literature/literature_direction.py',
              "_quantitative multiplies the kind's magnitude by the strength of the measured constant, "
              '_qualitative by stated_strength(kind) for a detection and a non-detection alike; the unknown '
              'path never reads it'),
             ('literature/literature_activity_direction.py',
              'activity_direction_and_ratio: the ends of the scale come from the quantity '
              '(ACTIVITY_STRENGTH_ANCHORS), the magnitude from the experiment type, so two assays stating '
              'the same kcat differ only by their magnitudes'),
             ('literature/literature_*_direction.py',
              'the other measuring classes do the same at their return: '
              'QUALITATIVE_LOG_RATIO[experiment_type] times the strength'),
             ('literature/literature_row.py',
              'm_i = log_ratio_i * weight_i * effect_support_i: where the magnitude meets the weight of the '
              'experiment'),
             ('literature/literature_resolution.py',
              'row_weight: the other factor, the criteria of the experiment and weight_unknown for a check '
              'left unstated'),
             ('literature/literature_colocalization_criteria.py',
              "the docstring: the nearness limit of diffraction-limited imaging is carried by the kind's "
              'magnitude, not by a criterion')),
 'leads_to': (('literature/lessons/literature_row_contract/weight_unknown/how_much_an_unstated_check_counts_is_set_per_kind.py',
               'the sibling setting per kind: how much of this magnitude a result keeps when the paper '
               'leaves a check unstated'),
              ('literature/lessons/literature_direction/direction_and_ratio/a_measured_result_supports_by_where_its_best_determined_quantity_sits_on_its_own_scale_and_only_a_stated_non_detection_opposes.py',
               'how the magnitude is used: the strength on the scale it multiplies, the quarter a sentence '
               'in words counts, and why a measured number never opposes'),
              ('literature/lessons/literature_resolution/criterion_resolution/one_verdict_read_as_weight_for_the_score_and_as_resolution_for_credit.py',
               'how the other factor of the product, the weight of each experiment, is made from its '
               'verdicts on the checks')),
 'says': 'The point. Every kind of experiment carries one number, its evidence magnitude '
         'QUALITATIVE_LOG_RATIO[kind]: the most any result of that kind can count for or against a claim, '
         'measured, stated in words or stated as absent (how each result takes its share of it is the '
         "direction lesson's). It is the one place where a designer says how much a method can ever tell "
         'about a claim; it sits in the scoring contract and in no grader or converter, and it decides how '
         'far the best result of one method outweighs the best result of another on the same claim. It is '
         'set by one rule, a weaker assay carries less evidence, and each value is written with its reason.\n'
         "How a value is set. The question is what the method's readout shows of the claim itself. The "
         'reasons beside the values answer it along a few lines. (1) The reaction or the binding itself, or '
         'a proxy for it: a label-free, self-identifying readout of a defined pair (surface plasmon '
         'resonance, calorimetry 1.5) or a flux defined only by protein, lipid and gradient (a tracer moved '
         'into proteoliposomes 1.5) sits at the top; a reagent that reads ADP or NAD(P)H and not the '
         'reaction (luminescent 1.0), a surrogate dye (redox mediator 1.0), thermal stabilisation (0.6) or a '
         'productive share found by difference from a by-product (0.6) sit lower. (2) The product named and '
         'counted by the method, or known only through a separation or a reagent class: at an end point, a '
         'product seen by its mass against an authentic standard (1.4) or separated and identified against a '
         'standard (HPLC 1.3) sits above a label followed through a separation (radiometric 1.2), above a '
         'reagent that reports a class of products (colorimetric 0.9); in rates, a separated and counted '
         'product (quench flow, chromatography) and a followed label (radiometric) are level at 1.3, above a '
         'chromophore proxy (direct absorbance 1.2). (3) Direct contact or only nearness: proximity '
         'labelling, proximity ligation, colocalization and BRET (0.5) show that two partners are near '
         '(within about 10 nm for BRET, 40 nm for ligation, 250 nm for colocalization), not that they bind. '
         '(4) A defined system or a living host with its own background: in transport, the purified protein '
         'in proteoliposomes, a planar bilayer or on a solid-supported membrane (1.5, 1.4, 1.3) sits above '
         'oocytes and patch clamp (1.2, level with the vesicle assays that infer the species from '
         'trans-stimulation or a probe), above uptake by whole cells (1.0) and a balance in the medium or a '
         "dye (0.9). (5) How much an absent signal can exclude: the one value is also the magnitude of 'not "
         "detected', so a method whose absence is bounded by its detection limit and the substrates and "
         'conditions tried is not set above what its non-detection is worth (the direct absorbance rate '
         '1.2), and where a positive is strong but the method is insensitive the two pull against each other '
         'and the value is the compromise (an NMR time course, level with the direct absorbance rate); for '
         'the products of a reaction by NMR (1.3) the same insensitivity is carried instead by the '
         'signal-to-noise criterion, through the weight. Some classes state their own form of the rule at '
         'the head of their entries: at an end point the product named and quantified by the method itself '
         'is strongest and a class of products or a final signal alone weakest; for which products a '
         'reaction gives, the methods that identify species by structure (NMR, GC, chiral chromatography '
         '1.3) carry most, those that need response factors or identify by retention or signal alone less, '
         'those that tell species apart by size or spectrum alone least.\n'
         'Placed against neighbours. The scale is anchored at the label-free binding constants (1.5) and '
         'runs down to the reporter assays (yeast two-hybrid and split reporters 0.4), and it is one scale '
         'for every class: the rows of all classes of a candidate add on one axis (merger 2 sums over '
         'units), so a rate assay and a binding assay are weighed against each other through these numbers. '
         "Many reasons name the values they sit between ('slightly above spectro_direct 1.2 and under "
         "SPR/ITC 1.5'). A designer adding a method does the same: finds the methods whose readouts show as "
         'much of the claim, sets the value between them, and writes beside it which neighbours and why.\n'
         'How it meets the weight. On the row a result counts log_ratio x weight x effect_support, so the '
         'magnitude and the weight are two factors of one product, kept apart: the magnitude holds what is '
         'true of every result of the method, the weight what this experiment did, through its criteria, '
         'with weight_unknown setting what a check left unstated still counts. The reasons put each doubt on '
         'one side: that an absorbance change names a reaction only when the product is identified is a '
         'weight criterion, not the magnitude; that the two sides of an ATP-coupled ratio were matched is a '
         'weight criterion; that colocalization shows nearness within about 250 nm is the magnitude, while a '
         'heterologous or purified system and the controls raise the weight. A designer setting a new kind '
         'asks of each doubt whether every result of the method carries it (the magnitude) or only some '
         'experiments (a criterion), and counts it once. The two tables per kind are siblings: one says how '
         'much the method can count at most, the other how much of that an unvetted result keeps.\n'
         "Units. The magnitudes are natural-log evidence ratios, the unit the row's net and the axis scalar "
         'tanh(net / 2) are read in, so their size, not only their order, sets how quickly agreeing results '
         'fill the axis.\n'
         'As it is. WEIGHT_UNKNOWN_BY_TYPE raises at import unless it names exactly the experiment types; '
         'the magnitude table is not checked at load. It names every kind, and a kind left out of it would '
         'raise KeyError the first time a result of that kind supports or opposes; a result that is neutral '
         'or of unknown direction never reads it.\n'
         'Fixed numbers. Every value is a setting of automatic scoring: it trades how far the strongest '
         'result of one kind outweighs results of the others on the same claim, and how much one stated '
         'absence by that method opposes. No choice of an Episode turns on it.',
 'shows': 'from function_library.literature.literature_row_contract import EXPERIMENT_TYPES, '
          'QUALITATIVE_LOG_RATIO, STATED_ONLY_STRENGTH\n'
          'from function_library.literature.literature_direction import direction_and_ratio\n'
          'from function_library.literature.literature_activity_direction import '
          'activity_direction_and_ratio\n'
          '\n'
          'def stated(kind, statement):\n'
          "    return {'experiment_type': kind, 'direction_field_support': 'direct', 'extraction': "
          "{'quantities': {'effect': None}},\n"
          "            'qualitative_effect': {'statement': statement}}\n"
          '\n'
          'def measured(kind, value, unit, quantity_kind=None):\n'
          "    return {'experiment_type': kind, 'direction_field_support': 'direct', 'extraction': "
          "{'quantity_kind': quantity_kind,\n"
          "            'quantities': {'effect': {'status': 'point', 'unit': unit, 'value': value}, "
          "'effect_variance': None}}}\n"
          '\n'
          '# one value for every kind; the label-free binding constants on top, the reporter assays at the '
          'bottom\n'
          'assert set(QUALITATIVE_LOG_RATIO) == set(EXPERIMENT_TYPES)\n'
          "assert max(QUALITATIVE_LOG_RATIO.values()) == QUALITATIVE_LOG_RATIO['spr'] == "
          "QUALITATIVE_LOG_RATIO['itc']\n"
          "assert min(QUALITATIVE_LOG_RATIO.values()) == QUALITATIVE_LOG_RATIO['y2h']\n"
          '\n'
          '# a measured result at the strong end of its scale counts the whole magnitude of its kind, and no '
          'more\n'
          "assert direction_and_ratio(measured('spr', 0.5, 'nM'))['log_ratio'] == "
          "QUALITATIVE_LOG_RATIO['spr']\n"
          '# a rate: the ends belong to the quantity, the magnitude to the method\n'
          "assert activity_direction_and_ratio(measured('radiometric', 1e3, 's^-1', "
          "'turnover'))['log_ratio'] == QUALITATIVE_LOG_RATIO['radiometric']\n"
          '\n'
          '# in words: the same magnitude times the shared stated-only strength, a detection and a '
          'non-detection alike\n'
          "seen, absent = direction_and_ratio(stated('spr', 'interaction_detected')), "
          "direction_and_ratio(stated('spr', 'interaction_not_detected'))\n"
          "assert seen['direction'] == 'supports' and absent['direction'] == 'opposes'\n"
          "assert seen['log_ratio'] == absent['log_ratio'] == QUALITATIVE_LOG_RATIO['spr'] * "
          'STATED_ONLY_STRENGTH\n'
          '# a method whose own result is the yes or no observation keeps its whole magnitude in words\n'
          "assert direction_and_ratio(stated('y2h', 'interaction_detected'))['log_ratio'] == "
          "QUALITATIVE_LOG_RATIO['y2h']\n",
 'runs': 'python'}
