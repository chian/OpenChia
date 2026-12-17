LESSON = {'topic': 'The task score ranks the reports handed in and the best is kept; credit moves only when a report '
          'beats the best so far',
 'use_when': 'the result is a file handed in that later versions may replace: the best version must be the '
             'one kept, and a worse version must earn nothing and cost nothing',
 'files': ('credit.py', 'messages/internal_summary.py'),
 'says': 'Two things are kept apart. The task score says how good one report is and picks the best: it is '
         "0.5 x (1 - 0.5^n) + 0.5 x the stand-in judge's score of the handed-in file (0 while it has no "
         'score), where n is the sum over points of the most any cited finding shows of that point, from 0 '
         "to 1 as find's model judged it. A later report can score lower than an earlier one. Credit is "
         'progress: it is the task score of the best report handed in so far, so it moves only when a report '
         'beats the best, by that improvement, and a report that scores less adds nothing and takes nothing '
         'away. Every report is handed in and judged by code on the go after it is written, so progress is '
         'counted from the first report on. The summary keeps a report as the best when it scores at least '
         "as much as the best before it, the judge's half included, so a report that writes more points can "
         'still lose to a better-judged one, and the task writes the best back to the file after a worse one '
         'is judged: the file always holds the best-scoring report. Inside the score, a first point fully '
         'shown adds 0.25, a second 0.125, and the size of the outline moves nothing. A finding counts only '
         'for the point of the goal it was found for, and only when a section written for that same point '
         "cites it. Of findings whose quoted words are the same (the words of one hold the other's), only "
         'the first kept counts, so evidence found again moves nothing. A finding whose bears is not a '
         'number from 0 to 1 counts 0. The same report text is never handed in or judged twice. This fits an '
         'answer that whole versions replace. Where every piece of work adds to what is held and nothing is '
         'replaced, credit counts what was added instead.',
 'shows': 'from function_library.episodes.answer_question.credit import credit\n'
          'from function_library.episodes.answer_question.messages.read_from_parent import read_from_parent\n'
          'from function_library.episodes.answer_question.messages.read_from_child import read_from_child\n'
          'from function_library.episodes.answer_question.messages.internal_summary import internal_summary\n'
          '\n'
          'findings = [{"id": "F1", "point": "P1", "quote": "X lowered Y by half", "bears": 1.0},\n'
          '            {"id": "F2", "point": "P2", "quote": "doses above 5 mg", "bears": 0.5},\n'
          '            {"id": "F3", "point": "P1", "quote": "lowered Y", "bears": 1.0}]\n'
          'summary = {"findings": findings, "handed_in": [{"point": "P1", "cites": ["F1"]}, {"point": "P2", '
          '"cites": ["F2"]}], "judged": None}\n'
          'assert abs(credit(summary) - 0.5 * (1 - 0.5 ** 1.5)) < 1e-12\n'
          'assert abs(credit(dict(summary, judged={"value": 0.6})) - (0.5 * (1 - 0.5 ** 1.5) + 0.5 * 0.6)) < '
          '1e-12\n'
          "# Cited under another point's section: nothing.\n"
          'assert credit(dict(summary, handed_in=[{"point": "P2", "cites": ["F1"]}])) == 0.0\n'
          "# F3's words are inside F1's and F1 was kept first: a section citing only F3 earns nothing.\n"
          'assert credit(dict(summary, handed_in=[{"point": "P1", "cites": ["F3"]}])) == 0.0\n'
          'assert credit(dict(summary, findings=[dict(findings[0], bears="1")], handed_in=[{"point": "P1", '
          '"cites": ["F1"]}])) == 0.0\n'
          '\n'
          '# Best is by the whole credit: a report writing a point, judged 0.2, loses to one writing none, '
          'judged 0.8,\n'
          '# and a worse report judged after the best leaves credit where it was.\n'
          'given = read_from_parent({"settle": "s", "for": "f", "given": {"task": "Question: Does X lower '
          'Y?"}})\n'
          'think = {"commissioned": [{"child": "think", "request": {}, "taken": read_from_child("think", '
          '{"found": {"points": [{"id": "P1", "point": "X lowers Y"}], "goals": [{"point": "P1", "need": "a '
          'trial of X"}]}, "not_settled": {}, "needs": []}, None, [])}]}\n'
          'find = {"commissioned": [{"child": "find", "request": {"goal": "G1"}, "taken": '
          'read_from_child("find", {"found": {"findings": [{"shows": "X lowers Y", "quote": "X lowered Y by '
          'half", "url": "u1", "title": "T1", "bears": 1.0}]}, "not_settled": {}, "needs": []}, None, '
          '[])}]}\n'
          'def hand(sections, text, value):\n'
          '    return {"handed_in": {"path": "report.json", "sections": sections, "report": {"sections": '
          '[]}, "text": text, "error": None, "set_back": "", "judged": {"value": value}}}\n'
          'outcomes = [think, find, hand([{"point": "P1", "cites": ["F1"]}], "one point", 0.2), hand([], "no '
          'point", 0.8), hand([], "worse", 0.1)]\n'
          'credits = [credit(internal_summary(given, outcomes[:k])) for k in range(len(outcomes) + 1)]\n'
          'assert credits == sorted(credits) and abs(credits[-1] - 0.4) < 1e-12\n'
          'assert internal_summary(given, outcomes)["handed_text"] == "no point"\n',
 'runs': 'python',
 'leads_to': (('episodes/lessons/answer_question/progress_is_the_best_where_answers_replace_the_sum_where_work_adds.py',
               'the path this credit is one step of: why the best is kept where whole answers replace each '
               'other, and why the sum is kept instead where work adds'),
              ('episodes/lessons/answer_question/grading_and_handing_in_done_by_code.py',
               'how every report comes to be handed in and judged by code on the go after it is written, so '
               'the best is known from the first report, and what is reported when the write or the judge '
               'fails'),
              ('judging/lessons/judging/judge_file/judging_a_file_as_the_hidden_judge.py',
               "where the judge's half comes from: how judge_file is called, the versions kept for the whole "
               "run so every report is read by the same questions, and what its sheet's value holds"),
              ('episodes/lessons/answer_question/the_cost_of_one_more_go_and_the_go_a_written_report_waits.py',
               "how the stop reads this credit: a cost set between the fourth and fifth point's worth, and "
               'the one go a written report is held for'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/the_same_evidence_is_paid_once_whatever_way_it_comes_back.py',
               "every way the same evidence can come back and how each is paid once, of which this credit's "
               'quoted words counted once and its one judging of a report text are two'),
              ('episodes/lessons/choose_columns/keep_every_part_made_and_try_the_whole_many_ways.py',
               'The other design: an answer put together from parts that are each made once, held, and tried '
               'in many wholes.'))}
