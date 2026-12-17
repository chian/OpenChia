LESSON = {'topic': 'Tests that re-work data already held earn only what is new: the tests of one dataset earn '
          'together only their best, a clustering is weighed by the data behind each candidate, and a report '
          'of sites earns only for positions no earlier report covered',
 'use_when': 'an Episode that can run the same analysis again on data it holds, with other settings or '
             'another subset (re-aligning, re-clustering, re-fitting, re-reporting sites); keeping a '
             'replicate from earning again while still paying a real improvement; a test whose value is a '
             'share a candidate with one data point reaches as easily as one with many; a test that confirms '
             'regions or sites and should earn only for regions it newly shows',
 'files': ('credit.py', 'yield_estimator.py'),
 'says': 'In the credit for candidate answers, a test that brings new data (a new search, a scan, a pairwise '
         'comparison) adds up as its own test. A test made from data already held is credited so that only '
         'what is new earns, by three adjustments, each to one kind of re-analysis.\n'
         '\n'
         "ONE DATASET, ONE CREDIT (differential_credit). A measurement may name its 'dataset'. Each test of "
         'a dataset is computed at its own place in the order, with its entries and its one differential, '
         'and its TEST CREDIT is their sum; all the tests of one dataset together earn the MAXIMUM of their '
         'test credits. So a later test earns only what it beats the best so far by, a replicate earns 0, '
         "and the credit still never falls. A candidate's sheet value from one dataset is likewise its "
         "largest over that dataset's tests, never their sum, so a replicate adds nothing to a score either. "
         'Why: one dataset earns one credit; a re-analysis can be improved to earn more but cannot be '
         'replicated to earn again; for alignments, the next alignment of a search scores only if it is '
         'better than all the prior ones, which keeps it from earning in silly ways. Without it each '
         "replicate would earn its full entries and differential again. It comes back as 'test_credits', "
         "'entry_credits' and 'datasets' (per dataset 'best', 'best_test' and 'earned', what each of its "
         'tests added). Which tests are one dataset is set by the reading (candidate_measurements): a '
         'clustering names the graded search its set is drawn from, and an alignment names '
         "alignment_dataset(that search), 'alignment:' + the search, so the alignments and the clusterings "
         'of one search are two datasets, two different tests of the search, each earning its own. An '
         "alignment's value for a function group is PSSM_SCALE x the group's PSSM log-odds score of the "
         "target in bits, as it is (it can be below 0 and is not capped at 1; it records 'score_bits' and "
         "'effective_number'; a PSSM score rewards a diverse group).\n"
         '\n'
         'A CLUSTERING WEIGHED BY ITS DATA (differential_credit.cluster_evidence). A clustering gives each '
         "candidate group with a sequence in the set the share of its sequences in the target's cluster, "
         "recording 'size' and 'in_target_cluster'; a candidate with none in the set gives no measurement. "
         'The VALUE stays the plain share, so sheets and scores are unchanged, but the CREDIT of a test of '
         "the cluster family is weighed by each candidate's evidence r(n) = n / (n + CLUSTER_PSEUDO_COUNT): "
         'an entry earns r(n) x its entry score, and the one differential min(r_a, r_b) x |d_a - d_b|, a '
         'pair being only as good as its weaker side. One sequence weighs 0.2, four 0.5, eighteen 0.82. Why: '
         'a share is as easy to reach on one sequence as on many, so without the weight a clustering could '
         'earn nearly its whole credit by adding a candidate that rests on one sequence; more data is '
         'better, and clusters with little data earn less. Every other family has evidence 1. Two '
         'measurements of one candidate in one test with different evidence are refused (ValueError).\n'
         '\n'
         'A SITE REPORT PAYS ONLY NEW POSITIONS (candidate_measurements). A report of significant sites run '
         'on a held alignment gives, per candidate, the stretches of its confirmed conserved sites on '
         'positions of the target (runs of sites at most STRETCH_GAP apart); each report is one test of the '
         'msa family. It measures a candidate only for target positions that no earlier held report covered '
         "for it, carried across reports in arrival order, and records 'new_positions' and "
         "'covered_positions'; a report that covers only positions already covered earns nothing. Why: such "
         'a report earns by confirming conserved sites against a gene family, and should earn only when it '
         'identifies new regions, not when it merely runs on a new alignment; so the regions go in the '
         "grading sheet and are compared with past sheets. Anchoring them to the target's own positions "
         'keeps small differences between alignments from giving new positions; a stretch that overlaps a '
         'known one earns only its new positions; a long continuous stretch earns more than one site. It '
         'names no dataset: its rule is the positions.\n'
         '\n'
         'When to use which: the dataset rule where a step can re-run an analysis on data already held and a '
         "better run should still earn its margin; the evidence weight where a test's value is a share or "
         'fraction that thin data reaches as easily as thick; the new-positions rule where what a test finds '
         'can be placed on the target and compared with what earlier tests found. The most one more such '
         "test can add follows from each: its bound less the dataset's best, the evidence of the groups "
         'planned, the positions still unconfirmed.\n'
         '\n'
         'Fixed numbers, each a tuned setting inside automatic scoring that no decision of an Episode turns '
         "on: CLUSTER_PSEUDO_COUNT = 4 trades how fast a candidate's weight rises with its data (the "
         "sequence homology Episode's credit definition record carries it, so learned forecasts are kept "
         "apart if it changes); PSSM_SCALE (1 / 719.78) puts an alignment's bits on the scale of the other "
         'tests; EXPECTED_DISTINGUISHING_SITES = 7, the expected number of distinguishing sites of one '
         'candidate in one alignment, with SITE_WEIGHT = 1/7 so the expected sites are worth about 1; '
         'REGION_RESIDUES = 70, the length of target positions worth those sites. As the code stands a '
         "report's value is its new positions / 70: a whole 70-residue stretch is worth 1, one new site "
         '1/70.',
 'shows': 'from function_library.grading.differential_credit import cluster_evidence, differential_credit\n'
          '\n'
          "search = [{'test': 'pairwise:blastp@s1', 'candidate': 'A', 'value': 0.9},\n"
          "          {'test': 'pairwise:blastp@s1', 'candidate': 'B', 'value': 0.6}]\n"
          "cluster = [{'test': 'cluster:mcl@c1', 'candidate': 'A', 'value': 1.0, 'size': 16, 'dataset': "
          "'s1'},\n"
          "           {'test': 'cluster:mcl@c1', 'candidate': 'B', 'value': 0.0, 'size': 4, 'dataset': "
          "'s1'}]\n"
          "again = [dict(row, test='cluster:mcl@c2') for row in cluster]\n"
          'once = differential_credit(search + cluster)\n'
          "# The clustering's one pair moves by 1.0, weighed by the weaker side's evidence: 4 / (4 + 4).\n"
          'assert (cluster_evidence(1), cluster_evidence(4)) == (0.2, 0.5) and '
          "once['differentials'][-1]['value'] == 0.5\n"
          '# A second clustering of the same search is a replicate: it earns 0 and adds nothing to a score.\n'
          'twice = differential_credit(search + cluster + again)\n'
          "assert twice['credit'] == once['credit'] and twice['scores'] == once['scores']\n"
          "assert twice['datasets']['s1']['earned'] == {'cluster:mcl@c1': 0.5, 'cluster:mcl@c2': 0.0}\n",
 'runs': 'python',
 'seen_in': (('grading/differential_credit.py',
              "the one-dataset rule in differential_credit (test credits, 'datasets', _sheet_value taking "
              "the largest from one dataset), cluster_evidence and _evidence weighing a cluster test's "
              'entries and pair'),
             ('grading/candidate_measurements.py',
              "alignment_dataset and _held_msa (an alignment's dataset and PSSM value), _held_cluster (a "
              'share with its size, named by its search), _held_metacats (only positions no earlier report '
              'covered), the constants E, SITE_WEIGHT and REGION_RESIDUES'),
             ('grading/cluster_sheet.py',
              "group_values, the share, size and count in the target's cluster of each group"),
             ('grading/msa_alignment_sheet.py', 'PSSM_SCALE and the stretches of matched conserved sites'),
             ('episodes/gene_annotation/sequence_homology_evidence/credit.py',
              'the credit definition record carrying the pseudo-count; the prices of a further alignment, '
              'clustering and report')),
 'leads_to': (('episodes/lessons/gene_annotation/sequence_homology_evidence/the_same_evidence_is_paid_once_whatever_way_it_comes_back.py',
               'the pathway these rules are part of: every way the same evidence can come back, and the rule '
               'that pays it once'),
              ('grading/lessons/differential_credit/test_max_potential/the_most_one_more_test_can_add_from_where_the_candidates_stand.py',
               'the bounds of a further re-analysis that follow from these rules, so a replicate is forecast '
               'at nothing'),
              ('grading/lessons/cluster_sheet/grade_clustering/the_share_that_clusters_with_the_target_with_the_count_behind_it.py',
               'how a clustering is graded into the share and the count behind it that the evidence weight '
               'reads'),
              ('grading/lessons/msa_alignment_sheet/grade_alignment/an_alignment_graded_against_candidate_groups.py',
               "where an alignment's PSSM score and the matched stretches a site report is valued by are "
               'made'))}
