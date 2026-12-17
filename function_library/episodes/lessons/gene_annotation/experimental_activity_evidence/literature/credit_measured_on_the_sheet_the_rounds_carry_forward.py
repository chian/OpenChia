LESSON = {'topic': 'Credit measured on the one sheet its rounds carry forward: the rise of the strongest evidence '
          'over the sheet it was given, never the sum of what its rounds report',
 'use_when': 'an Episode sends the same child several times, each run continuing one shared graded sheet, '
             'and must be credited for continual progress in what is known while the score of the answer may '
             'rise or fall; deciding whether credit should follow the best task score or the continual gain',
 'files': ('credit.py', 'messages/internal_summary.py'),
 'says': "Credit is evidence_gain over the claim's rows: on the latest sheet states a round returned, for "
         "each independent group of results the strongest result's strength (log ratio x weight x effect "
         'support, where the weight falls smoothly with how far the tested protein is from the target), less '
         'the strongest of that group already on the sheet this Episode was given, summed over groups; 0 '
         'before any round returns. Each round is handed the latest sheet and hands back the whole sheet as '
         'it stands after it, so the latest return carries every earlier result and credit is read from it '
         'alone: a round earns what its new results add to the strongest of each group, a repeat or a weaker '
         'result in a group already held adds nothing, and a read of a held record earns 0. The credit a '
         'round reports is shown to the model and never added: up the chain credit is how much more is known '
         'and how certain, not a trade in credit numbers, and a level earns only through the grading sheet '
         'being filled. Nothing the model writes turns it on or off, the commissioned credit unit does not '
         "enter it, and it is never bounded or rescaled; a value that is not finite raises. The claim's "
         'score that comes back with each round is the task score: support and opposition are means within '
         'each group, so weak or contrary evidence can lower it, as a task score may: it ranks the answers, '
         'and counterevidence lowers it. Credit instead follows continual progress, since a round that finds '
         'opposing evidence has still learned something about the claim while it lowers the score; a credit '
         'that followed the best score would pay that round nothing. The levels differ in what progress is '
         'measured by: a leaf by the share of the asked fields it newly states, the page by the most its '
         'sheet updates have settled, and the search, the strategy, this Episode and the one above it by '
         'this gain, each against the sheet it was given, so a parent that sends this Episode again with the '
         'sheet it returned pays only for what is new.',
 'leads_to': [('literature/lessons/literature_strongest_evidence/evidence_gain/above_the_grading_credit_is_the_gain_in_the_strongest_result_of_each_independent_group_over_the_sheet_given.py',
               'The function this credit calls, with why it takes the strongest result of each independent '
               'group, why it is the gain over the given results and not a difference of the evidence held, '
               'and the one case in which it can still fall from one held state to the next.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/returning_the_rise_on_a_sheet_a_later_run_continues.py',
               'How the parent adds up the rise each run returns, and the other design, a standing credit '
               'taken as it stands, for a child whose earlier records are passed back to it instead of a '
               'sheet.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/credit_the_most_resolution_any_sheet_update_reached.py',
               'The credit of the level where grading happens: how much more resolved the sheet is than the '
               'one it was given, held at its most because a later regrouping can lower a row, for an '
               'Episode that rebuilds the sheet from every record at each update instead of receiving it '
               'from a child.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/shortest_window_stop_where_a_go_is_a_whole_strategy.py',
               "The stop rule that reads this credit's rise after every go, and why a credit that fell would "
               'raise there.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/from_a_paper_to_a_score_one_sheet_filled_where_the_evidence_is_whole.py',
               'The whole chain this credit sits in: how each level from the page up reads its own credit '
               'from the sheet, and how the leaf and the page are credited otherwise.')]}
