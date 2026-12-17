LESSON = {'topic': 'Reporting a number a command printed as a row with the command and line that show it',
 'use_when': "the Episode's parent counts measures and a go's command prints a number to report",
 'files': ('task.py', 'messages/internal_summary.py', 'messages/final_to_parent.py'),
 'when': 'parent_counts_measures',
 'says': 'A number a command printed is reported as a row with what shows it. The go reads the number from '
         'the output of the measuring command it ran, asks where_printed whether a line of that output shows '
         'the number worked out, and returns the number with the command and that line; internal_summary, '
         'which is handed the outcomes of every go in order (the n-th outcome is go n), keeps the go beside '
         'it; and final_to_parent builds the row. In a task where_printed is called through the tools, as '
         'await tools["where_printed"](value, commands). A number was written in the command, not worked '
         'out, when the line that shows it stands whole in the command\'s own text (echo "count: 2"), or '
         'when it has three or more digits and that text holds it written the same way (a script that holds '
         '0.142 and prints 0.142); where_printed says so as "written_in_command", and such a number is no '
         "row. A one- or two-digit number elsewhere in a script's text shows nothing, so a measuring command "
         'prints each number with words beside it. These lines run as written:',
 'shows': 'from function_library.printed_numbers.printed_numbers import where_printed\n'
          '\n'
          '\n'
          'def measured(command, ran, value):\n'
          '    lines = where_printed(value, [{"command": command, "exit_code": ran["exit_code"], "output": '
          'ran["output"]}])\n'
          '    shows = [line["line"] for line in lines if not line["written_in_command"]]\n'
          '    return {"value": value, "shown_by": {"command": command, "line": shows[0]}} if shows else '
          'None\n'
          '\n'
          '\n'
          'def internal_summary(given, outcomes):\n'
          '    held = [(go, outcome["error"]) for go, outcome in enumerate(outcomes, start=1) if '
          'outcome.get("error")]\n'
          '    return {"measure": given["measure"], "error": {**held[-1][1], "go": held[-1][0]} if held else '
          'None}\n'
          '\n'
          '\n'
          'def final_to_parent(summary, asked):\n'
          '    if summary["error"] is None:\n'
          '        return {"found": {}, "not_settled": {"error": "not_looked: no command has printed it"}, '
          '"needs": []}\n'
          '    return {"found": {"error": {"measure": summary["measure"], **summary["error"]}}, '
          '"not_settled": {}, "needs": []}\n'
          '\n'
          '\n'
          'ran = {"exit_code": 0, "output": "bpe error 0.142"}\n'
          'outcomes = [{}, {"error": measured("python3 tok/measure.py bpe", ran, 0.142)}]\n'
          'report = final_to_parent(internal_summary({"measure": "held-out error"}, outcomes), ["error"])\n'
          'shown_by = {"command": "python3 tok/measure.py bpe", "line": "bpe error 0.142"}\n'
          'assert report["found"]["error"] == {"measure": "held-out error", "value": 0.142, "go": 2, '
          '"shown_by": shown_by}\n'
          'assert measured(\'echo "bpe error 0.142"\', ran, 0.142) is None\n',
 'runs': 'python',
 'leads_to': (('printed_numbers/lessons/printed_numbers/where_printed/two_ways_a_number_was_written_and_the_three_digit_cut.py',
               'the whole rule where_printed applies before a number becomes a row: when it counts as '
               'written in the command, and how a measuring command prints each number with words beside it'),
              ('printed_numbers/lessons/printed_numbers/printed_in/a_reported_row_checked_from_its_own_shown_by.py',
               'how the parent checks the row this report carries from its shown_by alone, and the sentence '
               'a number gets when it does not count'),
              ('statistical_tests/lessons/statistical_tests/scores_over_splits/grading_scores_and_reporting_the_sheet.py',
               'the variation for a result measured several ways: the child grades the measurements with a '
               'statistical test and reports the sheet unchanged, with every printed line under shown_by'))}
