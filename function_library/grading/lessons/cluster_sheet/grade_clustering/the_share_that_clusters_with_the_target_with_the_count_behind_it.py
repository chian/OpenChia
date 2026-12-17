LESSON = {'topic': "Grading a committed clustering as, for each candidate, the share of its sequences in the target's "
          'cluster, with the count behind the share kept beside it; and when that test tells candidates '
          'apart',
 'use_when': 'turning a clustering of a target with candidate groups into one measurement per candidate on a '
             '0 to 1 scale; candidate names or labels that may not be distinct groups at all; testing '
             "whether the groups a search's labels make are real before comparing them; a value (a share, a "
             'fraction) that looks the same whether one item or twenty stand behind it; recording what a '
             'graded result was made from so that a replicate can be told from new work; deciding what a '
             'clustering test can earn on a set that is all one family',
 'files': ('task.py', 'credit.py'),
 'with': ('group_values',),
 'says': 'The test asks one question per candidate: when the target and the top hits of every candidate are '
         "clustered together on their own similarity, do this candidate's sequences fall in the target's "
         'cluster? grade_clustering grades the one clustering an Episode commits into a sheet whose value '
         "for each candidate group is the SHARE of its sequences in the target's cluster, 0 to 1: about 1 "
         'when every one groups with the target, 0 when none does. Beside the share the sheet keeps the '
         "count behind it (the group's size and how many are in the target's cluster) and the identity of "
         'the set it was made from, because the reader weighs the share by the count and prices a replicate '
         'at nothing.\n'
         '\n'
         'Its circumstance: candidate labels that may name the same thing, for example a whole viral '
         'polyprotein and the polymerase piece cut out of it, listed as two names of one search. There a '
         'comparison of the groups (an alignment score, say) means little until the groups are known to be '
         'different, and an all-against-all search with a clustering builds up sureness about the groups '
         'first. A clustering only makes sense with an all-against-all score, so the search and the '
         'clustering are tools of one Episode, which the parent commissions as one of the decisions it '
         'makes, not as a fixed step of a pipeline. When it says nothing: on a set that is one family (every '
         'score ratio high, 0.74 to 1.0 on one such set) MCL on the plain ratios gives one cluster at every '
         "inflation and every candidate's share is 1.0, so the test cannot tell candidates apart unless the "
         "contrast the Episode's model chooses separates what the set itself separates; it would for "
         'candidate groups of different families. Such a measurement earns little, and the forecast does not '
         "see it coming: it is made before the matrix exists, from the candidates' sizes and standing, and "
         'rules out no partition (cluster_test_max_potential). A clustering whose candidate names turn out '
         'not to be different groups gives the two leaders the same share, so it earns no difference between '
         'them (only the entries of candidates not yet on the list), and a later clustering of the same '
         'search that does no better earns nothing; that zero is a real finding about the groups, and a '
         'group with share 0 is still measured.\n'
         '\n'
         "The sheet. Schema 'cluster_sheet'; the method; the parameters (in the library's Episode the "
         'inflation, the contrast, the name of the edge weight and the sha256 of the mcl program); the '
         "commission (search_ref, the sorted candidates, per_candidate); the set (sequences, the target's "
         "id, the cluster count, the largest cluster's size, the count of singletons); every cluster with "
         "its members; every member with its cluster; the target's cluster; and per candidate group its "
         "size, in_target_cluster and share. members are the set's rows in file order, {'id', 'candidate', "
         "'accession', 'md5'}, the target's id 'target' (TARGET_ID) and its candidate None. A clustering "
         'that is not a partition of exactly the members (an id missing, repeated or foreign) raises '
         "ValueError 'cluster_sheet_clusters_differ_from_the_members', which is why MCL's output passes "
         "through with_singletons first; no member with the id 'target' raises StopIteration. A candidate "
         'with no sequence in the set has no group and gives no row. The share is on the scale of the '
         "parent's other tests: a typical strong result is 1.0, so the parent's credit, which weighs each "
         'family of test by one over its typical strong value, gives the cluster test weight 1.\n'
         '\n'
         "Graded once, by code. The tool's commit_clustering grades the clustering the model commits and "
         "keeps the grading beside a source of provider 'all_vs_all', the one graded test of the commission; "
         'tries are never graded.\n'
         '\n'
         'The reading side. group_values(sheet) gives (candidate, share, size, in_target_cluster) per group, '
         "in the sheet's order. The parent's measurements (candidate_measurements._held_cluster) read it as "
         "test 'cluster:<method>', one 'product' measurement per candidate valued at its plain share, with "
         "size, in_target_cluster and the dataset (the commission's search_ref) kept beside it. The size is "
         "the candidate's evidence, r(n) = n / (n + 4) for n sequences (one 0.2, four 0.5, eighteen 0.82), "
         "by which differential_credit weighs the credit, an entry by the candidate's own r and the "
         'difference of the two leaders by the smaller r of the pair, because more data is better and a '
         'cluster with little data earns less. When the parent joins several candidate names into one group, '
         'their measurements become one, the summed in_target_cluster over the summed size, as one name '
         'would have measured (differential_credit.regrouped); that is why the counts and not only the share '
         'are returned. The dataset carries the rule that one dataset earns one credit: all the clusterings '
         'of one search earn the largest test credit among them together, so a clustering may be improved to '
         'earn more but a replicate earns nothing. The commission recorded on the sheet is read back '
         '(all_vs_all_run.held_clusterings, and commission_keys with search and candidates only), so a '
         'commission of the same candidates of the same search, at any number of sequences each, is a '
         'replicate: it is not refused (check_commission accepts it) and its forecast is 0.\n'
         '\n'
         'No fixed number here decides anything: the pseudo-count 4 is CLUSTER_PSEUDO_COUNT in '
         'differential_credit, a weight inside automatic scoring code.',
 'shows': 'from function_library.grading.cluster_sheet import METHOD, grade_clustering, group_values\n'
          '\n'
          "members = [{'id': 'target', 'candidate': None, 'accession': None, 'md5': 'm0'},\n"
          "           {'id': 'r1', 'candidate': 'A', 'accession': 'a1', 'md5': 'm1'},\n"
          "           {'id': 'r2', 'candidate': 'B', 'accession': 'b1', 'md5': 'm2'},\n"
          "           {'id': 'r3', 'candidate': 'B', 'accession': 'b2', 'md5': 'm3'}]\n"
          "sheet = grade_clustering([['target', 'r1', 'r2'], ['r3']], members, method=METHOD,\n"
          "                         parameters={'inflation': 2.0, 'contrast': 'percentile_50'},\n"
          "                         commission={'search_ref': 'search-1', 'candidates': ['A', 'B'], "
          "'per_candidate': 2})['sheet']\n"
          "assert sheet['target_cluster'] == {'index': 0, 'size': 3} and sheet['set']['singleton_count'] == "
          '1\n'
          "assert group_values(sheet) == [('A', 1.0, 1, 1), ('B', 0.5, 2, 1)]   # share, and the count "
          'behind it\n'
          'try:\n'
          "    grade_clustering([['target', 'r1']], members, method=METHOD, parameters={}, commission={})\n"
          "    raise AssertionError('a clustering that leaves members out is refused')\n"
          'except ValueError as error:\n'
          "    assert str(error) == 'cluster_sheet_clusters_differ_from_the_members'\n",
 'runs': 'python',
 'seen_in': (('grading/cluster_sheet.py',
              'grade_clustering, the sheet and its share; group_values, what the reader takes from it; the '
              'module docstring on the scale of the share'),
             ('tools/all_vs_all_run.py',
              'commit_clustering grades the committed clustering once and keeps it as the source of provider '
              'all_vs_all; held_clusterings and commission_keys read the commission back; check_commission '
              'accepts a replicate'),
             ('grading/candidate_measurements.py',
              "_held_cluster: test 'cluster:<method>', one measurement per candidate, with size, "
              'in_target_cluster and the dataset'),
             ('grading/differential_credit.py',
              'TYPICAL_STRONG_VALUE of the cluster test (1.0); cluster_evidence, the weight r(n); regrouped, '
              'the share of a joined group from the summed counts; cluster_test_max_potential, the most one '
              'more clustering can add'),
             ('episodes/gene_annotation/sequence_homology_evidence/task.py',
              "the parent's description of the all_vs_all commission: what is graded, that one search is one "
              'dataset, and what comes back'),
             ('episodes/gene_annotation/sequence_homology_evidence/credit.py',
              'the forecast of a commission: the bound of cluster_test_max_potential over the planned sizes, '
              'composed there from cluster_test_bound and dataset_test_max_potential, 0 for a replicate '
              '(commission_keys)')),
 'leads_to': (('episodes/lessons/gene_annotation/sequence_homology_evidence/all_vs_all/the_commit_go_grades_and_settles_by_code.py',
               'the unit that calls this grader when the model commits, keeps the sheet as the one graded '
               "test and settles the parent's annotations in the same go"),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/all_vs_all/tries_earn_nothing_and_one_commit_is_graded.py',
               'why only the committed clustering is graded, and the part of that design not to copy: '
               "grading that waits on the model's commit"),
              ('grading/lessons/differential_credit/differential_credit/re_analyses_of_held_data_earn_only_what_they_add.py',
               'how the share and the count are credited: weighed by the evidence n / (n + 4), and the '
               'clusterings of one search earning once by their best'),
              ('grading/lessons/differential_credit/test_max_potential/the_most_one_more_test_can_add_from_where_the_candidates_stand.py',
               'the most one more clustering can add, from the planned group sizes, which the forecast of a '
               'commission is made from'))}
