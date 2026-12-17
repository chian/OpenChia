LESSON = {'topic': 'The most one more test can add to a credit of entries plus one leading pair: a proved bound from '
          'where the candidates stand, built for each kind of test from how its values can lie',
 'use_when': 'a max potential for each action an Episode is offered, derived from the current state, so that '
             'a forecast can be the share of it such actions realized before and the stop rule can see when '
             'no action is worth its time; a credit whose sum has no fixed maximum; bounding a test whose '
             'values lie in [0, 1], one whose values can fall below zero, one weighed by the data behind it, '
             'a re-analysis of a dataset already tested, one that pays only for what it newly covers, and a '
             'classifier whose database covers only part of the candidates',
 'files': ('credit.py', 'yield_estimator.py'),
 'says': 'A max potential is the most credit an action can still add from the current state. Because the '
         'credit pays only new entries plus ONE differential a test, the bound of one more test is always '
         'two parts read from where the candidates stand: the most each candidate it could admit can enter '
         'with, plus, only when two listed candidates it can measure exist, the most one differential can '
         "be. Each is PROVED in its function's docstring. The Episode's forecast controller multiplies it by "
         'the share of their max potential such actions realized before, and the Episode stops when no '
         "action's forecast is worth its expected seconds. It sizes the forecast and is not a hard limit: a "
         'run is not stopped when a rise passes it. A repeat whose result is already held is priced 0 by the '
         'caller.\n'
         '\n'
         'Where the candidates stand. standing(measurements), per target through '
         'candidate_measurements.candidate_standing, gives every candidate measured so far its sheets, its '
         "score and 'listed' (its score above zero), with the values differential_credit uses; a target with "
         "no measurement is absent and callers read it with .get(target, {}). 'listed' follows the score "
         'now, while differential_credit keeps a candidate listed once it had a value above zero; the two '
         "agree whenever no value is below zero (an alignment's can be). For taxa the target's table "
         '(target_table) is the state.\n'
         '\n'
         "The variation, by how a kind of test's values can lie (w is the weight of its sheet):\n"
         '- Values in [0, 1] (a search, a scan, a pairwise comparison): test_max_potential(held, measurable, '
         'family, unseen, limit) is w x ((1 if two listed candidates are measured) + the new candidates, '
         "those not listed plus 'unseen' never met); with 'limit', the most candidates the test measures in "
         "all (a search's most hits, the number of profiles in the database), the best split of that limit "
         'between the pair and new candidates. Tight: the top two at w and 0, every new one at w. A test '
         'that measures one listed candidate and admits none gets 0.\n'
         '- A clustering, whose credit is weighed by evidence r(n) = n / (n + 4): cluster_test_bound(held, '
         'sizes) is w x (the sum of r over the new groups + min(r_a, r_b) of the two leading listed groups), '
         'from the planned group sizes alone (a group with no sequence is not measured). '
         "cluster_test_max_potential takes the dataset's best off it. Tight: the partition that puts every "
         "new group and a's in the target's cluster and b's outside gives exactly the bound. It is not "
         'bounded further, because which partition the clustering gives depends on the sequences and on the '
         "tuning the clustering Episode's model chooses after the commission. The bound is not monotone in "
         'the set: adding a listed candidate above the pair can replace a member of it, so the Episode '
         'searches the candidate sets for the largest.\n'
         '- A re-analysis of a dataset, which earns only its best test: dataset_test_max_potential(bound, '
         'best) is max(0, bound - best), since the dataset adds the largest of its test credits and nothing '
         'else of the credit changes when a test is appended; a plan that cannot beat what its dataset '
         'earned is priced 0, and the floor is the credit never falling. With joinings of names held the '
         'credit is the highest over several readings, so candidate_measurements.dataset_bests gives as '
         "'best' the lowest over the readings of best_g + C - C_g (C the highest credit, C_g the credit "
         'under reading g), which keeps the bound proved (the proof is its docstring).\n'
         '- An alignment, whose values can fall below zero: msa_test_max_potential is the sum of each new '
         "group's highest value m_c plus the largest m_a - l_b over two different listed groups, m and l "
         "from msa_alignment_sheet.score_bound and score_floor of the group's size and the target's length. "
         'Taking the largest over any two listed groups, not only the top two, keeps it a bound and does not '
         'make it tight. Another set of candidates from a search already aligned keeps this bound, never 0, '
         'because new combinations of sequences already aligned do matter and an alignment is sometimes '
         'really improved by removing a group; only an exact repeat (the same search and the same set) is '
         'priced 0.\n'
         '- A site report that pays only for positions it newly covers: metacats_test_max_potential is the '
         'sum of m_c over the new candidates plus the largest m_c among the listed ones (with two listed '
         'measurable), m_c being candidate_measurements.unconfirmed_positions (the target positions the '
         "alignment's matched stretches cover that no held report covered, read from the alignment's graded "
         'sheet by alignment_sheet) / REGION_RESIDUES x EXPECTED_DISTINGUISHING_SITES x SITE_WEIGHT x the '
         'msa weight. A candidate with nothing left to cover is not measured and is no partner; a report of '
         'an alignment already reported is refused by the request check and priced 0. What is left to '
         'confirm is what a further report can earn.\n'
         '- Taxa: taxon_candidates.test_max_potential(table, sheet, covers) is w + the claim support still '
         'owed + w for the differential for a classification, and w / 2 + the differential for a claim sheet '
         '(a claim admits nothing and earns at most the halves of its waiting claims); the differential '
         'counts only when lead_rivals finds two rivals the database covers, so a run whose database cannot '
         'speak of the leading pair has no room for one. The bits of one test sum to at most 1, which is why '
         "one test's entries are at most w. Because a strong result of every sheet counts about 1, the "
         'bounds of different tools are on one scale and can be weighed against their run times.\n'
         "- Feature calls: the module has no such function; the feature calling Episode's credit.py bounds "
         'each action from how its program works on a stretch of a given length (how many genes a strand '
         'holds, how many claims one reading, how many RNA hits), times the weight, plus the support of the '
         'claims that wait, plus one weight for the differential, a gene finding counted at its genetic '
         "code's share.\n"
         '\n'
         'With a joining of names held, every as-found bound of the names gets what one differential under '
         "the joining can add (the sequence homology Episode's grouping_room), since the pair under a "
         'joining may be one the as-found bound did not count.\n'
         '\n'
         "Fixed numbers: '2' is the two candidates a pair needs; 'limit' and 'unseen' come from the tool (a "
         "search's most hits, a database's number of profiles), not from a choice of the Episode; "
         'SUM_ROUNDING = 1e-9 in the taxa bound allows for bits summed in floating point coming out above 1 '
         'by a few units in the last place, a tolerance of the arithmetic. No decision of an Episode turns '
         'on them.',
 'shows': 'from function_library.grading.differential_credit import (cluster_test_max_potential, '
          'metacats_test_max_potential,\n'
          '                                                          msa_test_max_potential, standing, '
          'test_max_potential)\n'
          'from function_library.grading.taxon_candidates import SHEET_WEIGHT, target_table, '
          'test_max_potential as taxon_bound\n'
          '\n'
          "held = standing([{'test': 'pairwise:blastp@s1', 'candidate': 'A', 'value': 0.9},\n"
          "                 {'test': 'pairwise:blastp@s1', 'candidate': 'B', 'value': 0.6}])\n"
          '# Values in [0, 1]: the weight for each candidate it can admit, plus one pair when two listed '
          'ones are measured.\n'
          "assert test_max_potential(held, ['A', 'B', 'C'], 'pairwise') == 2.0\n"
          "assert test_max_potential(held, ['A'], 'pairwise') == 0.0\n"
          '# A search that returns at most 2 hits: two new candidates beat the one pair.\n'
          "assert test_max_potential(held, ['A', 'B'], 'pairwise', unseen=5, limit=2) == 2.0\n"
          "# A clustering: each new group's evidence n / (n + 4), the weaker evidence of the pair, less what "
          'the dataset earned.\n'
          "assert abs(cluster_test_max_potential(held, {'A': 16, 'B': 4, 'C': 1}, 0.0) - (0.2 + 0.5)) < "
          '1e-12\n'
          "assert abs(cluster_test_max_potential(held, {'A': 16, 'B': 4, 'C': 1}, 0.5) - 0.2) < 1e-12\n"
          "# An alignment, whose values can be below zero: a new group's highest, plus the widest "
          'highest-to-lowest gap of two listed.\n'
          "assert abs(msa_test_max_potential(held, {'A': 1.2, 'B': 1.0, 'C': 0.8}, {'A': -0.5, 'B': -0.4, "
          "'C': -0.3},\n"
          "                                  ['A', 'B', 'C']) - (0.8 + 1.6)) < 1e-12\n"
          '# A site report: a candidate with nothing left to confirm is not measured and is no partner.\n'
          "assert abs(metacats_test_max_potential(held, {'A': 0.5, 'B': 0.0, 'C': 0.2}, ['A', 'B', 'C']) - "
          '0.2) < 1e-12\n'
          '# Taxa: no room for a differential when the database cannot speak of the leading pair.\n'
          "rows = [{'taxon_id': lineage[-1], 'name': '', 'rank_code': '', 'lineage_taxon_ids': lineage, "
          "'bit': 0.5}\n"
          '        for lineage in ([10239, 100, 300], [10239, 101, 400])]\n'
          "table = target_table([{'test': 'kraken2:viral@s1', 'target': 's1', 'covers': [10239], 'rows': "
          "rows, 'claim': False,\n"
          "                       'unplaced': []}])\n"
          "w = SHEET_WEIGHT['vitap:DB_hybrid_MSL37_RefSeq209_IMGVR']\n"
          "assert abs(taxon_bound(table, 'vitap:DB_hybrid_MSL37_RefSeq209_IMGVR', [10239]) - 2 * w * (1 + "
          '1e-9)) < 1e-9\n'
          "assert abs(taxon_bound(table, 'vitap:DB_hybrid_MSL37_RefSeq209_IMGVR', [2]) - w * (1 + 1e-9)) < "
          '1e-9\n',
 'runs': 'python',
 'seen_in': (('grading/differential_credit.py',
              'standing, test_max_potential, cluster_test_bound, cluster_test_max_potential, '
              'dataset_test_max_potential, msa_test_max_potential, metacats_test_max_potential (with '
              "_new_and_pair_room): each a proof in its docstring, adjusted to how its kind of test's values "
              'can lie'),
             ('grading/candidate_measurements.py',
              'candidate_standing per target; dataset_bests, the best kept proved over several readings; '
              'unconfirmed_positions and alignment_sheet, what a further site report can newly cover'),
             ('grading/taxon_candidates.py',
              "test_max_potential from the target's table: entries at most the weight plus the claim support "
              'owed, a claim sheet half, a differential only with two rivals the database covers; '
              'SUM_ROUNDING'),
             ('grading/msa_alignment_sheet.py',
              'score_bound and score_floor, the most and least a group can score in an alignment not yet '
              'made'),
             ('episodes/gene_annotation/sequence_homology_evidence/credit.py',
              'max_potential per action, msa_value, metacats_value, all_vs_all_value and the searches over '
              'candidate sets; grouping_room added under a joining. all_vs_all_value does not call '
              'cluster_test_max_potential: it composes dataset_test_max_potential of cluster_test_bound plus '
              'grouping_room, so the bound holds under the joinings held (the same number with none)'),
             ('episodes/gene_annotation/organism_identification/credit.py',
              'each run still to be made priced by taxon_candidates.test_max_potential; a run already held '
              '0'),
             ('episodes/gene_annotation/feature_calling/credit.py',
              "the feature calls' bounds, from how each program works on a stretch of a given length"),
             ('yield_estimators/yield_control.py',
              'the forecast controller that multiplies a max potential by the share such actions realized '
              'before')),
 'leads_to': (('episodes/lessons/gene_annotation/sequence_homology_evidence/a_proved_most_possible_gain_for_every_step.py',
               'the Episode that prices every step it offers by these bounds, a repeat at zero'),
              ('yield_estimators/lessons/yield_control/ForecastYieldController/forecast_each_offered_step_against_its_seconds.py',
               "the stop that turns these bounds into forecasts and weighs them against each step's seconds"),
              ('grading/lessons/msa_alignment_sheet/score_bound/proved_bounds_of_a_group_score_price_an_alignment_not_yet_made.py',
               "where the most and the least an alignment's group can score come from, before the alignment "
               'is made'),
              ('grading/lessons/differential_credit/differential_credit/re_analyses_of_held_data_earn_only_what_they_add.py',
               "why a re-analysis is bounded by what beats its dataset's best, and a site report by the "
               'positions still unconfirmed'))}
