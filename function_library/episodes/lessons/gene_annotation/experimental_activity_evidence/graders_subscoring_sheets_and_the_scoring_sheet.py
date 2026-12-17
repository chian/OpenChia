LESSON = {'topic': 'One grader per kind of experiment, one subscoring sheet per class of what experiments show, and '
          'one scoring sheet per claim',
 'use_when': 'many different kinds of measurement bear on the same question and must be graded each in its '
             'own way, then judged and combined into one score per candidate and one measure of progress',
 'files': ('messages/read_from_child.py', 'messages/final_to_parent.py', 'credit.py'),
 'says': 'Code grades in three levels, on the page Episode of each paper. A grader per kind of experiment '
         '(82 kinds, each with its converter) holds what the paper reports of one experiment, with no '
         'thresholds. A subscoring sheet per class of what an experiment shows (ligand binding, activity '
         'rate, transport response and so on) has one row per claim and judges its results (weight, support, '
         'opposition, status), after a check for relevance to the claim and for who was measured. The '
         "scoring sheet of a claim has one row per class its predicate needs and gives the claim's score; "
         'graders add into subscoring sheets and those into the score. The levels split so because quite '
         'different experiments evidence the same thing: the grader extracts, and the subscoring sheet, '
         'classed by what is evidenced, judges. The weight, which feeds the score, counts a conflicting '
         "criterion as 0; the resolution, which feeds the page's credit, counts it as resolved, since a "
         'definite answer lessens uncertainty. This Episode computes none of it and passes scores and '
         'features up unchanged.',
 'leads_to': (('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/from_a_raw_result_to_a_score_grader_subscoring_sheet_scoring_sheet.py',
               "The three steps worked through: where every threshold lives, how each sheet's weight puts "
               "different scales on one, how a claim's score adds its classes, and when a pure multiple is "
               'right instead of a sum.'),)}
