LESSON = {'topic': "A parent takes a child's numbers from the report alone, and the child that measured is the one "
          'that grades',
 'use_when': 'a parent counts task scores toward its own measures from the reports of children it built, and '
             "must decide which numbers a report gives count, without reading the child's work itself or "
             "grading the child's numbers",
 'files': ('messages/read_from_child.py', 'messages/final_to_parent.py', 'credit.py'),
 'says': "read_report is how a parent with measures turns a child's report into task scores: it takes a "
         'number only where the report itself shows that a command worked it out and printed it, and it '
         "never fills a sheet from the child's numbers nor reads any go of the child. Two forms are taken. A "
         'single number is a row {"measure", "value", "go", "shown_by": {"command", "line"}} and becomes a '
         'single_measurement. Several measurements of one result are graded by the child with a statistical '
         'test of the library, and the child reports the sheet that test returned, unchanged, as {"measure", '
         '"sheet", "go", "shown_by"} with the printed lines that hold every measurement. The parent then '
         "calls the library's grader on those measurements only to compare: a sheet that is not what the "
         'grader gives for them is not taken. An Episode that grades with a grader of its own, for a kind of '
         'result no library test covers, reports a sheet with every part of OWN_SHEET (test, measured, '
         'value, certainty from 0 to 1, certainty_how, assumptions), and its row is marked as graded by that '
         'Episode\'s own grader. Each row keeps "way": "simulated" when the report says so, and "calculated" '
         'otherwise, and "truth" None, since a child never asks a truth: a row says whether it came from a '
         'program the run built that imitates the scorer (simulated) or was worked out from data the run has '
         '(calculated). Every number taken by neither form is listed under written with where it stood and '
         'why, and is no task score.\n'
         '\n'
         'Why it is built so: a fact counted for scoring is fit for scoring and checked by quantitative '
         "means, by deterministic code rather than judgement, as far as possible; a command's output goes "
         'through a grading form, and that form does the reporting, not the parent digging through the '
         "child's work; the parent gets what was found, not statistics of the child's run; every test has "
         'its own grader, and the sheets are combined afterwards by a scoring sheet; and a row keeps whether '
         'it came by simulation or by calculation, so that each can be told apart from learning by real '
         'testing. The child measured, so the child graded.\n'
         '\n'
         "When it fits: the parent's measures are numbers a command can print, and the parent's credit or "
         'stop reads task scores. It is not for an answer in words: a need with no measure is answered by '
         'the piece standing in found (needs_answered), and an answer in words does not always need a check '
         "form; where it is checked, a relevance check or a model's check may be enough.\n"
         '\n'
         'Its fixed numbers are forms, not decisions: a go is a whole number from 1 because goes are counted '
         "from 1, and an own sheet's certainty lies from 0 to 1 because that is what a certainty is. No "
         'choice of the parent or the child turns on them. These lines run as written:',
 'shows': 'from function_library.reports.report_reading import read_report\n'
          'from function_library.statistical_tests.statistical_tests import scores_over_splits\n'
          '\n'
          'measures = [{"name": "accuracy", "without_work": 0.0, "target": 1.0}]\n'
          'command = "python3 cv.py"\n'
          'sheet = scores_over_splits([0.4, 0.45, 0.42])  # graded by the child, reported unchanged\n'
          'row = {"measure": "accuracy", "sheet": sheet, "go": 3, "shown_by": {"command": command, "line": '
          '["fold scores: 0.4 0.45 0.42"]}}\n'
          'taken = read_report("child", {"found": {"folds": row}}, measures, 1)\n'
          'assert [r["test"] for r in taken["rows"]] == ["scores_over_splits"] and taken["rows"][0]["way"] '
          '== "calculated"\n'
          '\n'
          "changed = dict(sheet, value=0.9)  # not what the library's grader gives for these scores\n"
          'refused = read_report("child", {"found": {"folds": dict(row, sheet=changed)}}, measures, 1)\n'
          'assert refused["rows"] == [] and "not what the library\'s grader" in '
          'refused["written"][0]["why"]\n'
          '\n'
          'imitated = {"measure": "accuracy", "value": 0.6, "go": 4, "way": "simulated", "shown_by": '
          '{"command": command, "line": "score: 0.6"}}\n'
          'assert read_report("child", {"found": {"guess": imitated}}, measures, 1)["rows"][0]["way"] == '
          '"simulated"\n',
 'runs': 'python',
 'leads_to': (('reports/lessons/report_reading/needs_answered/answered_means_it_came_back.py',
               'the design for the other case, an answer in words: a need with no measure is answered by its '
               'piece coming back, with no check form, and a check where there is one is a relevance or '
               'model check'),)}
