LESSON = {'topic': 'A stop for a quality with a declared best: how small a gain is worth one more go, and the one go '
          'a written report waits to be handed in',
 'use_when': "choosing the stop rule's cost for a run that hands in several answers; a stop rule for credit "
             'that counts an answer only once it is handed in',
 'files': ('yield_estimator.py',),
 'says': "The rule is the library's bounded_quality with most 1.0: the credit has a declared best that a run "
         'may never reach. Its continuation_cost, 0.016 of the most, is the smallest gain worth one more go: '
         "the run ends when even the top of the forecast band for the next go's gain is at or below it. It "
         'is a setting tuned for the case. A smaller cost lets a run go on long after its answer has stopped '
         'getting better; a larger one ends a run on its first answer, before the better one it would have '
         "reached. In this credit's terms one more of the first four points fully shown is worth more than "
         '0.016, and a fifth (0.0156) is not. On top of the ready rule the file adds one amount. Every '
         'report is handed in by code on the go after it is written, so credit sees each gain on that go, '
         "and only in between is a gain outside credit. After each go the fit rebuilds the run's summary "
         "from the record's outcomes with this folder's own internal summary and credit, and works out u, "
         "the most handing in the report as it stands could add: the credit with that report's points as "
         "written and the judge's score at its most, 1, less credit now; 0 when below 0, when no report is "
         "written, or when that text was handed in already, whatever came of it. A fitted fit's upper is "
         'raised to at least u, and it stops only when the ready rule would and u is at or below the '
         'continuation cost, so a run never ends with a better report written and not handed in. The hand-in '
         'is the very next go, so the hold lasts one go and needs no discount or count of goes.',
 'shows': 'import asyncio\n'
          'from function_library.episodes.answer_question.task import go\n'
          'from function_library.episodes.answer_question.messages.internal_summary import internal_summary\n'
          'from function_library.episodes.answer_question.yield_estimator import RULE, SETTINGS, fit, '
          'unhanded\n'
          'from function_library.episodes.answer_question.credit import credit\n'
          'from function_library.episodes.answer_question.messages.read_from_parent import read_from_parent\n'
          'from function_library.episodes.answer_question.messages.read_from_child import read_from_child\n'
          '\n'
          'assert SETTINGS["most"] == 1.0 and SETTINGS["continuation_cost"] == 0.016\n'
          'def points(n):\n'
          '    # n points, each fully shown by a finding its section cites, handed in and not yet judged.\n'
          '    return credit({"findings": [{"id": f"F{i}", "point": f"P{i}", "quote": f"words {i}.", '
          '"bears": 1.0} for i in range(n)],\n'
          '                   "handed_in": [{"point": f"P{i}", "cites": [f"F{i}"]} for i in range(n)], '
          '"judged": None})\n'
          'assert points(4) - points(3) > SETTINGS["continuation_cost"] > points(5) - points(4)\n'
          '\n'
          'def think(text):\n'
          '    return {"commissioned": [{"child": "think", "request": {}, "taken": read_from_child("think", '
          '{"found": {"points": [{"id": "P1", "point": "X lowers Y"}], "sections": [{"point": "P1", "title": '
          '"Effect", "text": text}] if text else [], "goals": [{"point": "P1", "need": "a trial of X"}]}, '
          '"not_settled": {}, "needs": []}, None, [])}]}\n'
          'find = {"commissioned": [{"child": "find", "request": {"goal": "G1"}, "taken": '
          'read_from_child("find", {"found": {"findings": [{"shows": "X lowers Y", "quote": "X lowered Y by '
          'half", "url": "u1", "title": "T1", "bears": 1.0}]}, "not_settled": {}, "needs": []}, None, '
          '[])}]}\n'
          'first = think("X lowers Y [F1].")\n'
          'async def now():\n'
          '    return 0.0\n'
          'async def write_file(path, text):\n'
          '    return {"path": path, "error": None}\n'
          'async def judge_file(statement, judge, text, versions, read, ask):\n'
          '    return {"sheet": {"value": 0.6}}\n'
          'given = read_from_parent({"settle": "s", "for": "f", "given": {"task": "Question: Does X lower '
          'Y?\\n\\nHand it in as the file report.json in the working folder."}})\n'
          '# The go after the report is written hands it in by code.\n'
          'handed = asyncio.run(go(internal_summary(given, [think(""), find, first]), {"now": now, '
          '"write_file": write_file, "judge_file": judge_file, "ask_model": None}, {}))\n'
          'def record(outcomes, credits):\n'
          '    return [{"outcome": o, "credit_before": b, "credit_after": a, "seconds": 60.0} for o, b, a in '
          'zip(outcomes, [0.0] + credits, credits)]\n'
          '# The report handed in is the report as written: nothing waits, u is 0.\n'
          'assert unhanded(record([think(""), find, first, handed], [0.0, 0.0, 0.0, 0.55])) == 0.0\n'
          '# After a long stretch with no gain the ready rule alone stops; with a new report just written '
          'and not yet handed\n'
          '# in, the fit holds the stop for the go that hands it in.\n'
          'stale = [think(""), find, first, handed] + [first] * 30 + [think("X lowers Y by half [F1].")]\n'
          'at = record(stale, [0.0, 0.0, 0.0] + [0.55] * 32)\n'
          'assert RULE.fit(at, SETTINGS)["stop"] and not fit(at, SETTINGS)["stop"] and abs(fit(at, '
          'SETTINGS)["unhanded_could_add"] - 0.2) < 1e-12\n',
 'runs': 'python',
 'leads_to': (('yield_estimators/lessons/stop_rules/bounded_quality/the_cost_of_going_on_and_how_to_set_it.py',
               'how a cost of going on is set for any Episode, from the smallest step its credit can take or '
               "tuned on records of runs, and what raising or lowering it does to a run's length"),
              ('yield_estimators/lessons/stop_rules/bounded_quality/the_stop_is_decided_inside_fit.py',
               'how an addition to a ready rule is written: the stop is decided inside fit, so the file '
               "wraps fit and sets its stop there and binds the rule's should_stop unchanged"),
              ('episodes/lessons/answer_question/grading_and_handing_in_done_by_code.py',
               'why a written report is handed in by code on the very next go, which is what lets the hold '
               'last one go with no discount or count'),
              ('yield_estimators/lessons/stop_rules/finite_target/choosing_among_the_three_ready_rules.py',
               'which ready rule fits which credit: why open_search, whose forecast is never limited by what '
               'is left, is wrong for a credit with a declared best, and that bounded_quality and '
               'finite_target make the same fit and differ only in what their words say the credit is'),
              ('yield_estimators/lessons/stop_rules/credit_past_most/the_declared_most_read_and_tested_before_a_run.py',
               "where this rule's most of 1.0 comes from in the credit's own formula, and how a test of the "
               "folder's scripted goes checks before any run that the credit never passes it"))}
