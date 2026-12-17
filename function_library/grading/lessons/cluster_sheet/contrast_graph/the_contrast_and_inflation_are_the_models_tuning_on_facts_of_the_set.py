LESSON = {'topic': "Clustering a similarity graph with MCL whose contrast and inflation the Episode's model chooses "
          'for each set, from small fixed sets, on facts of the set that name its choices; a check can send '
          'a choice that has no meaning on the set back as a thing to fix',
 'use_when': 'a clustering that puts everything in one cluster because every pair of the set is similar; a '
             'clustering parameter that has to be set differently for every set of sequences; deciding '
             "whether code or the Episode's model sets a tuning; rescaling or thresholding similarity "
             'weights before a graph clustering; showing a model the distribution of the scores before it '
             'tunes and what each try came to after; choosing between MCL, connected components and single '
             'linkage for a similarity graph; a clustering that drops the sequences with no edge; checking a '
             'chosen setting against the data before the job runs',
 'files': ('task.py', 'messages/internal_summary.py'),
 'with': ('percentile',
          'contrast_undefined',
          'abc_text',
          'parse_clusters',
          'with_singletons',
          'matrix_facts',
          'cluster_facts'),
 'says': "One clustering method, MCL, is kept, and the Episode's model tunes it for each set: the graph's "
         "contrast (contrast_graph, one of CONTRASTS) and MCL's inflation (INFLATIONS: 1.4, 2.0 or 4.0; "
         'lower is coarser, higher finer). It is a choice of the model because the right value differs from '
         "one set to the next and is read off the set's own numbers: a method that must be tuned differently "
         'for every protein is not tuned by code. So the model is shown the facts of the set before its '
         'first try and the facts of each try after, in numbers made to be read against its choices. Where '
         'one setting serves every set, code can fix it and no tries are needed.\n'
         '\n'
         "Why MCL, in the module's words: it 'is the established method for clustering a BLAST similarity "
         'graph (TribeMCL, OrthoMCL): it works on the weights themselves and, unlike connected components or '
         'single linkage, a chain of weak links through a multi-domain sequence does not merge two '
         "families.' Why a contrast as well: a set of one family has score ratios all high (0.74 to 1.0 on "
         'one such set), so MCL on the plain ratios gives one cluster at every inflation; the contrast lets '
         "the model separate what the set itself separates. The contrasts: 'none' (the ratios as they are), "
         "'rescale' (each weight mapped to the set's own range, (ratio - lowest) / (1 - lowest), so the "
         "lowest edge becomes 0 and a ratio of 1 stays 1; every edge is kept) and 'percentile_<q>' for q 25, "
         "50, 75 or 90 (only the edges at or above the q-th percentile of the set's ratios are kept, with "
         'their ratios unchanged).\n'
         '\n'
         'The facts name the choices. matrix_facts, shown once the matrix is held and before any try, gives '
         'the count of sequences, of pairs and of pairs with an alignment; over the aligned pairs the '
         "ratio's min, percentile_25, _50, _75, _90 and max; and per candidate group its size, the median "
         'ratio of its sequences to the target and the median ratio among its own sequences (a group of one '
         'has none), a pair with no alignment counting 0. Each percentile_<q> is computed by the same '
         'percentile function the contrast of that name cuts at (linear interpolation between the closest '
         'ranks), so the cut the model is shown, rounded to 4 decimals, is the cut that contrast keeps edges '
         "at or above; min is the ratio 'rescale' maps to 0. cluster_facts, shown with each try, gives the "
         "cluster count, the ten largest sizes, the size of the target's cluster and, per candidate group, "
         "how many of its sequences share the target's cluster and how many clusters they span; the tool "
         "adds how many edges the contrast kept of the graph's. These are a few numbers whatever the size of "
         'the set.\n'
         '\n'
         "The run of one try. abc_text writes the contrasted graph as MCL's '--abc' input, one "
         "'a<TAB>b<TAB>weight' line per edge; the tool runs 'mcl <graph> --abc -I <inflation> -o "
         "<clusters>'; parse_clusters reads its output, one cluster per line, ids split at the tabs. MCL "
         'reads edges, so a sequence with none is absent from its output, which happens when no pair with it '
         'aligned and also after a percentile contrast, which can leave a sequence with no edge. '
         'with_singletons therefore adds each unplaced id as a cluster of its own, and every MCL output goes '
         'through it before cluster_facts (which raises KeyError for an unplaced member) and the grading '
         '(which refuses a clustering that is not a partition of the set). Graded, such a sequence lies '
         "outside the target's cluster and lowers its candidate's share; if the target itself is left alone, "
         'every share is 0.\n'
         '\n'
         'A choice with no meaning on this set. contrast_undefined(graph, contrast) is True only for '
         "'rescale' on a graph whose lowest ratio is 1 or more (the ratio is capped at 1, so every ratio is "
         "1): there is no range to map, and contrast_graph would divide by zero. The tool's check_cluster "
         'builds the score-ratio graph of the held matrix, asks this, and returns the fix '
         "'contrast_undefined_on_this_matrix' on the field 'contrast', beside the fixes for an inflation or "
         'contrast outside the fixed sets, each with the set to choose from: nothing is forbidden ahead of '
         "time, and the fix names what is wrong with this choice on this matrix. In the library's example "
         'Episode check_cluster is called nowhere: its task.py offers the two fields as enums of the fixed '
         "sets in the answer's schema and passes the answer through valid_answer with no further check, so a "
         "'rescale' on a set whose every ratio is 1 raises ZeroDivisionError inside the try. A designer who "
         'wants that choice sent back as a fix calls check_cluster (or contrast_undefined) on the answer '
         "before the try runs. On a graph with no edges 'rescale' raises ValueError and a percentile "
         "contrast IndexError, and matrix_facts leaves 'ratio' out.\n"
         '\n'
         "Fixed numbers. The three inflations and the six contrasts are the vocabulary of the model's "
         "choice; which one fits a set is the model's decision, made on the facts. 25, 50, 75 and 90 in the "
         'facts are exactly the cuts of the percentile contrasts. The ratios shown rounded to 4 decimals, '
         'the ten largest cluster sizes listed beside the whole cluster count and the whole per-candidate '
         "counts, and the six decimals a weight is written with into MCL's file are how things are shown or "
         'written; no decision turns on them.',
 'shows': 'from function_library.grading.cluster_sheet import (CONTRASTS, cluster_facts, contrast_graph, '
          'contrast_undefined,\n'
          '                                                     matrix_facts, with_singletons)\n'
          '\n'
          "graph = [('target', 'r1', 0.93), ('target', 'r2', 0.40), ('r2', 'r3', 0.95)]\n"
          "members = [{'id': 'target', 'candidate': None}, {'id': 'r1', 'candidate': 'A'},\n"
          "           {'id': 'r2', 'candidate': 'B'}, {'id': 'r3', 'candidate': 'B'}]\n"
          'facts = matrix_facts(graph, members)\n'
          "cut = facts['ratio']['percentile_50']                       # the cut 'percentile_50' keeps edges "
          'at or above\n'
          "kept = contrast_graph(graph, 'percentile_50')\n"
          "assert cut == 0.93 and [(a, b) for a, b, _ in kept] == [('target', 'r1'), ('r2', 'r3')]\n"
          "assert contrast_graph(graph, 'rescale')[1][2] == 0.0           # facts['ratio']['min'] maps to 0\n"
          "clusters = with_singletons([['target', 'r1'], ['r2']], ['target', 'r1', 'r2', 'r3'])   # r3 had "
          'no edge left\n'
          "assert clusters == [['target', 'r1'], ['r2'], ['r3']]\n"
          'tried = cluster_facts(clusters, members)\n'
          "assert tried['groups'][1] == {'candidate': 'B', 'size': 2, 'in_target_cluster': 0, "
          "'clusters_spanned': 2}\n"
          "assert contrast_undefined([('a', 'b', 1.0), ('a', 'c', 1.0)], 'rescale') is True\n"
          "assert contrast_undefined(graph, 'rescale') is False and 'percentile_10' not in CONTRASTS\n",
 'runs': 'python',
 'seen_in': (('grading/cluster_sheet.py',
              'the module docstring (why MCL, why a contrast, why the model tunes it); CONTRASTS and '
              'INFLATIONS, the vocabulary of the choice; contrast_graph and percentile, the contrast and the '
              'cut; matrix_facts and cluster_facts, the facts before and after a try; abc_text, '
              'parse_clusters and with_singletons, the way into and out of MCL; contrast_undefined, a choice '
              'with no meaning on the set'),
             ('tools/all_vs_all_run.py',
              'cluster runs one try (contrast, abc_text, mcl, with_singletons, cluster_facts plus edges_kept '
              'and edge_count); held_matrix_facts gives matrix_facts for each held matrix; check_cluster '
              'turns an undefined contrast, or a value outside the sets, into a fix with the set to choose '
              'from'),
             ('episodes/gene_annotation/sequence_homology_evidence/all_vs_all/task.py',
              'the cluster action offers inflation and contrast as enums of the fixed sets, its instructions '
              'describe each contrast and the facts, and the answer passes valid_answer with no further '
              'check (check_cluster is not called)'),
             ('episodes/gene_annotation/sequence_homology_evidence/all_vs_all/messages/internal_summary.py',
              'the matrix facts and each try with its tuning and facts, as the model is shown them'),
             ('episodes/gene_annotation/sequence_homology_evidence/all_vs_all/messages/final_to_parent.py',
              "the committed clustering's inflation and contrast (a choice field of CONTRASTS), cluster "
              "count and the target's cluster size go up to the parent")),
 'leads_to': (('episodes/lessons/gene_annotation/sequence_homology_evidence/all_vs_all/the_model_sees_facts_densified_not_the_data.py',
               'why the model is shown these few facts of the set and of each try, and never the matrix or '
               'the member lists'),
              ('grading/lessons/cluster_sheet/grade_clustering/the_share_that_clusters_with_the_target_with_the_count_behind_it.py',
               "how the clustering the model commits is graded into each candidate's share and read by the "
               'parent'),
              ('grading/lessons/blast_all_vs_all_graph/build_edges/an_all_against_all_search_read_as_a_complete_graph_weighted_by_the_score_ratio.py',
               'where the score-ratio graph that is contrasted comes from, and why a search missing a self '
               'hit never reaches it'))}
