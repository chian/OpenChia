LESSON = {'topic': 'Stopping an open-ended search: forecast what one more go adds from what the goes so far brought, '
          'and stop when that falls below the smallest gain worth a go; the plain formula, the ready rule '
          'that counts goes by their time when the task has a time limit, the form that weighs what is still '
          'on offer, and the controller that waits for a streak of flat goes and ends when its list is used '
          'up',
 'use_when': 'an Episode keeps finding or improving with no known end (things found when nobody knows how '
             'many there are, sources, leads, informative checks, a result made better until it cannot get '
             'better), and its stop must say when more goes are no longer expected to pay; or choosing how '
             'such a stop should count goes, weigh what is left, wait for certainty, or end when the list it '
             'works through is used up',
 'files': ('yield_estimator.py', 'credit.py'),
 'says': 'Where nobody knows beforehand how much credit there is to earn, a stop cannot measure the distance '
         'left. It forecasts what the next go will add from what the goes so far have brought, starting from '
         'a stated expectation that stands for one go, and ends the run when the forecast falls below the '
         'smallest gain worth one more go. Every go that adds nothing pulls the forecast down; every gain '
         'lifts it and puts the stop off. So the stop says that more goes are not expected to pay, by the '
         'record so far; it is not a finding that nothing is left. The plain form is accumulation_yield: '
         'with goes of equal length the forecast is (initial_expectation + credit gained) / (goes + 1), the '
         '+ 1 being the stated start, one number with no certainty band. Its AccumulationYieldReport '
         '(frozen; an Episode reads it and never builds one) says should_yield and why: outcome "continue"; '
         '"saturated" once at least one go has been made and the forecast is below score_resolution, '
         'strictly; "complete" when nothing is left to earn (below). Beside them stand score, observations, '
         'gained, exposure, yield_rate, yield_expectation, stop_below (the same as score_resolution), '
         'initial_expectation, max_score and outstanding, and as_record() gives them all as a dict marked '
         '"estimator": "accumulation_yield", so that a yield_estimator.py can keep them whole as the '
         'evidence of its stop.\n'
         '\n'
         'What every form shares, from the code. None takes a cost of going on: the bar is the smallest '
         "credit that counts, in the credit's own units, not a price of a go. The formula forms assume "
         'nothing about what a go will bring beyond the stated start, so a strong prior can only go in as '
         'that start; the controller has no stated start and can lean on the ledger of earlier runs instead. '
         'Each reads only credit that is newly held: accumulation_yield refuses a score_history that falls '
         '(ValueError) and the controller refuses a unit whose credit fell (ValueError '
         "'accumulation_credit_cannot_fall'), while open_search holds a fall at the best held so far. So "
         'credit.py counts what the Episode newly holds, or the record is passed through accumulation_curve '
         'first. None stops before evidence: accumulation_yield and open_search from the first go, the '
         "controller's forecast only after its window (its list can end it sooner).\n"
         '\n'
         'The variations, and when a designer wants each.\n'
         '- open_search (stop_rules), the ready rule to bind in a yield_estimator.py that gives FORMULA, '
         'SETTINGS, fit and should_stop. It is the plain formula. With time_limit_seconds None, its default, '
         'the seconds of a go are not read, every go counts as one go, and it is accumulation_yield exactly. '
         'Only when it is given time_limit_seconds, which is when the task names a time limit, is each go '
         "counted for its real time over the typical go's (the median seconds), so that a long go that adds "
         "nothing weighs as the typical goes its time would have held; the limit's amount enters no forecast "
         'and ends nothing. It leaves out a go whose outcome says nothing_done, holds a fall at its best '
         '(accumulation_curve) so credit earned back is no new gain and its goes still count, gives one '
         'number with no certainty band (upper is expected_next_gain), and is fitted from the first observed '
         'go (with none, fit says fitted False and gives no forecast). It has no most: nothing is refused '
         'for being too high, and no end comes from reaching a finish or from nothing being left; only the '
         'forecast stops it. Its fit carries expected_next_gain, upper, gained, typical_go_seconds, '
         'goes_counted and observations; it has no outcome word: should_stop is true or false. Want it for '
         'any open search whose folder keeps that form, and give it time_limit_seconds when the task names a '
         'time limit, so that a run with time to spend weighs what each go cost of it.\n'
         '- accumulation_yield with outstanding_history: when what is still on offer is known at the start '
         'and after each go (the values a goal declared it needs found and not yet found, the steps not yet '
         'made, weighed as the credit weighs them), each go is taken to find each outstanding credit at one '
         'rate, fitted to the record: exposure = on offer at the start + on offer before each go, yield_rate '
         '= (initial_expectation + gained) / exposure, forecast = on offer now x yield_rate (before any go, '
         'initial_expectation itself). The forecast then shrinks both with dry goes and with what is left, '
         'so the next go is expected to find a share of what remains rather than a flat amount. It is '
         '"complete" at once, go or no go, when less than score_resolution is on offer (not nothing: 0.4 on '
         'offer under a bar of 0.5 is complete), when the exposure is 0, or when the score reached '
         'max_score; and it can be "saturated" with much still on offer, since it is the fitted rate times '
         'what is left that fell under the bar. Early goes that added nothing sink that rate for good, so '
         'the forecast can fall under the bar while a little is left. Want it when the goal names what it '
         'needs and a find uses some of it up. max_score alone also ends the plain form "complete" at the '
         'ceiling, and stands in for initial_expectation when that is not given.\n'
         '- AccumulationYieldController (yield_control), the stop of the gene annotation examples, built in '
         "yield_estimator.py's yield_controller(initial_credit, settings, parent_input) and handed the "
         "Episode's cumulative credit after each unit. It differs in five ways. (1) Its forecast is an "
         "incidence fit: the unit's rise of credit is read as the number of new distinct results it found, "
         "the rate of new results is fitted to fall with the unit's rank (not its time: no seconds are "
         "read), over the whole history, giving the next unit's discoveries, those still to find and the "
         "expected total, each with a band at the control's alpha. (2) What it compares with its bar is the "
         'expected rise of progress, found over expected total, from one more unit '
         "(expected_next_volume_credit), and it compares the band's upper bound, so a forecast still "
         'uncertain keeps the search going; a unit is flat when that upper bound is at or below gamma. What '
         'a unit did add (assign_volume_credit, an AccumulationVolumeCredit) is measured on the expected '
         'total as it stood before the unit, so a unit that both finds results and raises the expected total '
         'is not scored against its own new total. (3) It stops after streak_length flat units in a row, '
         'judges none before window_size units attempted and subsample_size observed, and resets the streak '
         'on a unit whose forecast is unknown or above the bar. (4) Its bar gamma is fixed (FIXED_CONTROL, '
         '0.06) or adaptive (ADAPTIVE_CONTROL): after every unit, the larger of what one more result would '
         'add (one_result_resolution) and a tenth of the median of what productive units realized over the '
         'last window_size units, the last such median carried when the window holds none; while neither '
         'exists the bar is not ready, no verdict is given and the streak is kept (AccumulationThreshold '
         'records it). The fixed bar is the one the code carries for a fine grain of unit (a probe of one '
         'chunk), the adaptive bar for coarser ones (a page, a report, a table of sources): want the '
         'adaptive bar when what a unit is worth differs by grain and is not known ahead, since it follows '
         "the search's own grain. (5) It also ends when the list it works through is used up: given items, "
         'the number on the list at the start, each unit uses one; when the list is not known at the start '
         'or a unit does not use exactly one, the Episode instead reports the number left after each unit '
         "from yield_estimator.py's items_remaining(summary), None while the list is not settled (a search "
         'still to run, an assessment still owed), which stops nothing, and 0, which stops. Both ways at '
         "once raise, and a unit after the list is empty raises. The examples' web search counts the hits "
         'not yet picked and the page the candidates no leaf has used, each None while its list is still '
         'being made. Want this end whenever the Episode works through a list: a search whose results are '
         'used up, a page with nothing left to hand out, is over whatever the forecast says.\n'
         '\n'
         'Reading the controller. Its AccumulationDecision holds stop, outcome, flat_streak, gamma, the '
         'statistic\'s band, the threshold update, items, items_remaining and stopped_by ("estimator", '
         '"items" or both). Its outcomes: awaiting_eligible_observation before any unit; '
         'threshold_insufficient while the bar is not ready (streak kept); insufficient while the statistic '
         'is unknown and continuing when it is above the bar (both reset the streak); flat_progressing '
         "inside a streak; at the stop local_convergence when the fit's remaining results have an upper "
         'bound at or below rho, else local_saturation (root_incomplete and whole_convergence for a root '
         'unit). rho only labels; it never changes whether the run stops. Its record uses projected_gain for '
         "the statistic's band and continuation_cost for gamma, the names the other controllers' records "
         "use. AccumulationEstimate carries the incidence, the last unit's volume credit (None before any) "
         'and the statistic; accumulation_provenance() writes beside every estimate what the observation '
         "means: a unit's marginal credit read as new distinct results, the observed total the sum since the "
         'controller was built, the fit by rank, every unit observed (it has no mark for a go that could not '
         'try), the stop a flat streak or no item left.',
 'seen_in': (('yield_estimators/accumulation.py',
              'accumulation_yield, the plain formula and its form with outstanding_history; '
              'AccumulationYieldReport and its outcomes; the module docstring states both fitted curves'),
             ('yield_estimators/stop_rules.py',
              'open_search and OPEN_SEARCH_FORMULA: the same formula with each go counted as one go, or by '
              "its seconds over the typical go's only when time_limit_seconds is set (_as_timed, spans), "
              'nothing_done goes left out, a fall held at its best, no band and no outcome word'),
             ('yield_estimators/yield_control.py',
              'the section comment above ACCUMULATION_ESTIMATOR_VERSION and '
              'AccumulationYieldController.observe: the incidence fit by rank, the progress statistic and '
              'its upper bound, the flat streak, the fixed or adaptive bar, the end by items; '
              'AccumulationDecision, AccumulationEstimate, AccumulationVolumeCredit, AccumulationThreshold '
              'and accumulation_provenance are its records'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/yield_estimator.py',
              'the controller with ADAPTIVE_CONTROL and an items_remaining that counts the hits not yet '
              'picked, None while the list is being made'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/yield_estimator.py',
              'the controller with ADAPTIVE_CONTROL and an items_remaining that counts the candidates no '
              'leaf has used'),
             ('episodes/gene_annotation/experimental_activity_evidence/yield_estimator.py',
              'the controller with no list (items=None) and its own shorter control'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/yield_estimator.py',
              'the controller with no list and its own shorter control'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/yield_estimator.py',
              'the controller with no list and its own shorter control')),
 'leads_to': (('yield_estimators/lessons/stop_rules/open_search/setting_the_numbers_of_an_open_ended_stop.py',
               "How to set the starting expectation and the bar from the credit's smallest step, and the "
               "controller's window, streak and bar, with how many goes that add nothing each allows."),
              ('yield_estimators/lessons/stop_rules/finite_target/choosing_among_the_three_ready_rules.py',
               'How to tell from what credit.py counts whether this stop is the right one, or finite_target '
               'or bounded_quality for credit toward a known most.'),
              ('yield_estimators/lessons/stop_rules/observations/which_goes_task_py_marks_nothing_done.py',
               'Which goes task.py marks nothing_done so that the forecast leaves them out, and why a go '
               'that tried and earned nothing must stay in.'),
              ('yield_estimators/lessons/completion/estimate_score_yield/a_fall_read_as_a_correction_or_held_at_the_best.py',
               'How to decide whether a fall of credit is a correction or a worse attempt, and why a worse '
               'attempt reaches this formula only as the best held so far.'),
              ('yield_estimators/lessons/yield_control/weighted_estimate/weighing_the_ledger_of_earlier_runs_into_this_runs_forecast.py',
               "How the ledger of earlier runs is weighed into the controller's next discoveries, and why in "
               'an accumulation it changes the stop only once the fit has numbers.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/stop_after_a_flat_streak_or_when_no_part_is_left.py',
               'The controller bound in an Episode that reads a document in parts: a credit built never to '
               'fall, the shared adaptive control, and the count of parts left that stops it at 0.')),
 'shows': 'from function_library.yield_estimators.accumulation import accumulation_yield\n'
          'from function_library.yield_estimators.stop_rules import open_search\n'
          'from function_library.yield_estimators.yield_control import ADAPTIVE_CONTROL, '
          'AccumulationYieldController\n'
          '\n'
          '# The plain form: (1 + 0) / (2 + 1) = 1/3 is below 0.4 after two dry goes.\n'
          'report = accumulation_yield([0.0, 0.0, 0.0], initial_expectation=1.0, score_resolution=0.4)\n'
          'assert report.outcome == "saturated" and report.as_record()["estimator"] == "accumulation_yield"\n'
          '# With what is on offer: two still on offer, and yet saturated; under the bar on offer is '
          'complete.\n'
          'left = accumulation_yield([0.0, 1.0, 1.0, 1.0], initial_expectation=1.0, score_resolution=0.5, '
          'outstanding_history=[3.0, 2.0, 2.0, 2.0])\n'
          'assert left.outcome == "saturated" and left.outstanding == 2.0\n'
          'assert accumulation_yield([0.0, 1.0, 2.6], initial_expectation=1.0, score_resolution=0.5, '
          'outstanding_history=[3.0, 2.0, 0.4]).outcome == "complete"\n'
          '\n'
          '# open_search: four dry goes leave 1/5, not below 0.2. With no time limit a go of 30 s is one '
          'go;\n'
          "# given the task's time limit, three of 10 s and one of 30 s count as six goes and stop it.\n"
          'def go(seconds):\n'
          '    return {"credit_before": 0.0, "credit_after": 0.0, "seconds": seconds, "outcome": {}}\n'
          'goes = [go(10.0)] * 3 + [go(30.0)]\n'
          'RULE = open_search(initial_expectation=1.0, score_resolution=0.2)\n'
          'assert RULE.should_stop(RULE.fit(goes, RULE.SETTINGS), RULE.SETTINGS) is False\n'
          'TIMED = open_search(initial_expectation=1.0, score_resolution=0.2, time_limit_seconds=3600.0)\n'
          'assert TIMED.should_stop(TIMED.fit([go(10.0)] * 4, TIMED.SETTINGS), TIMED.SETTINGS) is False\n'
          'assert TIMED.should_stop(TIMED.fit(goes, TIMED.SETTINGS), TIMED.SETTINGS) is True\n'
          '\n'
          '# The controller: a flat streak after its window, an end by its list, and a fall refused.\n'
          "controller, credit = AccumulationYieldController('search', 0.0, ADAPTIVE_CONTROL), 0.0\n"
          'for count, gain in enumerate([1, 1, 1, 0, 1] + [0] * 10, start=1):\n'
          '    credit += gain\n'
          "    step = controller.observe(str(count), {'credit': credit})\n"
          '    if step.stop:\n'
          '        break\n'
          "assert count == 11 and step.decision.outcome == 'local_saturation' and step.decision.stopped_by "
          "== ('estimator',)\n"
          "listed = AccumulationYieldController('hits', 0.0, ADAPTIVE_CONTROL)\n"
          "assert not listed.observe('a', {'credit': 1.0, 'estimation_context': {'items_remaining': "
          'None}}).stop\n'
          "assert listed.observe('b', {'credit': 1.0, 'estimation_context': {'items_remaining': "
          "0}}).decision.stopped_by == ('items',)\n"
          'try:\n'
          "    controller.observe('fall', {'credit': credit - 1})\n"
          "    raise AssertionError('a fall is refused')\n"
          'except ValueError as error:\n'
          "    assert 'accumulation_credit_cannot_fall' in str(error)\n",
 'runs': 'python'}
