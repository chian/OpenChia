LESSON = {'topic': 'Stopping an Episode that improves one answer whose score has no most: the open-ended rule, set in '
          'units of the smallest improvement worth a go',
 'use_when': 'deciding when to stop improving one answer whose score has no upper limit: credit follows the '
             'best answer so far, the score can keep going up, and no target or most can be declared',
 'files': ('yield_estimator.py', 'credit.py'),
 'says': 'Bind open_search when the credit is a best answer whose score has no most. The ready rule for a '
         'quality reached so far needs a declared most, and a credit that passes the one declared makes it '
         'fail. open_search needs none: it expects of the next go (initial_expectation + gained) / (1 + '
         'goes) and stops when that is below score_resolution. Every go counts as one, however long it took, '
         'unless the rule is given the time limit of the task; a go marked nothing_done is left out. Set '
         'both numbers in the units of the credit, which here is 0.25 for each point of score. '
         'score_resolution is the smallest improvement worth one more go: here 0.25, what one more cell adds '
         'with one fact and every check shown, in a column whose grouping counts in full and a table with '
         'every cell filled. initial_expectation is how much is hoped for before any go is seen: here 2.5, '
         'ten of those, so that the goes a first answer takes do not end the run: nine that add nothing '
         'pass, and the tenth ends it. What follows from the formula: a run lasts about (initial_expectation '
         '+ gained) / score_resolution goes, so every 0.25 gained buys one more go, whenever it came, and a '
         'large rise buys many. Gained 10, a run goes on to its fiftieth go even if nothing more comes, '
         'which leaves room to look for better parts and is also what the run costs. Set the two numbers '
         'with that length in mind. When the score has a most, declare it and use bounded_quality or '
         'finite_target, which also see how much is left.',
 'shows': 'from function_library.yield_estimators.stop_rules import open_search\n'
          '\n'
          'rule = open_search(initial_expectation=2.5, score_resolution=0.25)\n'
          'steps, credit = [], 0.0\n'
          'while not steps or not rule.should_stop(rule.fit(steps, rule.SETTINGS), rule.SETTINGS):\n'
          '    gain = 5.0 if len(steps) in (3, 4) else 0.0\n'
          '    steps.append({"credit_before": credit, "credit_after": credit + gain, "seconds": 10.0, '
          '"outcome": {}})\n'
          '    credit += gain\n'
          'assert len(steps) == (2.5 + 10.0) / 0.25 == 50\n',
 'runs': 'python',
 'seen_in': (('episodes/choose_columns/yield_estimator.py',
              'the two settings and what each is in units of the credit'),
             ('episodes/choose_columns/credit.py', 'the task part, which has no most'),
             ('yield_estimators/stop_rules.py', 'open_search, and the rules that need a most')),
 'leads_to': (('yield_estimators/lessons/stop_rules/finite_target/choosing_among_the_three_ready_rules.py',
               'All three ready rules side by side, by what the credit counts.'),
              ('episodes/lessons/gene_annotation/which_stop_rule_fits_which_episode.py',
               'Stops for Episodes whose goes cost very different amounts of time.'))}
