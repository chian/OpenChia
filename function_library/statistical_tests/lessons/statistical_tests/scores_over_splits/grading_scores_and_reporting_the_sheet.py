LESSON = {'topic': 'Grading scores measured over several splits with the test and reporting its sheet unchanged',
 'use_when': "the Episode's parent counts measures and a result was measured several ways, as scores over "
             'hold-out splits',
 'files': ('task.py', 'messages/internal_summary.py', 'messages/final_to_parent.py'),
 'when': 'parent_counts_measures',
 'says': 'A child that has measured one result several ways (scores over hold-out splits, a count out of a '
         'number tried) grades its measurements itself and reports the sheet. When a statistical test of the '
         'library fits, it binds that test in episode.py, its task hands the test the numbers its commands '
         'printed, as printed, and its report holds the sheet the test returned, unchanged, as {"measure": '
         'its name, "sheet": the sheet, "go": the go whose command printed the measurements, "shown_by": '
         '{"command": that command, "line": the printed lines that hold them}}. The parent takes that sheet '
         "as the task score, with the certainty that test's own reading gives it at the scale of the "
         "parent's measure, so the task never changes a number on its way to the test. One number alone "
         'stays a row {"measure", "value", "go", "shown_by"}, taken as a single measurement. These lines run '
         'as written:',
 'shows': 'import asyncio\n'
          'import re\n'
          '\n'
          'from function_library.statistical_tests.statistical_tests import scores_over_splits\n'
          '\n'
          'TOOLS = {"scores_over_splits": scores_over_splits}  # in episode.py, beside run_command\n'
          'SCORE = re.compile(r"held-out accuracy (\\d+\\.\\d+)")\n'
          '\n'
          '\n'
          'async def graded(ran, tools):\n'
          '    """In task.py, after its command: the scores the command printed, handed to the test as '
          'printed."""\n'
          '    scores = [float(found) for found in SCORE.findall(ran["output"])]\n'
          '    sheet = await tools["scores_over_splits"](scores) if len(scores) > 1 else None\n'
          '    lines = [line for line in ran["output"].splitlines() if SCORE.search(line)]\n'
          '    return {"scores": scores, "sheet": sheet, "shown_by": {"command": ran["command"], "line": '
          'lines}}\n'
          '\n'
          '\n'
          'def row(summary):\n'
          '    """In final_to_parent.py: the sheet as the test returned it, with the go, the command and the '
          'lines that show it."""\n'
          '    return {"measure": "accuracy", "sheet": summary["sheet"], "go": summary["sheet_go"], '
          '"shown_by": summary["shown_by"]}\n'
          '\n'
          '\n'
          'async def awaited(scores):  # a run hands every tool so that go awaits it\n'
          '    return scores_over_splits(scores)\n'
          '\n'
          '\n'
          'printed = "held-out accuracy 0.81\\nheld-out accuracy 0.78\\nheld-out accuracy 0.84\\n"\n'
          'ran = {"command": "python3 fit.py --splits 3", "exit_code": 0, "output": printed}\n'
          'outcome = asyncio.run(graded(ran, {"scores_over_splits": awaited}))\n'
          'reported = row({"sheet": outcome["sheet"], "sheet_go": 3, "shown_by": outcome["shown_by"]})\n'
          'assert reported["shown_by"] == {"command": "python3 fit.py --splits 3", "line": '
          'printed.splitlines()}\n'
          'assert reported["sheet"] == scores_over_splits([0.81, 0.78, 0.84])  # unchanged, as the test '
          'returned it\n',
 'runs': 'python',
 'leads_to': (('reports/lessons/report_reading/read_report/the_child_grades_the_parent_takes_the_report.py',
               "the parent's side: how read_report works the sheet out again from the printed measurements "
               'and takes it as a task score only when it is what the library grader gives'),
              ('reports/lessons/report_reading/read_report/one_measurement_counted_once.py',
               'what the parent does when a report gives both the mean alone and the sheet it came from: one '
               'task score, the more certain kept'),
              ('reports/lessons/report_reading/shown_problem/does_the_command_show_the_number.py',
               'the check to run on a sheet row before reporting it, the same the parent reads it with: '
               'every measurement must stand in the lines under shown_by, worked out by the command'),
              ('printed_numbers/lessons/printed_numbers/where_printed/a_row_with_what_shows_it.py',
               "how the row for one number alone is built: where_printed finds the line of the command's "
               'output that shows the number worked out'))}
