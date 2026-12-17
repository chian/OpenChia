LESSON = {'topic': 'A parent whose model chooses each go between two kinds of child, thinking and finding, that feed '
          'each other',
 'use_when': 'the work needs two kinds of child Episode that feed each other, one working out what the '
             'answer says and one finding evidence for it, and a model chooses which runs next',
 'files': ('task.py', 'messages/msg_to_child.py'),
 'says': "On a go that hands nothing in, the parent's model makes one choice: think, or find with the goals "
         'to look for. Handing in is not among the choices: the go after a report is written hands it in by '
         'code (the lesson on handing in and grading done by code tells how). No choice says the work is '
         'done: the stop rule ends it. think is sent the task statement whole, the question, the points, '
         'sections and goals so far, each goal with how finding it came out (so it can ask again, in other '
         'words, a goal that came out nothing_there or could_not_look), every finding, and what the stand-in '
         'judge found missing in the best report handed in, which is how a judged report steers the next '
         "writing. find is sent the question and one goal's need, with how earlier runs for that need came "
         'out and the findings already kept for it, so a second run does not bring the same evidence back. '
         'The goals chosen for find run at once, one run of the child for each. The model is shown each '
         'point with how many findings it has, the most one shows of it and whether it is written citing '
         "one, what the answer file holds, which findings the report does not use yet, the stand-in judge's "
         'score of the best report with what it found missing, the goals with their outcome words, and what '
         'was done, hand-ins by code among it. Code refuses only an answer it cannot carry out: find with no '
         'goal, with a goal that is not shown, or with one goal named twice; the refusal lists the goals '
         'that are shown. A refused answer is a go the run spent, so a run whose every answer is refused '
         'still ends by its stop rule. A request refused by something in front of the model service for what '
         'its text holds is not cut and sent again, since the same text is refused however often it is sent; '
         'that go is reported as not made. Any other refusal of the request, most often a view longer than '
         'the model reads, is answered by showing the view in parts, cut in two each time; that go counts as '
         'nothing done, and read_on is then a choice too, carrying notes from part to part.',
 'shows': 'import asyncio\n'
          'from function_library.episodes.answer_question.messages.read_from_parent import read_from_parent\n'
          'from function_library.episodes.answer_question.messages.read_from_child import read_from_child\n'
          'from function_library.episodes.answer_question.messages.internal_summary import internal_summary\n'
          'from function_library.episodes.answer_question.messages.msg_to_child import msg_to_child\n'
          'from function_library.episodes.answer_question.task import go\n'
          'from function_library.model_asking.model_asking import RefusedByFirewall, RequestRefused\n'
          '\n'
          'given = read_from_parent({"settle": "s", "for": "f", "given": {"task": "Question: Does X lower '
          'Y?\\n\\nHand it in as the file report.json in the working folder."}})\n'
          'think = {"commissioned": [{"child": "think", "request": {}, "taken": read_from_child("think", '
          '{"found": {"points": [{"id": "P1", "point": "X lowers Y"}], "goals": [{"point": "P1", "need": "a '
          'trial of X"}]}, "not_settled": {}, "needs": []}, None, [])}]}\n'
          'best = {"handed_in": {"path": "report.json", "sections": [], "report": {"sections": []}, "text": '
          '"first", "error": None,\n'
          '                      "judged": {"value": 0.8, "answered_no": [{"question": "Does it give the '
          'dose?", "versions": 3}]}}}\n'
          'worse = {"handed_in": {"path": "report.json", "sections": [], "report": {"sections": []}, "text": '
          '"second", "error": None, "set_back": "",\n'
          '                       "judged": {"value": 0.2, "answered_no": [{"question": "Does it name a '
          'trial?", "versions": 3}]}}}\n'
          'summary = internal_summary(given, [think, best, worse])\n'
          'sent = msg_to_child("think", summary, {})["given"]\n'
          '# think is sent the statement whole, each goal with its outcome word, and what the judge found '
          'missing in the BEST report.\n'
          'assert sent["task_statement"] == given["statement"] and sent["goals"][0]["outcome"] == '
          '"not_looked"\n'
          'assert sent["what_the_stand_in_judge_found_missing_in_the_report_handed_in"] == [{"question": '
          '"Does it give the dose?", "versions": 3}]\n'
          'assert msg_to_child("find", summary, {"goal": "G1"})["given"]["question"] == "Does X lower Y?"\n'
          '\n'
          'async def now():\n'
          '    return 0.0\n'
          'def asking(answer):\n'
          '    async def ask_model(role, instructions, text, admit, form):\n'
          '        if isinstance(answer, Exception):\n'
          '            raise answer\n'
          '        # The form of an answer offers think and find, and no hand_in.\n'
          '        assert set(form["properties"]["choice"]["enum"]) == {"think", "find"}\n'
          '        return admit(answer)\n'
          '    return {"ask_model": ask_model, "now": now}\n'
          'out = asyncio.run(go(summary, asking({"choice": "find", "goals": ["G1"]}), {}))\n'
          'assert out["commission"] == [{"child": "find", "request": {"goal": "G1"}}]\n'
          'out = asyncio.run(go(summary, asking({"choice": "find", "goals": ["G7"]}), {}))\n'
          'assert "the goals are: G1" in out["rejected"]["why"] and "nothing_done" not in out\n'
          'out = asyncio.run(go(summary, asking(RefusedByFirewall("refused by a firewall")), {}))\n'
          'assert "request_refused" in out and "nothing_done" not in out\n'
          'out = asyncio.run(go(summary, asking(RequestRefused("longer than the model reads")), {}))\n'
          'assert out["nothing_done"] and out["cut"]\n',
 'runs': 'python',
 'leads_to': (('episodes/lessons/answer_question/three_messages_and_nothing_else.py',
               'the path the messages of this choice belong to: what goes down to think and find, what the '
               'parent shows itself each go, and the one report each sends up'),
              ('episodes/lessons/answer_question/grading_and_handing_in_done_by_code.py',
               'why handing in is no choice of the model: the go after a report is written hands it in and '
               'has it judged by code, before anything is chosen'),
              ('episodes/lessons/gene_annotation/the_deciders_view_dense_by_what_the_choice_turns_on.py',
               'why the model choosing between think and find sees each point as counts and measures while '
               'think is given the findings whole, and how a view is made dense without a cut'),
              ('model_asking/lessons/model_asking/RequestRefused/three_refusals_in_a_go_that_shows_a_long_view.py',
               'how one go tells a request too long, a request a firewall refused and a refused answer '
               'apart, and what it returns for each'),
              ('model_asking/lessons/windows/window_at/read_on_and_notes.py',
               'how read_on is offered while the view is shown in parts, and how the notes the model takes '
               'reach the parts after'),
              ('episodes/lessons/gene_annotation/never_a_rule_that_refuses_forces_or_forbids_a_choice.py',
               'why code refuses only an answer it cannot carry out and never a choice judged wasteful or '
               'out of order, and how the order of the work comes from credit and what is shown instead'),
              ('yield_estimators/lessons/stop_rules/observations/which_goes_task_py_marks_nothing_done.py',
               "why a cut or a read_on is marked nothing done and left out of the stop's fit while a refused "
               'answer counts as a go spent, and why every marked go must lead to one that counts'),
              ('episodes/lessons/choose_columns/find_aspects/look_before_choosing_and_let_every_later_step_draw_on_it.py',
               'Two children where one looks through the sources and the other works from what it found.'))}
