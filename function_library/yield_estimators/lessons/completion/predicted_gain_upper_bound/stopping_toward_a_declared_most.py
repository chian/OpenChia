LESSON = {'topic': 'Stopping toward a declared most: stop on the go that reaches it, or earlier once even the upper '
          'bound of what the next go may add is at or below the cost of going on; the ready rules and the '
          'controllers that do it',
 'use_when': "an Episode's credit runs toward a most its definition declares (a list to finish, a target to "
             'reach, a quality of at most 1) and its yield_estimator.py must say when to stop; or reading '
             'why such an Episode stopped or went on',
 'files': ('yield_estimator.py', 'credit.py'),
 'with': ('ContinuationDecision',),
 'says': 'When the credit runs toward a most that its definition declares, the Episode stops on the go that '
         'reaches the most, and earlier once even the upper bound of what the next go is expected to add is '
         'at or below the cost of going on. The forecast of the next go is limited by what is left below the '
         'most and is exactly 0 there, so reaching the most stops a run at any cost, with no goes after it; '
         'short of the most, goes that add nothing pull the forecast down until its upper bound meets the '
         'cost, so a job that failed or a text that does not hold what was asked ends by the same rule. '
         'Those goes are how the estimate learns where to stop, not a fault. The test reads the upper bound, '
         'so a run stops only when even the favourable end of the forecast is not worth a go. A forecast '
         'that cannot be made is a coded band, never a zero, and by itself never stops a run (a controller '
         "given a ledger share then decides on the earlier runs' record alone). A credit that falls is taken "
         'as the signed change it is, which reopens the distance left, so a drop does not stop a run. A '
         'credit below 0 or above the declared most is refused with ValueError and the run fails there: '
         "either credit.py or the declared most is wrong, so the most is read off credit.py, in the credit's "
         'own units.\n'
         '\n'
         'The test itself is predicted_gain_upper_bound(band, cost): it gives a ContinuationDecision whose '
         'stop is true only when the band is known and its upper bound is at or below the cost; '
         'projected_gain is the band judged and continuation_cost the cost it was held against, and '
         'as_record() adds a decision_basis naming the rule, so a yield_estimator.py keeps the whole '
         'decision as the evidence of why a run ended or went on. The same code stands in completion.py and '
         "in yield_control.py. The accumulation controller's decision writes its stop statistic and its "
         "threshold under the same two names, so one table reads every controller's record, and a subclass "
         'may add to the record (the list-bound controller of the literature leaves adds the items left and '
         'what stopped it).\n'
         '\n'
         'Two builds of this stop are in the library, and a designer takes the one that fits the folder '
         'being written.\n'
         '- The ready rules, finite_target(target, continuation_cost=0.01, uncertainty_alpha=0.05, '
         'time_limit_seconds=None) and bounded_quality(most, continuation_cost=0.005, '
         'uncertainty_alpha=0.05, time_limit_seconds=None), for a yield_estimator.py that gives FORMULA, '
         'SETTINGS, fit and should_stop. Each gives back a StopRule, those four under those names, and the '
         'whole file binds them (the lines of answer_question/think). fit reads the whole record each time, '
         "each go's credit_before and credit_after, and the seconds the runner writes there only when "
         'time_limit_seconds is set, and keeps nothing between calls, so the same record gives the same '
         'answer. The stop is worked out inside fit and should_stop only returns it. fit gives fitted, '
         'expected_next_gain and upper (in credit), left, observations, marks, typical_go_seconds, '
         'why_not_known and stop. The cost is a share of the most. A go whose outcome says nothing_done is '
         'left out of everything. Real time is read only when time_limit_seconds is set, that is when the '
         'task names a time limit: then each go counts for its real seconds, read in the mean span of a go; '
         'with None, the default, every go counts as one go. With no observed go the rule is not fitted and '
         'does not stop, so the first go is always made. A credit outside the most by no more than a '
         'billionth of it is read as the edge it was meant to reach. The most is a fixed setting of the '
         'file. The two rules compute the same fit and stop; they differ in the words of FORMULA and the '
         'default cost, and bounded_quality also stops at its most when a run does reach it.\n'
         '- The controllers, CompletionYieldController(epoch, initial_credit, cost, target, settings) and '
         'BoundedQualityYieldController(epoch, initial_credit, cost, maximum_credit, settings), for a '
         'yield_estimator.py that gives yield_controller(initial_credit, settings, parent_input), which the '
         'runner hands one unit at a time. They are what the ready rules were made from, adjusted in these '
         "ways. They keep state: observe(unit_label, {'credit', 'estimation_context'}) takes the cumulative "
         'credit after each unit and returns a YieldStep (unit_label, credit, marginal_credit, estimate, '
         "decision, is_root, requests_transition, which these two never set; its stop is the decision's), "
         'and state() returns a YieldState (epoch, initial_credit, current_credit, history, estimate, '
         'decision) that can be asked between units. The cost is in credit units. Time is the progress '
         "receipt the runner puts in each unit's estimation_context, read in the span to the first receipt; "
         'a unit without a receipt leaves the forecast unknown, which, with no ledger share, never stops the '
         'Episode short of its most. Before any unit the forecast is the prior alone cut to the distance '
         'left, so a controller says stop before its first unit when the distance left is at or below the '
         'cost, and an Episode commissioned at its target ends at once. There is no rounding allowance: a '
         'credit a float step past the target raises. The completion controller refuses a cost at or above '
         'its target; the bounded-quality controller takes one and stops at once. transitioned(epoch) starts '
         'a new epoch from the current credit with the same cost, most, settings and ledger and an empty '
         'history. Given a ledger share, the decision also weighs earlier runs. They are opened directly or '
         "through open_yield_controller('completion' or 'bounded_quality', ...). Take the controller where "
         'the most is known only when the Episode starts, from its commission: the job Episodes and the '
         'database search take the target from parent_input, the sum of the units still obtainable under the '
         'commission, and the reading leaves take 1.0, the share of the asked fields stated. None of the '
         "library's example Episodes binds the bounded-quality controller; answer_question/find shows a "
         'quality credit stopped by the ready rule bounded_quality.\n'
         "- A yield_estimator.py of one's own over another forecast band calls predicted_gain_upper_bound "
         "itself and keeps the decision's record.",
 'shows': 'from function_library.yield_estimators.completion import NumericBand, predicted_gain_upper_bound\n'
          'from function_library.yield_estimators.stop_rules import finite_target\n'
          'from function_library.yield_estimators.yield_control import PROGRESS_TIME_VERSION, '
          'CompletionYieldController\n'
          '\n'
          '# The one test every build ends with: stop only on a known band whose upper bound is at or below '
          'the cost.\n'
          'assert predicted_gain_upper_bound(NumericBand.exact(0.0), 0.0).stop is True\n'
          'assert predicted_gain_upper_bound(NumericBand.coded(-1), 10.0).stop is False\n'
          'assert predicted_gain_upper_bound(NumericBand.exact(0.2), 0.25).as_record()["continuation_cost"] '
          '== 0.25\n'
          '\n'
          '# The ready rule: the whole record each time, the cost a share of the most.\n'
          'RULE = finite_target(target=4.0, continuation_cost=0.125)\n'
          'FORMULA, SETTINGS, fit, should_stop = RULE.FORMULA, RULE.SETTINGS, RULE.fit, RULE.should_stop\n'
          '\n'
          'def go(before, after, seconds=60.0):\n'
          '    return {"credit_before": before, "credit_after": after, "seconds": seconds, "outcome": {}}\n'
          '\n'
          'finishing = [go(0, 1), go(1, 2), go(2, 3), go(3, 4)]\n'
          'assert [should_stop(fit(finishing[:n], SETTINGS), SETTINGS) for n in (1, 2, 3, 4)] == [False, '
          'False, False, True]\n'
          'stalled = [go(0, 1), go(1, 2)]\n'
          'while not should_stop(fit(stalled, SETTINGS), SETTINGS):\n'
          '    stalled.append(go(2, 2))\n'
          'assert 2 < len(stalled) < 22\n'
          'assert should_stop(fit([], SETTINGS), SETTINGS) is False\n'
          'assert should_stop(fit([go(3.6, 3.6)], SETTINGS), SETTINGS) is True\n'
          '\n'
          '# The controller: one unit at a time, the cost in credit units, a receipt of real time with each '
          'unit.\n'
          'def receipt(place, length=60.0):\n'
          '    first, end = round(length * 1e9), round(length * place * 1e9)\n'
          '    return {"progress_time": {"version": PROGRESS_TIME_VERSION, "status": "available", '
          '"point_kind": "progress_receipt",\n'
          '                              "run_id": "r", "episode_id": "e", "boot_id": "b", '
          '"origin_monotonic_ns": 0,\n'
          '                              "observed_monotonic_ns": end, "reference_observation_monotonic_ns": '
          'first,\n'
          '                              "reference_elapsed_seconds": first / 1e9, "elapsed_seconds": end / '
          '1e9}}\n'
          '\n'
          'job = CompletionYieldController("job", 0.0, 0.5, 4.0)\n'
          'steps = [job.observe(str(n), {"credit": float(n), "estimation_context": receipt(n)}) for n in (1, '
          '2, 3, 4)]\n'
          'assert [step.stop for step in steps] == [False, False, False, True]\n'
          'assert CompletionYieldController("job", 3.6, 0.5, 4.0).state().stop is True\n',
 'runs': 'python',
 'seen_in': (('yield_estimators/completion.py',
              'predicted_gain_upper_bound and ContinuationDecision: the whole test and the record it leaves; '
              'estimate_bounded_credit_yield cuts the band to what is left, exactly 0 at the most, and '
              'refuses a credit outside 0 to the most'),
             ('yield_estimators/yield_control.py',
              'the same test and record again; CompletionYieldController and BoundedQualityYieldController '
              "keep state, take the cost in credit units and the receipt's time; YieldStep and YieldState "
              'are what observe and state return; the completion controller refuses a cost at or above its '
              'target; _weighted_decision is the one place the ledger enters; AccumulationDecision writes '
              'the same record names'),
             ('yield_estimators/stop_rules.py',
              'StopRule, finite_target and bounded_quality: one _completion_fit for both, the most as a '
              'share, the stop set inside fit, nothing kept between calls, ROUNDING read as the edge'),
             ('episodes/answer_question/think/yield_estimator.py',
              'the whole file of a ready rule: four lines binding finite_target'),
             ('episodes/answer_question/find/yield_estimator.py',
              'bounded_quality bound for a quality credit that never reaches its most'),
             ('episodes/gene_annotation/sequence_homology_evidence/sequence_homology_evidence_bvbrc_blast/yield_estimator.py',
              "a completion controller to the commission's target, read from parent_input: it stops the "
              'moment the last unit is earned and winds down by units that earn nothing when the search '
              'failed'),
             ('tools/bvbrc_job_child.py', 'completion_controller: the controller the job Episodes share'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/chunk/yield_estimator.py',
              'a reading leaf with target 1.0 through the list-bound subclass'),
             ('literature/literature_leaf_list_stop.py',
              'a subclass that keeps the completion stop as it is and adds one condition; ListStopDecision '
              'adds to the record'),
             ('configuration/yield_declarations.py',
              "open_yield_controller('completion' or 'bounded_quality'): each takes only its own most")),
 'leads_to': (('yield_estimators/lessons/stop_rules/bounded_quality/the_cost_of_going_on_and_how_to_set_it.py',
               'How to set the cost of going on, the one number that sets how long such a run goes, with '
               'what each cost buys in goes that add nothing.'),
              ('yield_estimators/lessons/stop_rules/bounded_quality/the_stop_is_decided_inside_fit.py',
               'How a yield_estimator.py adds to a ready rule by wrapping fit, since the stop is decided '
               'there and should_stop only returns it.'),
              ('yield_estimators/lessons/stop_rules/credit_past_most/the_declared_most_read_and_tested_before_a_run.py',
               'Where the most comes from in credit.py, how declared_most reads it, and the test of a '
               "folder's scripted goes against it before any run."),
              ('yield_estimators/lessons/completion/estimate_bounded_credit_yield/the_real_time_completion_forecast.py',
               'How the forecast whose band this stop reads is fitted against real time, and what of it a '
               'designer tunes.'),
              ('yield_estimators/lessons/yield_control/weighted_estimate/weighing_the_ledger_of_earlier_runs_into_this_runs_forecast.py',
               "What changes in the controllers' decision when a ledger share is named: the ledger's past "
               'rises weighed in, capped at what is still obtainable.'),
              ('literature/lessons/literature_leaf_list_stop/ListBoundCompletionYieldController/a_completion_stop_with_one_more_condition_the_list_the_episode_keeps_is_empty.py',
               'How to add one stopping condition, an empty input list, to the completion controller without '
               'touching its rule, and what its record then says ended the run.'))}
