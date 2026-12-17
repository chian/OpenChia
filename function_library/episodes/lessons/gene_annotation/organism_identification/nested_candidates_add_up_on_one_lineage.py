LESSON = {'topic': 'Scoring candidates that are nodes of a hierarchy: support at a vaguer node counts for every finer '
          'candidate inside it, and only candidates on different branches are rivals',
 'use_when': 'the answer is a choice among categories nested in a hierarchy (a taxonomy, a tree of classes '
             'or kinds), tools answer at different depths, and agreement between tools on one branch should '
             'count for more than either alone',
 'files': ('credit.py', 'goal.py', 'task.py'),
 'says': "A candidate's score is the weighted support on its whole lineage, so a call at a family supports "
         'every genus and species inside it and the finest candidate the tools agree on scores most. A taxon '
         'and its ancestor are never rivals, only different supporting pieces of information; two candidates '
         "are rivals when neither is on the other's lineage (two families, or two species of one genus, "
         'which share the support above them and differ by the evidence for each species). The separation '
         'the credit pays for is between the leader and the best candidate off its lineage. This lets tools '
         'that reach different depths (exact k-mers to the species, marker genes to the family, protein '
         'alignment to family or class) add up on one lineage instead of competing, so a vaguer call never '
         'undoes a finer one. The answer is the leader, its rival and the deepest taxon they share, which '
         'says how far the placement is settled. A run measures a candidate only when the candidate lies '
         'under the top taxa its database covers: a tool says nothing of what its database does not hold. '
         'With flat answers, where any two candidates are rivals, the nesting adds nothing and a plain '
         'differential sheet does the same work.',
 'leads_to': (('grading/lessons/taxon_candidates/target_table/nested_candidates_add_up_and_claims_wait.py',
               'the scoring code in full: a candidate admitted late starts from its deepest listed ancestor '
               'so the order of tests does not matter, and the other direction, where support flows up from '
               'parts to a whole'),
              ('episodes/lessons/gene_annotation/rivals_kept_and_the_two_leaders_told_apart.py',
               'the pathway this is one step of: what a rival is in each of three Episodes, which candidates '
               'a test measures, and when a credit for telling two leaders apart is the wrong credit'),
              ('grading/lessons/ncbi_taxonomy/prepared_taxonomy/the_taxa_of_every_sheet_placed_on_one_prepared_taxonomy.py',
               "how every tool's taxa are put on one taxonomy, so that whether one lies inside another is a "
               'single check of lineage ids'),
              ('episodes/lessons/gene_annotation/coherence_is_how_the_whole_picture_scores.py',
               'the pathway in which support adding up along one lineage is one of the smallest cases: which '
               'parts add, and which have their score multiplied by how they agree with the rest, as the '
               'genetic code held against the organism'))}
