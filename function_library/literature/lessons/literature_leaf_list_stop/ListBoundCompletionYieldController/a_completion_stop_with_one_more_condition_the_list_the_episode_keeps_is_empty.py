LESSON = {'topic': 'Add one stopping condition to a completion stop rule, an input list that is empty, by a subclass '
          'that leaves every other part of the rule as it was and is told by the Episode how many items '
          'remain',
 'use_when': 'an Episode works through a list known when it starts, each item to be used once, and must end '
             'when none is left even if its estimator would still go on; deciding how an input list is wired '
             'to a stop rule, who counts the items, what a unit that reports no count means, and what is '
             'recorded of why the Episode stopped',
 'files': ('yield_estimator.py',),
 'with': ('ListStopDecision',),
 'says': 'ListBoundCompletionYieldController(epoch, initial_credit, cost, target, settings, items=n) is the '
         'completion controller and nothing more except one condition: when no item remains on the list, '
         "stop. It is a subclass, so the runner, which admits only the library's controllers by their type, "
         'treats it as the completion controller it is; its estimator, cost, target, forecast and stop rule '
         "are the completion controller's own and are not touched. While an item remains, every step and "
         "state it gives is exactly the completion controller's. With none left, it gives the completion "
         'decision with stop set to true, as a ListStopDecision, whose record also holds the list at the '
         "start (items), what remains (items_remaining) and stopped_by, the conditions that hold: 'items' "
         "alone, or 'estimator' and 'items' when the completion rule would also have stopped. So the record "
         'of a run says which condition ended it.\n'
         'Who counts. The controller does not know what an item is or when one is used up. The Episode says '
         'so: its yield_estimator.py binds items_remaining(summary), and after each completed unit the '
         "system puts that number into the unit's estimation_context, which the controller reads. A unit "
         'that reports no number consumes one item. The Episode decides what consumes an item: the leaves '
         'that read a passage empty their list once an extract outcome of the window is held (their internal '
         'summary builds the list), so a window is not offered again.\n'
         'Construction and use. items must be a positive integer, because the loop runs at least one unit; '
         'anything else raises. Observing a unit once the list is empty raises. An Episode that is resumed '
         'replays its recorded units through observe, so the list is consumed again unit by unit and its '
         'state stops where the run stopped. A new epoch built with transitioned is a plain completion '
         'controller and carries no list.\n'
         'Circumstance. Use it where the list is known when the Episode starts and the work has a finite '
         'target (a form filled, a share of fields stated); the list then keeps repeats out and the '
         'completion rule can end the work earlier. Where the list is found only as the Episode goes (a '
         'search still to run) it cannot be given at the start: the accumulation controller is told after '
         'each go how many remain, and a go that reports no number leaves the list unsettled, which stops '
         "nothing. This class holds no number of its own; the cost and the estimator's settings are handed "
         'in and tuned for the case.',
 'shows': 'from function_library.literature.literature_leaf_list_stop import '
          'ListBoundCompletionYieldController\n'
          '\n'
          'def stop_rule(items):\n'
          "    return ListBoundCompletionYieldController('leaf', 0.0, 0.001, 1.0, {'uncertainty_alpha': "
          '0.05}, items=items)\n'
          '\n'
          'rule = stop_rule(3)\n'
          'assert not rule.state().decision.stop                         # the first unit always runs\n'
          "rule.observe('unit0', {'credit': 0.2})                        # no count reported: it consumes "
          'one item, two remain\n'
          "last = rule.observe('unit1', {'credit': 0.3, 'estimation_context': {'items_remaining': 0}})  # "
          'the Episode says none remain\n'
          'record = last.decision.as_record()\n'
          "assert record['stop'] is True and record['stopped_by'] == ['items'] and record['items'] == 3\n"
          'try:\n'
          "    rule.observe('unit2', {'credit': 0.4})\n"
          'except RuntimeError:\n'
          '    pass\n'
          'else:\n'
          "    raise AssertionError('a unit after the list is empty is refused')\n"
          'try:\n'
          '    stop_rule(0)\n'
          'except ValueError:\n'
          '    pass\n'
          'else:\n'
          "    raise AssertionError('a list of no items is refused')\n",
 'runs': 'python',
 'seen_in': (('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/chunk/yield_estimator.py',
              'items=1: the list is the one commissioned window, so the Episode ends after its extraction; '
              "items_remaining(summary) is the length of the summary's input list"),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/table/yield_estimator.py',
              'the same with a table region as the one window'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/report/yield_estimator.py',
              'items=len(windows): one window used up each go, and the completion part may end the reading '
              'before the list is used'),
             ('yield_estimators/yield_control.py',
              'CompletionYieldController, which this extends, and ContinuationDecision, which '
              'ListStopDecision extends')),
 'leads_to': (('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/chunk/one_passage_used_once_and_stopped_by_its_list.py',
               'the list of one passage, where the completion part never decides'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/report/a_list_of_windows_used_up_one_a_go_stops_it.py',
               'a list of several windows, where the completion part can end the reading first'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/an_accumulation_stop_told_after_each_go_how_many_results_are_left.py',
               'the other circumstance: a list found as the Episode goes'),
              ('episodes/lessons/gene_annotation/which_stop_rule_fits_which_episode.py',
               'how to choose between a completion, a bounded-quality, an accumulation and a per-step '
               "forecast stop from what credit counts and what one go is, with a reading leaf's empty list "
               'as its one added condition'))}
