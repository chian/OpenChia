LESSON = {'topic': "Credit is how much more resolved the claim's sheet is than the sheet it was given, held at the "
          'most any sheet update has reached',
 'use_when': 'credit must come only from graded results filling a sheet, every grading recomputes the whole '
             'sheet from all that is held and may regroup it and lower a row, and the stop rule needs a '
             'credit that never falls',
 'files': ('credit.py', 'messages/internal_summary.py', 'task.py'),
 'says': "An update's credit is how much more resolved the claim's sheet is than the sheet the page was "
         "given: for each class of evidence the claim's relation needs, the row's resolution R after less R "
         'before, averaged over those classes, a class with no row counting 0. R of a row is the mean over '
         'its open questions: each criterion that applies, resolved by its degree; a conflicting criterion '
         'counted as resolved, because a definite answer lessens uncertainty; an unknown counted 0; and two '
         'more questions, whether the direction is known and whether independence is known. R is then '
         'multiplied by how close the best identified tested protein is to the target, which scales smoothly '
         "and is never a gate. So an update's credit lies between -1 and 1. Every update regroups all the "
         "records from the given sheet, so its credit is the page's whole credit at that moment, not an "
         "increment. The page's credit is the task's credit_unit times the most any update has reached, 0 "
         'before any. The reason: a later passage can change how earlier results group or pool and lower a '
         "row's R, and the credit is not to fall with it; the accumulation stop rule refuses a credit that "
         "falls. Credit is a function of resolution alone and never reads the sign or size of the claim's "
         'score. The page earns by filling out the grading sheet for the claim and by nothing else: a part '
         'read or a field stated earns nothing until it is on the sheet, a repeat of a held fact changes no '
         "R, and a child's own credit is never added. A credit that is not finite raises.",
 'shows': 'from '
          'function_library.episodes.gene_annotation.experimental_activity_evidence.literature.strategy.web_search.page.credit '
          'import credit\n'
          '\n'
          "def update(gain):   # one sheet update's credit channel: one record for the one proposed "
          'annotation\n'
          "    return [{'assertion_ref': 'claim', 'resolution_main': gain, 'credit': gain}]\n"
          '\n'
          "summary = {'task': {'credit_unit': 1.0}, 'sheet_update_credits': []}\n"
          'print(credit(summary, None))   # no update yet: 0.0\n'
          "summary['sheet_update_credits'] = [update(0.30)]\n"
          'print(credit(summary, None))   # 0.3\n'
          "summary['sheet_update_credits'] = [update(0.30), update(0.20)]\n"
          'print(credit(summary, None))   # a later regrouping lowered the sheet: still 0.3\n'
          "summary['sheet_update_credits'] = [update(0.30), update(0.20), update(0.45)]\n"
          'print(credit(summary, None))   # 0.45\n'
          "summary['task']['credit_unit'] = 2.0\n"
          "print(credit(summary, None))   # the commission's credit unit scales it: 0.9\n",
 'runs': 'python',
 'leads_to': (('literature/lessons/literature_row/merge_row_state/a_row_is_rebuilt_from_all_it_holds_and_named_by_its_content_so_its_credit_is_the_change_of_its_resolution.py',
               "how an update's credit is made: each row rebuilt from everything it holds, its credit the "
               'change of its resolution, a repeat exactly 0, and why that change can be negative'),
              ('literature/lessons/literature_resolution/criterion_resolution/one_verdict_read_as_weight_for_the_score_and_as_resolution_for_credit.py',
               "how each criterion's verdict becomes the resolution R this credit is built from, and why a "
               'check the paper shows failing counts as resolved here while it weighs nothing in the score'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/stop_after_a_flat_streak_or_when_no_part_is_left.py',
               'the stop rule that reads this credit and refuses one that falls, which is why the page holds '
               'the most any update has reached'),
              ('literature/lessons/literature_strongest_evidence/evidence_gain/above_the_grading_credit_is_the_gain_in_the_strongest_result_of_each_independent_group_over_the_sheet_given.py',
               'the other design, used by the Episodes above the page: credit as the gain of the strongest '
               'result in each independent group over the sheet given, which is never negative'))}
