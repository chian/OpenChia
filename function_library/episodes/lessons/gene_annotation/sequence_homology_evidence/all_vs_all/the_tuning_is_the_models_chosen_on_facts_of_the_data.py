LESSON = {'topic': "A method whose right setting differs from case to case is tuned by the Episode's model, from "
          'small fixed sets, after it is shown summary facts of the data and of each try',
 'use_when': "a clustering or other method has parameters whose right values depend on each case's data, and "
             'the model should choose them with summary statistics of the data in front of it rather than '
             'code fixing one value for every case',
 'files': ('task.py', 'messages/internal_summary.py'),
 'says': 'A setting that must be tuned for every case differently is tuned by the Episode, not by code. Here '
         'it is the clustering of the all-against-all matrix. The method works on the similarity scores '
         'themselves: MCL on a graph whose weight for a pair is its BLAST bit score over the smaller of the '
         "two sequences' scores against themselves (the larger of the pair's two directions, capped at 1), "
         "so the weight runs from 0 to 1 and the sequences' lengths do not count. For each try the model "
         'chooses an inflation (1.4, 2.0 or 4.0: lower is coarser clusters, higher finer) and a contrast: '
         "the ratios as they are, rescaled so the set's lowest ratio is 0, or only the edges at or above the "
         "25th, 50th, 75th or 90th percentile of the set's ratios. A set drawn from one family has ratios "
         'that are all high, so MCL on the plain ratios gives one cluster; the contrast lets the model '
         'separate what the set itself separates. It chooses on facts, not blind. Once the matrix is held it '
         "is shown the matrix facts: the pairs and the pairs with an alignment, the ratios' minimum, the "
         'four percentiles (each the cut its contrast would keep edges at or above) and maximum, and per '
         'candidate the median ratio among its own sequences and to the target, a pair without an alignment '
         "counting 0. After each try it is shown that try's facts: the cluster count, the largest sizes, the "
         "size of the target's cluster and, per candidate, how many of its sequences are in the target's "
         'cluster and how many clusters they span. It is told that the same tuning of the same matrix gives '
         'the same clustering again, and a partition already held is reported as that clustering, not kept a '
         'second time. The fixed sets make every answer a controlled value the schema can list; which tuning '
         "to try next, and when to stop trying and commit, are the model's. Where one setting serves every "
         'case, code can fix it and no tries are needed.',
 'leads_to': (('grading/lessons/cluster_sheet/contrast_graph/the_contrast_and_inflation_are_the_models_tuning_on_facts_of_the_set.py',
               'the clustering functions in full: what each contrast does to the graph, how MCL is run and '
               'the sequences it leaves out are added back, and which contrast has no meaning on a set'),
              ('grading/lessons/blast_all_vs_all_graph/build_edges/an_all_against_all_search_read_as_a_complete_graph_weighted_by_the_score_ratio.py',
               'how the all-against-all report becomes the score-ratio graph that is tuned: the best '
               'alignment of each pair, the check that every sequence found itself, and why a ratio and not '
               'a bit score'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/all_vs_all/tries_earn_nothing_and_one_commit_is_graded.py',
               'what becomes of the tries: kept and shown but never graded or credited, and how one of them '
               'is committed and read by the parent'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/a_tool_called_in_the_go_or_put_in_a_child_for_its_iterating.py',
               'why a setting that must be tried several ways makes its own child Episode, while a call '
               'whose right setting is known beforehand stays a tool called in a go'))}
