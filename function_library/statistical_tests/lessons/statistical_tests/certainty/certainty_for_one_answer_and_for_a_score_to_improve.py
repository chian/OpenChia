LESSON = {'topic': 'How a credit uses certainty: alone for one answer to get right, times progress for a score to '
          'make better',
 'use_when': 'deciding what a credit or a stop rule counts as established when the task is one answer to get '
             'right, or a score to push from where it stands without work toward a target',
 'files': ('credit.py', 'yield_estimator.py'),
 'says': 'certainty(sheet, scale) says how sure a task score is; it does not say how far the score has gone. '
         'How the two go together depends on the kind of task: the target is set from the task, and the work '
         'is scored by how far it has gone toward that target. For a measure whose target is a right answer, '
         'what is established is the certainty of the answer, since it is just an answer; for a measure with '
         'a value without work and a target, it is how far the value has moved from without work toward the '
         'target times its certainty, so a sure score far from the target and an unsure score near it both '
         'count for little. Certainty alone does not fit the second kind, because a run can be sure of a '
         'score that could still be made better. The scale handed to certainty is that same way, the target '
         'less the value without work, taken by its size, so a measure where lower is better reads the same '
         'as one where higher is; the same range is surer on a long way than on a short one. A reader of '
         'reports gives a scale of 1 to a measure that does not name both a value without work and a target. '
         'These lines run as written:',
 'shows': 'from function_library.statistical_tests.statistical_tests import certainty, scores_over_splits\n'
          '\n'
          'sheet = scores_over_splits([0.29, 0.31, 0.30, 0.28, 0.32])  # error on held-out cases, lower is '
          'better\n'
          'without_work, target = 0.5, 0.1\n'
          'sure = certainty(sheet, target - without_work)["certainty"]\n'
          'progress = (without_work - sheet["value"]) / (without_work - target)\n'
          'established = progress * sure  # a score to make better: progress times certainty\n'
          'assert abs(progress - 0.5) < 1e-9 and 0.9 < sure < 0.91 and established < progress\n'
          'assert certainty(sheet, 0.05)["certainty"] < sure  # the same range on a shorter way is less '
          'sure\n',
 'runs': 'python',
 'leads_to': (('statistical_tests/lessons/statistical_tests/certainty/how_sure_a_sheet_is.py',
               'how certainty reads a sheet of any test, and why the same number means the same whatever '
               'test gave it'),
              ('judging/lessons/judging/certainty_of_judging/one_certainty_read_as_every_test_reads_it.py',
               'progress times certainty applied to a measure held for a hidden judge, with the stand-in '
               "judge's certainty on each reading"),
              ('yield_estimators/lessons/stop_rules/finite_target/choosing_among_the_three_ready_rules.py',
               'the stop rule that reads the credit: which ready rule to bind when the credit runs toward a '
               'finish or is a quality with a declared best'))}
