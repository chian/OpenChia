LESSON = {'topic': 'Adding to a completion rule in yield_estimator.py: its stop is decided inside fit, so a file that '
          "holds a run open changes fit's result",
 'use_when': 'the credit counts only what is handed in or graded, so a run can hold a gain its credit does '
             'not show yet, and the ready rule alone would stop it as one with no hope of improving',
 'files': ('yield_estimator.py',),
 'with': ('finite_target', 'StopRule'),
 'says': 'In finite_target and bounded_quality the stop is worked out inside fit, from the settings fit is '
         'given, and put in its result under "stop"; should_stop only returns that. So a yield_estimator.py '
         "that adds to a completion rule wraps fit: it calls the rule's fit, then raises expected_next_gain "
         'or upper and sets "stop" in what it returns, and binds should_stop = RULE.should_stop unchanged. '
         'Handing should_stop other settings changes nothing. Extra numbers of the addition go in SETTINGS '
         "beside the rule's, so they can be tuned like the rest. The library's answer_question root is the "
         'example, and its file says why: its credit counts only what is handed in, so a run can hold '
         'findings and a written report its credit does not count yet, and "the ready rule, which sees only '
         'credit, would read such a run as one with no hope of improving; but what is held is a gain still '
         'to make." After the rule\'s fit it works out by code, from the record\'s outcomes, what handing '
         "in, judging and writing up what is held would add, keeps the rule's stop only when what is held, "
         'what judging could add and what a retried hand-in would add are each at or below the cost and what '
         'handing in the report as written would add is at or below a billionth of the most (it is one '
         'hand-in away), and discounts them by stuck_discount (0.5) for each go in a row that leaves them '
         'where they stood, so a held gain that no step brings about stops holding the run and the run ends '
         'by its rule. A forecast that is not fitted is left as it is: the addition changes nothing until '
         "the rule's fit is fitted.",
 'shows': 'from function_library.yield_estimators.stop_rules import bounded_quality\n'
          '\n'
          'RULE = bounded_quality(most=1.0, continuation_cost=0.02)\n'
          'SETTINGS = {**RULE.SETTINGS, "held": 0.3}\n'
          'should_stop = RULE.should_stop\n'
          '\n'
          '\n'
          'def fit(record, settings):\n'
          '    result = RULE.fit(record, settings)\n'
          '    if result["fitted"]:\n'
          '        result["upper"] = max(result["upper"], settings["held"])\n'
          '        result["stop"] = result["stop"] and settings["held"] <= settings["continuation_cost"] * '
          'settings["most"]\n'
          '    return result\n'
          '\n'
          '\n'
          'record = [{"credit_before": 0.0, "credit_after": 0.6, "seconds": 10.0, "outcome": {}}] + [\n'
          '    {"credit_before": 0.6, "credit_after": 0.6, "seconds": 10.0, "outcome": {}}] * 30\n'
          'assert RULE.should_stop(RULE.fit(record, RULE.SETTINGS), RULE.SETTINGS) is True\n'
          'assert should_stop(fit(record, SETTINGS), SETTINGS) is False\n'
          'assert should_stop(fit(record, {**SETTINGS, "held": 0.0}), SETTINGS) is True\n',
 'runs': 'python',
 'leads_to': (('episodes/lessons/answer_question/the_cost_of_one_more_go_and_the_go_a_written_report_waits.py',
               "The root's file as it stands: u, the most handing in the report as written could add, holds "
               'the stop for the one go until code hands it in.'),
              ('episodes/lessons/answer_question/grading_and_handing_in_done_by_code.py',
               'Why handing in and grading are done by code on the next go, so a gain the run holds outside '
               'credit lasts only one go.'),
              ('yield_estimators/lessons/stop_rules/bound_rule/what_a_check_reads_of_a_stop_rule_file.py',
               "What a check of the folder reads of such a file: the ready rule with the call's numbers, "
               "without the folder's own fit."),
              ('yield_estimators/lessons/stop_rules/bounded_quality/the_cost_of_going_on_and_how_to_set_it.py',
               'How to set the cost the held gain is compared with, and what each cost buys in goes that add '
               'nothing.'))}
