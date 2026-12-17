LESSON = {'topic': 'Why a go on which nothing could happen is left out of the stop rule, and why a go that tried and '
          'earned nothing is not',
 'use_when': 'an Episode spends goes waiting, preparing or finding nothing there to work on, and its stop '
             'rule must not read those goes as work that has stopped paying',
 'files': ('task.py', 'yield_estimator.py'),
 'says': 'The ready rules read a go as evidence of how fast credit comes only when something could have come '
         'of it. A go that was never trying to earn is no failure to earn: a stop rule that counts every go '
         'spent preparing as one that earned nothing has its rate dragged down by them, and stops an Episode '
         'one step short of the product that finishes its job. So task.py writes "nothing_done": True in the '
         'outcome of a go that could not try, and observations leaves that go out of everything, its seconds '
         'too, so the fit is exactly what it would be without it. The other side holds as firmly: a go that '
         'tried and earned nothing is the very evidence the stop reads, and is not marked. Goes left out are '
         'never fitted: a run whose every go says nothing_done stays unfitted, and the runner asks '
         'should_stop nothing until fit says fitted, so such a run is never ended by its rule. Marking a go '
         'that tried hides from the rule that the work has stopped paying.',
 'shows': 'from function_library.yield_estimators.stop_rules import finite_target\n'
          '\n'
          'RULE = finite_target(target=1.0)\n'
          'waiting = [{"credit_before": 0.0, "credit_after": 0.0, "seconds": 5.0, "outcome": '
          '{"nothing_done": True}}] * 3\n'
          'assert RULE.fit(waiting, RULE.SETTINGS)["fitted"] is False\n'
          'tried = [{"credit_before": 0.0, "credit_after": 0.4, "seconds": 5.0, "outcome": {}}]\n'
          'assert RULE.fit(waiting + tried, RULE.SETTINGS) == RULE.fit(tried, RULE.SETTINGS)\n',
 'runs': 'python',
 'leads_to': (('yield_estimators/lessons/stop_rules/observations/which_goes_task_py_marks_nothing_done.py',
               'Which goes the example Episodes mark and which they leave unmarked, why every kind of marked '
               'go must lead to one that counts, and why a go on which credit moves is never marked.'),)}
