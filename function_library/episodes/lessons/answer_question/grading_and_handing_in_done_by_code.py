LESSON = {'topic': "Handing in and grading done by the Episode's own code on the next go, so credit follows progress "
          'from the first answer',
 'use_when': 'credit counts only an answer that is handed in, submitted or graded, and the work could pile '
             'up before anything counts it; deciding whether submitting should be a choice of the model',
 'files': ('task.py', 'credit.py', 'yield_estimator.py', 'messages/internal_summary.py'),
 'says': 'Whatever must be handed in or graded before credit can count it is done by code, never left to a '
         'choice of the model. Here the answer is a report in a file, and credit counts the best report '
         "handed in: half by the points it writes citing a finding, half by a stand-in judge's score of the "
         'file. So every go first builds the report as it now stands, from the latest sections think wrote '
         'and the findings they cite, and asks whether that exact text was ever handed in. If not, that go '
         'writes it into the answer file, has the stand-in judge read the file, and returns what came of '
         'both, asking the model nothing. Only otherwise does the model choose, between think and find; '
         'handing in is no choice of its. Children run only after a go returns, so the go after the one '
         "whose think wrote the report is the first moment the parent's code can act on it, and the report "
         'is handed in there, before anything else is chosen. Every report text handed in is kept in the '
         'summary however it came out, so the same text is never written or judged twice. The report changes '
         'when think writes other sections, and also when a new finding adds a quote to a paper a section '
         'already cites, since every quote of a cited paper goes into its citation: that is a different file '
         'for the judge, and it is judged. Credit then follows progress from the first report on: it rises '
         'on the go a better report is judged and never falls, since a report that earns less is judged and '
         'then the best is written back to the file. A failure is reported, not swallowed: a write that '
         'failed or a judge that could not read goes into what was done and into the needs of the summary '
         'and of the report up, with what it said, and the model is told that the answer file holds no '
         'report, or that the best could not be judged, and that the next report written is handed in. The '
         'same text is not tried again, so after a failure the run goes on to the next report think writes. '
         'The stop rule needs nothing that waits on a choice: a gain is outside credit only between the go '
         'that writes a report and the go that hands it in, so the fit adds one amount, u, the most handing '
         "in the report as it stands could add (its points as written with the judge's score at its most, 1, "
         'less credit now; 0 once that text was handed in), and holds the stop while u is above the '
         'continuation cost. That holds for one go. Were handing in a choice of the model, credit would sit '
         'at 0 while findings and written sections pile up, until the model happens to choose it, and the '
         'stop rule would need extra terms to keep the run alive until then.',
 'shows': 'import asyncio\n'
          'from function_library.episodes.answer_question.messages.read_from_parent import read_from_parent\n'
          'from function_library.episodes.answer_question.messages.read_from_child import read_from_child\n'
          'from function_library.episodes.answer_question.messages.internal_summary import internal_summary\n'
          'from function_library.episodes.answer_question.credit import credit\n'
          'from function_library.episodes.answer_question.task import go, shown\n'
          'from function_library.episodes.answer_question.yield_estimator import unhanded\n'
          '\n'
          'given = read_from_parent({"settle": "s", "for": "f", "given": {"task": "Question: Does X lower '
          'Y?\\n\\nHand it in as the file report.json in the working folder."}})\n'
          'def think(sections):\n'
          '    return {"commissioned": [{"child": "think", "request": {}, "taken": read_from_child("think", '
          '{"found": {"points": [{"id": "P1", "point": "X lowers Y"}], "sections": sections, "goals": '
          '[{"point": "P1", "need": "a trial of X"}]}, "not_settled": {}, "needs": []}, None, [])}]}\n'
          'find = {"commissioned": [{"child": "find", "request": {"goal": "G1"}, "taken": '
          'read_from_child("find", {"found": {"findings": [{"shows": "X lowers Y", "quote": "X lowered Y by '
          'half", "url": "u1", "title": "T1", "bears": 1.0}]}, "not_settled": {}, "needs": []}, None, '
          '[])}]}\n'
          'written = [think([]), find, think([{"point": "P1", "title": "Effect", "text": "X lowers Y '
          '[F1]."}])]\n'
          '\n'
          'files, asked = {}, []\n'
          'async def now():\n'
          '    return 0.0\n'
          'async def write_file(path, text):\n'
          '    files[path] = text\n'
          '    return {"path": path, "error": None}\n'
          'async def judge_file(statement, judge, text, versions, read, ask):\n'
          '    return {"sheet": {"value": 0.6}}\n'
          'async def ask_model(role, instructions, text, admit, form):\n'
          '    asked.append(role)\n'
          '    return admit({"choice": "find", "goals": ["G1"]})\n'
          'tools = {"now": now, "write_file": write_file, "judge_file": judge_file, "ask_model": ask_model}\n'
          '\n'
          'summary = internal_summary(given, written)\n'
          '# think wrote a report: credit is still 0, and the stop rule sees what handing it in could add at '
          'most.\n'
          'assert credit(summary) == 0.0 and unhanded([{"outcome": o} for o in written]) == 0.75\n'
          '# The next go hands it in and has it judged by code; the model is asked nothing.\n'
          'handed = asyncio.run(go(summary, tools, {}))\n'
          'assert files["report.json"] == summary["report_text"] and handed["handed_in"]["judged"] == '
          '{"value": 0.6} and asked == []\n'
          'after = internal_summary(given, written + [handed])\n'
          'assert abs(credit(after) - (0.5 * 0.5 + 0.5 * 0.6)) < 1e-12 and unhanded([{"outcome": o} for o in '
          'written + [handed]]) == 0.0\n'
          "# That text is handed in: the go after it is the model's choice, and handing in is not among its "
          'choices.\n'
          'assert asyncio.run(go(after, tools, {}))["commission"] == [{"child": "find", "request": {"goal": '
          '"G1"}}] and "hand_in" not in shown(after)\n'
          '\n'
          '# A write that fails is reported: in what was done, under needs, and to the model; the same text '
          'is not tried again.\n'
          'async def full(path, text):\n'
          '    return {"path": path, "error": "no space left on the device"}\n'
          'failed = asyncio.run(go(summary, dict(tools, write_file=full), {}))\n'
          'told = internal_summary(given, written + [failed])\n'
          'assert told["needs"] == [{"what": "hand in the report as report.json", "why": "no space left on '
          'the device"}]\n'
          'assert "writing the report into it failed" in shown(told) and unhanded([{"outcome": o} for o in '
          'written + [failed]]) == 0.0\n'
          '# A judge that cannot read is reported too; the points half still counts.\n'
          'async def unreached(*given_to_judge):\n'
          '    return {"failed": "the judge\'s model could not be reached"}\n'
          'unjudged = internal_summary(given, written + [asyncio.run(go(summary, dict(tools, '
          'judge_file=unreached), {}))])\n'
          'assert credit(unjudged) == 0.25 and unjudged["needs"][0]["why"] == "the judge\'s model could not '
          'be reached"\n',
 'runs': 'python',
 'leads_to': (('episodes/lessons/answer_question/credit_for_the_best_handed_in.py',
               'what the credit is once a report is handed in: the points it writes citing a finding, the '
               "judge's half, and the best kept when a later report scores less"),
              ('episodes/lessons/answer_question/the_cost_of_one_more_go_and_the_go_a_written_report_waits.py',
               'the amount u worked out in full, with the lines that show the ready rule stopping and the '
               'fit holding it for the go that hands a written report in'),
              ('judging/lessons/judging/judge_file/judging_a_file_as_the_hidden_judge.py',
               'the judging call the hand-in makes: what it is given, the versions kept for the run, and '
               'that a failed ask comes back as failed with why rather than raising, which is what this go '
               'reports'),
              ('episodes/lessons/answer_question/two_children_chosen_each_go.py',
               "what the model chooses on the goes that hand nothing in, and what it is shown of the judge's "
               'reading of the best report'),
              ('episodes/lessons/gene_annotation/graded_or_handed_in_by_code_where_the_result_arrives.py',
               'the whole path this is one step of: where grading goes by where the result arrives, in the '
               'step that brings it or in the parent on the next go, and how the stop is kept out of the gap '
               'between, beside the gene annotation Episodes'),
              ('episodes/lessons/choose_columns/handed_in_on_the_go_that_makes_the_answer.py',
               'Which go hands in: the same one when the Episode puts the answer together itself.'))}
