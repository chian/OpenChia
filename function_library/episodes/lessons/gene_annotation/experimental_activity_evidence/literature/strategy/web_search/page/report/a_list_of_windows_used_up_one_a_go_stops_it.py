LESSON = {'topic': 'Stop: a completion rule toward a share of 1, plus an input list of the windows that loses one '
          'window each go, whatever the go brought',
 'use_when': 'an Episode is handed a finite list of pieces, each to be processed once and never offered '
             'again, and must end when the list is empty or earlier when further pieces are forecast not to '
             'pay; keeping repeats out with the input list rather than with the model or the stop rule',
 'files': ('yield_estimator.py', 'messages/internal_summary.py', 'messages/read_from_parent.py'),
 'says': 'The stop rule is the completion controller with one more condition: when no item is left on the '
         "Episode's input list, it stops. The list is the commissioned windows; after k extracts it is the "
         'windows from the k-th on, so each go uses up one window whether it held records, named no method '
         'or was refused, and no window is read twice. The input list is what keeps repeats out, not the '
         "model and not the controller; and stopping on an empty list is one more condition in the Episode's "
         'own yield estimator, so nothing outside the Episode ends it.\n'
         'The completion part fits the signed credit, the share of the asked fields stated, toward the '
         'target 1.0, the top of a share. It stops when the upper bound of its forecast of the next rise is '
         'at or below the continuation cost, the forecast limited by the distance left to the target; with '
         'no forecast yet it does not stop, so the first window is always read. Unlike its sister that reads '
         'one passage, where the list ends the Episode after one go and the completion part never decides, '
         'here the list holds as many windows as the commission gives, and the completion part can end the '
         'reading before the list is used up once windows stop adding filled fields. Windows left unread '
         "then stay on the parent's list of unread pieces. A completion rule suits work with a finite list "
         'or target; the page above it, whose work has no fixed end, uses an accumulation rule.\n'
         "The cost and the estimator's alpha are settings handed in, tuned for the case: a higher cost ends "
         'the reading sooner after windows that fill nothing, saving model calls and time at the risk of '
         'leaving a later window with results unread; a lower cost reads further down the list. A cost not '
         'below the target is refused, and a unit observed after the list is empty raises.',
 'shows': 'from function_library.literature.literature_leaf_list_stop import '
          'ListBoundCompletionYieldController\n'
          '\n'
          '# Three windows, target 1.0, a cost and an alpha as settings.\n'
          "stop = ListBoundCompletionYieldController('report', 0.0, 0.001, 1.0, {'uncertainty_alpha': 0.05}, "
          'items=3)\n'
          'assert stop.state().decision.stop is False                 # the first window is always read\n'
          "stop.observe('tool:extract:0', {'credit': 0.5, 'estimation_context': {'items_remaining': 2}})\n"
          '# The second window names a new method whose form is mostly unstated: the share falls, and '
          'nothing refuses it.\n'
          "fell = stop.observe('tool:extract:1', {'credit': 0.3, 'estimation_context': {'items_remaining': "
          '1}})\n'
          'assert round(fell.marginal_credit, 9) == -0.2 and fell.decision.stop is False\n'
          "last = stop.observe('tool:extract:2', {'credit': 0.45, 'estimation_context': {'items_remaining': "
          '0}})\n'
          "assert last.decision.as_record()['stopped_by'] == ['items']\n",
 'runs': 'python',
 'leads_to': (('literature/lessons/literature_leaf_list_stop/ListBoundCompletionYieldController/a_completion_stop_with_one_more_condition_the_list_the_episode_keeps_is_empty.py',
               "How the list is wired to the completion rule: the Episode's items_remaining tells the "
               'controller what is left after each go, and the record of a run says whether the list or the '
               'estimator stopped it.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/chunk/one_passage_used_once_and_stopped_by_its_list.py',
               'The same rule with a list of one passage, the variation for a reader handed one chosen '
               'piece, where the list ends the Episode after its one go.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/stop_after_a_flat_streak_or_when_no_part_is_left.py',
               'The rule for the other circumstance, the page above whose work has no fixed end: an '
               'accumulation rule with no cost that stops after a streak of flat goes or when no part is '
               'left.'),
              ('yield_estimators/lessons/stop_rules/bounded_quality/the_cost_of_going_on_and_how_to_set_it.py',
               'How to set the continuation cost this rule is handed: what a higher or lower cost buys in '
               'goes that add nothing before the stop, and why a reader with target 1.0 takes the cost as it '
               'is given.'),
              ('episodes/lessons/gene_annotation/which_stop_rule_fits_which_episode.py',
               'How to pick a stop rule for any Episode from what its credit counts and what one go is, with '
               'the completion, bounded-quality, accumulation and forecast rules of the tree side by side.'))}
