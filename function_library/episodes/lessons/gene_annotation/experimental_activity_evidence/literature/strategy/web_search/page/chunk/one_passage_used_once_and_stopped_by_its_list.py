LESSON = {'topic': 'Stop: a completion rule toward a target of 1 plus an input list of one passage, used up by the '
          'one go whatever it brings',
 'use_when': 'an Episode is handed a finite list of items, each to be processed once and never offered '
             'again, and must end when the list is empty with no choice that says it is done; a reader of '
             'one piece of text that must not re-read it; choosing between a completion and an accumulation '
             'stop rule',
 'files': ('yield_estimator.py', 'messages/internal_summary.py', 'task.py'),
 'says': 'Its stop rule is the completion controller with one more condition: when no item is left on the '
         "Episode's input list, it stops. The list holds the one window the parent commissioned, [offset, "
         'offset + limit]; the internal summary empties it as soon as any extract has run, whether that go '
         'held records, named no method or was refused, so the passage is read once and never offered again, '
         'and a decision asked for with an empty list raises. The design works from a checklist: once '
         'something has been extracted it is no longer an option, and the input list is what prevents a '
         'repeat, not the model and not the controller. Stopping on an empty list is one more condition in '
         "the Episode's own yield estimator; nothing outside the Episode ends it.\n"
         'The completion part fits the credit toward a finite target, 1.0, the top of a share. It stops when '
         'the upper bound of its forecast of the next gain is at or below the continuation cost, and its '
         'forecast is limited by the distance left to the target. Before the first go the forecast reaches '
         'up to 1, so the first go always runs; after it the list ends the Episode. With a list of one, the '
         'completion rule never decides here; with several items it could end the work before the list is '
         'used up, once the forecast says another item will not pay. A completion rule fits this leaf '
         'because its work has a finite target, a form filled; the page above it, whose work has no fixed '
         'end, uses an accumulation rule with its own list of unread pieces.\n'
         'The shared extraction code can show the model which fields an earlier extraction of the same '
         'window stated and left unstated, so that a further pass is not a blind repeat; this Episode passes '
         "over that, since its window is never read twice. The cost and the estimator's alpha come from the "
         'settings it is given; a cost not below the target is refused, and so is a unit observed after the '
         'list is empty.',
 'shows': 'from function_library.literature.literature_leaf_list_stop import '
          'ListBoundCompletionYieldController\n'
          '\n'
          '# The one passage, target 1.0, a cost and an alpha as settings.\n'
          "stop = ListBoundCompletionYieldController('chunk', 0.0, 0.001, 1.0, {'uncertainty_alpha': 0.05}, "
          'items=1)\n'
          'assert stop.state().decision.stop is False          # the first go always runs\n'
          "step = stop.observe('tool:extract:0', {'credit': 0.4, 'estimation_context': {'items_remaining': "
          '0}})\n'
          'record = step.decision.as_record()\n'
          "assert record['stop'] is True and record['stopped_by'] == ['items'] and step.marginal_credit == "
          '0.4\n'
          '\n'
          '# A passage that named no method earns 0 and is used up just the same.\n'
          "none_named = ListBoundCompletionYieldController('chunk', 0.0, 0.001, 1.0, {'uncertainty_alpha': "
          '0.05}, items=1)\n'
          "assert none_named.observe('tool:extract:0', {'credit': 0.0, 'estimation_context': "
          "{'items_remaining': 0}}).decision.stop\n",
 'runs': 'python',
 'leads_to': (('literature/lessons/literature_leaf_list_stop/ListBoundCompletionYieldController/a_completion_stop_with_one_more_condition_the_list_the_episode_keeps_is_empty.py',
               'How the empty-list condition is added to the completion controller without touching its '
               'rule, who counts the items, and how the record says which condition stopped the run.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/report/a_list_of_windows_used_up_one_a_go_stops_it.py',
               'The variation with several windows on the list, where the completion part can end the '
               'reading before the list is used up and the cost sets how far down it reads.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/stop_after_a_flat_streak_or_when_no_part_is_left.py',
               'The other circumstance, work with no fixed end: the page above stops by an accumulation rule '
               'after a streak of flat goes, or when no part is left unread.'),
              ('episodes/lessons/gene_annotation/which_stop_rule_fits_which_episode.py',
               'How to pick a stop rule for any Episode from what its credit counts and what one go is, with '
               'every rule of the tree side by side.'))}
