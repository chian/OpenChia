LESSON = {'topic': 'Tests drawn from the same data earn once, by their best; a site report earns only for positions '
          'no earlier report covered; a clustering on thin data earns less',
 'use_when': 'several tests can be run again on the same underlying data, with other settings or other '
             'subsets, and credit should pay for an improvement or for new coverage but never for a '
             'replicate',
 'files': ('credit.py',),
 'says': 'Three rules keep the same evidence from being paid twice. (1) One dataset, one credit: the '
         'alignments of one search, and apart from them its clusterings, earn together their largest test '
         'credit, so a later one earns only by how much it beats the best: an improvement earns, a replicate '
         "earns 0, and a candidate's sheet value from one dataset is its largest. (2) A MetaCATS report "
         'earns by confirming conserved sites against a gene family, and only for new regions: the target '
         'positions its confirmed stretches cover that no earlier report covered for that candidate, never '
         "merely for running on a new alignment. (3) A clustering's credit is weighed by each candidate's "
         "evidence n/(n+4) (a differential by the weaker side's), while its value stays its plain share: "
         'more data is better, and clusters with little data earn less. The max potentials follow the same '
         'rules, so a replicate is forecast 0.',
 'leads_to': (('grading/lessons/differential_credit/differential_credit/re_analyses_of_held_data_earn_only_what_they_add.py',
               'The three rules as the credit functions apply them: how a test names its dataset, what comes '
               'back per dataset, and when each rule fits another Episode.'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/the_same_evidence_is_paid_once_whatever_way_it_comes_back.py',
               'The whole path of which tests on the same data are one way: every way the same evidence can '
               'come back, with the rule for each.'),
              ('grading/lessons/differential_credit/test_max_potential/the_most_one_more_test_can_add_from_where_the_candidates_stand.py',
               'How each rule shapes the bound of a further step, so that a replicate is forecast 0 and an '
               'improvement keeps its margin.'))}
