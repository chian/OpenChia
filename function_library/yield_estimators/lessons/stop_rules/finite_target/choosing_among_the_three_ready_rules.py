LESSON = {'topic': 'Choosing which ready stop rule to bind, by what credit.py counts: a finish, a quality with a '
          'declared best, or things found with no known number',
 'use_when': 'deciding how an Episode should stop: whether its credit runs toward a finish, is a quality '
             'with a declared best, or counts things found when nobody knows how many there are',
 'files': ('yield_estimator.py', 'credit.py'),
 'with': ('bounded_quality', 'open_search'),
 'says': 'Pick the ready rule by what credit.py counts, and bind it; a stop rule of your own is not needed: '
         "there are only so many stop rules worth building, and choosing among them is the designer's part. "
         'finite_target is for credit that counts toward a finish: a list of pieces, requirements or files '
         "to get through, or the points an answer must account for (the library's example "
         'answer_question/think, whose credit halves for each point left unaccounted and is 1 when none is). '
         'Work that checks off a list of functionalities and requirements follows a completion curve: it '
         'tries to get to 1, the whole list done, but stops if no progress is made such that further '
         'progress looks unlikely. What the next go is expected to add is limited by what is left and is '
         'exactly 0 at the target, so a finished job stops on the go that finishes it. bounded_quality is '
         'for credit that is the best quality reached so far, with a declared best: an accuracy, a share of '
         "tests passed, 1 - 0.5^n over n papers that show what is needed (the library's example "
         'answer_question/find), how fully an answer handed in is shown and judged (the answer_question '
         'root). open_search is for credit that counts distinct things found when nobody knows how many '
         'there are: findings, leads, new pieces of information: accumulation is for open-ended work, and '
         'completion has its own estimator. What the other choice does, from the code: open_search forecasts '
         '(initial_expectation + gained) / (1 + goes counted), which is never limited by what is left, so on '
         'a list whose every step adds less than score_resolution it stops once the head start has worn off, '
         'however much of the list is still to do (the lines shown). finite_target and bounded_quality need '
         'a most: a count with no known most has none to declare, and a credit above the one declared makes '
         'fit raise ValueError and the run fails there. finite_target and bounded_quality compute the same '
         'thing: given the same numbers they give the same fit and the same stop, both stop on reaching the '
         'most, and both stop short of it once more is unlikely. They differ in the words of their FORMULA '
         'and in the default continuation_cost (0.01 and 0.005). So choose between them by which words say '
         'what the credit is, and set continuation_cost for the Episode either way.',
 'shows': 'from function_library.yield_estimators.stop_rules import bounded_quality, finite_target, '
          'open_search\n'
          '\n'
          'def go(before, after, seconds=10.0):\n'
          '    return {"credit_before": before, "credit_after": after, "seconds": seconds, "outcome": {}}\n'
          '\n'
          '\n'
          'target = finite_target(target=1.0, continuation_cost=0.02)\n'
          'quality = bounded_quality(most=1.0, continuation_cost=0.02)\n'
          'record = [go(0.0, 0.5), go(0.5, 0.7)] + [go(0.7, 0.7)] * 6\n'
          'assert target.fit(record, target.SETTINGS) == quality.fit(record, quality.SETTINGS)\n'
          'done = [go(0.0, 0.6), go(0.6, 1.0)]\n'
          'assert target.should_stop(target.fit(done, target.SETTINGS), target.SETTINGS) is True\n'
          'assert quality.should_stop(quality.fit(done, quality.SETTINGS), quality.SETTINGS) is True\n'
          '\n'
          'search = open_search(initial_expectation=0.5, score_resolution=0.1)\n'
          'steps, credit = [], 0.0\n'
          'while not steps or not search.should_stop(search.fit(steps, search.SETTINGS), search.SETTINGS):\n'
          '    steps.append(go(credit, credit + 0.06))\n'
          '    credit += 0.06\n'
          'assert credit < 0.7\n',
 'runs': 'python',
 'leads_to': (('yield_estimators/lessons/completion/predicted_gain_upper_bound/stopping_toward_a_declared_most.py',
               'How finite_target and bounded_quality fit and stop in full, what fit gives back, and the '
               'controllers they were made from.'),
              ('yield_estimators/lessons/accumulation/accumulation_yield/stopping_an_open_ended_search.py',
               'How open_search forecasts and stops, and the other forms of the open-ended stop.'),
              ('yield_estimators/lessons/stop_rules/bounded_quality/the_cost_of_going_on_and_how_to_set_it.py',
               "How to set continuation_cost for the Episode's own credit, which this lesson says to set "
               'either way.'),
              ('yield_estimators/lessons/stop_rules/credit_past_most/the_declared_most_read_and_tested_before_a_run.py',
               'How to read the target or most off credit.py and test before a run that no credit passes '
               'it.'),
              ('episodes/lessons/gene_annotation/which_stop_rule_fits_which_episode.py',
               'The stops the ready rules do not cover, a forecast of each offered step against its seconds '
               'among them, set beside these by what credit counts and what one go is.'),
              ('episodes/lessons/choose_columns/a_stop_for_a_best_score_that_has_no_most.py',
               'open_search bound to a best answer with no declared most, and how its two numbers are set '
               'there.'))}
