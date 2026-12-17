LESSON = {'topic': 'The cost of going on: the one number that sets how long a completion stop lets a run go, set for '
          'each Episode from the smallest step its credit can take or tuned on records of runs',
 'use_when': "choosing continuation_cost or a controller's cost; a run goes on long after its credit stopped "
             'growing, or stops on an early result that later goes would have bettered, and the designer '
             'must decide how much one more go has to promise',
 'files': ('yield_estimator.py', 'credit.py'),
 'with': ('finite_target',),
 'says': 'A completion stop ends a run when even the upper bound of what the next go is expected to add is '
         'at or below the cost of going on. That cost is the one number that decides how long a run goes: '
         'raise it and a run ends sooner once its gains slow; lower it and a run goes on through more goes '
         'that add nothing; at 0 a run stops only at its most, where the forecast is exactly 0. There are no '
         'counts and no cutoffs besides, so a run that stops too soon or too late is a number to set, '
         "together with uncertainty_alpha (the forecast's 1 - uncertainty_alpha band; a smaller alpha widens "
         'it, so a run whose gains have slowed goes on longer). Goes that add nothing before the stop are '
         'the price of learning where to stop. The cost is a setting chosen for each Episode; it trades the '
         'goes spent past the last gain against stopping before a gain still to come, and takes no decision '
         'from the Episode, whose stop is still fitted to its own record.\n'
         '\n'
         'Its units. The ready rules take it as a share of the most: finite_target with target 10 and cost '
         '0.01 asks the next go for up to 0.1 credit. So what a cost buys in goes does not depend on the '
         'size of the most (finite_target at target 1 and at target 10, default cost, both stop after 28 '
         'goes that add nothing). The controllers, and predicted_gain_upper_bound called directly, take it '
         'in credit units.\n'
         '\n'
         "How the library's Episodes set it.\n"
         "- From the smallest step the credit can take. answer_question/find's credit is 1 - 0.5^n over n "
         'papers that show the need, and its 0.02 lies between what a fifth such paper adds (0.031) and what '
         "a sixth adds (0.016), so a run goes on while a fifth may still come. The answer_question root's "
         '0.016 lies just above a fifth point of its answer fully shown and handed in (0.0156) and about one '
         'question answered yes of thirty by its judge (0.5 / 31). The job Episodes and the database search '
         "set the cost to settings['cost'] times the smallest credit unit of the commission (0.5, half a "
         'unit): below the target, which the completion controller requires, and below the credit left '
         'before the target, which is at least one unit, so the Episode never stops while a whole unit is '
         'still forecast and stops once the forecast falls under half a unit. The literature tasks check '
         'when they are configured that the cutoff is below one credit unit. The reading leaves, whose '
         "target is 1.0, take settings['cost'] as it is.\n"
         "- Tuned on records of runs. The answer_question root's 0.016 is also a tuned setting, put where "
         'runs end on the best answer they reach: a smaller cost lets a run go on long after its answer has '
         'stopped getting better, a larger one ends a run on its first answer, before the better one it '
         "would have reached. Trying costs needs no new run: fit's forecast does not depend on "
         'continuation_cost, only its stop does, so one record answers for every cost. The stop is worked '
         'out inside fit, so call fit with the other cost; handing should_stop other settings changes '
         'nothing.\n'
         '- By how many goes may add nothing before a gain. Where most goes only look and only some move '
         'credit, a smaller cost (0.005) lets the run outlast that stretch; where every go can add, a larger '
         'one (0.02) is enough.\n'
         '\n'
         'What a cost buys, on goes of equal length (worked out by running finite_target): from nothing '
         'gained, 0.005 stops after 38 goes that add nothing, 0.01 after 28, 0.02 after 16; after two goes '
         'that added 0.5 and 0.2 of the most, after 17, 15 and 13 more. A cost at or above the distance left '
         'stops a controller before its first unit and a ready rule after its first go; the completion '
         'controller refuses a cost at or above its target. The defaults, 0.01 for finite_target and 0.005 '
         'for bounded_quality, are starting values in SETTINGS, which yield_estimator_settings.json may '
         'replace; whoever designs the Episode sets them for its own credit.',
 'shows': 'from function_library.yield_estimators.stop_rules import bounded_quality, finite_target\n'
          '\n'
          'def go(before, after, seconds=10.0):\n'
          '    return {"credit_before": before, "credit_after": after, "seconds": seconds, "outcome": {}}\n'
          '\n'
          '\n'
          'RULE = bounded_quality(most=1.0)\n'
          'record = [go(0.0, 0.5), go(0.5, 0.7)] + [go(0.7, 0.7)] * 9\n'
          'patient = RULE.fit(record, RULE.SETTINGS)\n'
          'eager_settings = {**RULE.SETTINGS, "continuation_cost": 0.2}\n'
          'eager = RULE.fit(record, eager_settings)\n'
          'assert patient["upper"] == eager["upper"]\n'
          'assert RULE.should_stop(patient, RULE.SETTINGS) is False\n'
          'assert RULE.should_stop(eager, eager_settings) is True\n'
          'assert RULE.should_stop(patient, eager_settings) is False\n'
          '\n'
          '\n'
          'def flat_goes(rule):\n'
          '    goes = []\n'
          '    while not rule.should_stop(rule.fit(goes, rule.SETTINGS), rule.SETTINGS):\n'
          '        goes.append(go(0.0, 0.0))\n'
          '    return len(goes)\n'
          '\n'
          '\n'
          'assert flat_goes(finite_target(target=1.0)) == flat_goes(finite_target(target=10.0)) == 28\n'
          'assert flat_goes(finite_target(target=1.0, continuation_cost=0.02)) == 16\n',
 'runs': 'python',
 'seen_in': (('yield_estimators/stop_rules.py',
              'finite_target and bounded_quality: continuation_cost a share of the most, its defaults in '
              'SETTINGS; _completion_fit works the stop out inside fit'),
             ('yield_estimators/completion.py',
              "predicted_gain_upper_bound: the cost is any number of 0 or more, held against the band's "
              'upper bound'),
             ('yield_estimators/yield_control.py',
              'the controllers take the cost in credit units; the completion controller refuses one at or '
              'above its target'),
             ('episodes/answer_question/find/yield_estimator.py',
              "a cost read off the credit's own steps, with the reason in its comment"),
             ('episodes/answer_question/yield_estimator.py',
              "a cost both read off the credit's steps and tuned on runs, with what a smaller and a larger "
              'one would do'),
             ('episodes/gene_annotation/sequence_homology_evidence/sequence_homology_evidence_bvbrc_blast/yield_estimator.py',
              "half the commission's smallest unit, and why that keeps it below what is left"),
             ('tools/bvbrc_job_child.py', "completion_controller: settings['cost'] times the smallest unit"),
             ('tools/structure_search_child.py', 'the same cost for the structure search'),
             ('episodes/gene_annotation/sequence_homology_evidence/all_vs_all/yield_estimator.py',
              'the same cost where the tries before the commit earn nothing'),
             ('literature/literature_task_credit.py',
              'the cutoff checked against one credit unit when the tasks are configured'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/chunk/yield_estimator.py',
              "a leaf with target 1.0 takes settings['cost'] as it is")),
 'leads_to': (('yield_estimators/lessons/completion/predicted_gain_upper_bound/stopping_toward_a_declared_most.py',
               'The stop this cost is held against, in its two builds, and what each gives back.'),
              ('yield_estimators/lessons/stop_rules/bounded_quality/the_stop_is_decided_inside_fit.py',
               'How a yield_estimator.py that holds a run open for a gain its credit does not show yet wraps '
               "fit, and why should_stop is left as the rule's."),
              ('yield_estimators/lessons/stop_rules/open_search/setting_the_numbers_of_an_open_ended_stop.py',
               'The counterpart for an open search: the starting expectation and the bar, also read off the '
               "credit's smallest step."),
              ('episodes/lessons/answer_question/the_cost_of_one_more_go_and_the_go_a_written_report_waits.py',
               'The root of the example that answers a question, whose cost of 0.016 is read off its '
               "credit's steps and tuned on runs, and the one go a written report holds the stop."))}
