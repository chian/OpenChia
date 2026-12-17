LESSON = {'topic': 'Credit as the rise of the strongest evidence on the sheet the latest child returned, measured by '
          "the Episode itself, with the child's own credit shown and never added",
 'use_when': 'an Episode just above the place where results are graded must be credited for how much more is '
             "known about its claim, from the graded sheet its child hands back, while the child's credit "
             'measures something else',
 'files': ('credit.py', 'messages/internal_summary.py', 'messages/read_from_child.py'),
 'says': "Its credit is the rise of the strongest evidence on the claim's rows. It reads the sheet states "
         'the latest page returned and measures them against the sheet states its parent handed it (0 when '
         'it was handed none). Within each independent group of results only the strongest counts, less the '
         "strongest that the given sheet already held in that group, and the groups add. A result's strength "
         'is its log ratio times its weight times its effect support when it supports or opposes the claim, '
         'and 0 otherwise. Its weight falls smoothly with how far the tested protein is from the target, '
         'never as a gate, so the closest evidence says the most and distant evidence adds a little. The '
         'credit is therefore a function of two sheet states and nothing else, and a go earns the change it '
         "makes to the latest sheet. Only a page's return can change it. The search, the listing, Jev's "
         'scores, the pick and the fetch earn 0 by construction, and nothing the model writes turns credit '
         "on or off. It is not multiplied by the task's credit unit. A repeat, or a weaker result in the "
         'same group, adds nothing. Learning that results the given sheet already held are dependent costs '
         'nothing. The credit is not held at its highest, though. A later page whose sheet joins a group '
         'this run added to another group lowers it (a result of unknown preparation is dependent on every '
         'other result), and then the stop rule raises, because an accumulating credit may not fall. The '
         'circumstance: an Episode above the place where results are graded must be credited for how much '
         'more is known and how surely, not for reading, notes or write-ups, and not by trading its '
         "children's credit numbers. Its child's credit measures something else. The page's credit is the "
         "gain in resolution of the claim's rows, times the credit unit, held at the most any of its sheet "
         'updates reached, and the leaves below the page earn the share of asked fields they newly stated. '
         "This Episode shows each page's credit to its model and never adds it. Credit here is the continual "
         "gain in what is known, kept apart from the claim's score. That score is the answer: this Episode "
         'passes it up as the latest page left it, and more evidence can lower it. Its parent strategy, and '
         'the Episodes above that, use the same measure on the sheets they hold, so each level is paid only '
         'for what its own run added to the sheet it was handed. In the forecast a page is unbounded and '
         'every other step is 0. With this stop rule those numbers are only recorded.',
 'shows': 'import json\n'
          'from function_library.literature.literature_row import ROW_DEPENDENCE_KEYS\n'
          'from function_library.literature.literature_strongest_evidence import evidence_gain\n'
          '\n'
          'def result(ref, experiment, preparation, strength, direction="supports"):\n'
          '    row = {"result_ref": ref, "experiment_ref": experiment, "direction": direction,\n'
          '           "log_ratio": strength, "weight": 1.0, "effect_support": 1.0}\n'
          '    for key in ROW_DEPENDENCE_KEYS:\n'
          '        row[key] = preparation if key.endswith("_preparation_ref") else ref + ":" + key\n'
          '    return row\n'
          '\n'
          'class Held:\n'
          '    def __init__(self, states):\n'
          '        self.states = {ref: json.dumps({"row": {"assertion_ref": "claim", "sheet": '
          '"ligand_binding"},\n'
          '                                        "member_results": members}) for ref, members in '
          'states.items()}\n'
          '    def get_artifact(self, ref):\n'
          '        return self.states[ref]\n'
          '\n'
          'a, b = result("a", "e1", "p1", 1.0), result("b", "e2", "p2", 0.5)\n'
          'records = Held({"given": [a], "page1": [a, b], "page2": [a, b, result("a2", "e1", "p1", 0.3)],\n'
          '                "page3": [a, b, result("o", "e4", "p4", 0.2, "opposes")],\n'
          '                "page4": [a, b, result("c", "e3", None, 0.1)]})\n'
          '# What the given sheet held earns nothing; a new independent result adds its strength.\n'
          'assert evidence_gain(records, ["page1"], ["given"], "claim") == 0.5\n'
          '# A weaker repeat of the same experiment adds nothing; an opposing result is knowledge too.\n'
          'assert evidence_gain(records, ["page2"], ["given"], "claim") == 0.5\n'
          'assert abs(evidence_gain(records, ["page3"], ["given"], "claim") - 0.7) < 1e-12\n'
          '# A result of unknown preparation is dependent on a and b: they become one group, and the credit '
          'falls.\n'
          'assert evidence_gain(records, ["page4"], ["given"], "claim") == 0.0\n',
 'runs': 'python',
 'leads_to': (('literature/lessons/literature_strongest_evidence/evidence_gain/above_the_grading_credit_is_the_gain_in_the_strongest_result_of_each_independent_group_over_the_sheet_given.py',
               "The function this credit is: why the strongest of each group and not the row's score, why "
               'the given results are looked up inside the held groups, and the one case in which it falls '
               'from one return to the next.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/credit_the_most_resolution_any_sheet_update_reached.py',
               'The credit of the page that this Episode shows its model and never adds: the rise in the '
               "claim's resolution, held at the most any sheet update reached."),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/from_a_paper_to_a_score_one_sheet_filled_where_the_evidence_is_whole.py',
               'The whole chain this credit is one level of: where the sheet is filled, what goes down and '
               'up, and how each level reads its own credit from it.'),
              ('episodes/lessons/answer_question/progress_is_the_best_where_answers_replace_the_sum_where_work_adds.py',
               'The choice this credit makes, said for any Episode: where results add, credit sums what was '
               'added; where a new answer replaces the old, it is the rise of the best.'))}
