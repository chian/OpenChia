LESSON = {'topic': 'Checking a number a report gives from the command and line the report itself names, without '
          "reading the child's record",
 'use_when': "a parent takes a measured number from a child's report and must know a command worked it out; "
             "a report must carry what shows its number; the same rule is wanted with each caller's own "
             'words for what would count',
 'files': ('messages/read_from_child.py', 'messages/final_to_parent.py', 'credit.py'),
 'says': 'printed_in(value, command, called, then) judges one command {"command", "exit_code", "output"} and '
         "needs nothing else, so a number can be checked from what a report holds. A child's report gives "
         'the number in row form with "shown_by": {"command": the command\'s text, "line": the printed line '
         'that holds it}; the library\'s reading of reports makes of it one command, {"command": that text, '
         '"exit_code": None, "output": the line (or the lines, joined)}, and asks printed_in of each number. '
         "The parent reads no go of its child for this: the child's report does the reporting. So the "
         "child's final_to_parent carries the command and the line, and the check reads only them. The same "
         'call judges a command the parent ran itself, held whole with its output. called names the command '
         'in the reason and then ends it, so each caller says what would count in its own terms while the '
         'rule is one: the reading of reports ends with \'a number counts when the line under "shown_by" '
         "holds it and the command there worked it out and printed it'; left out, then is WHAT_COUNTS. The "
         'fixed number 120: a reason quotes a line up to 120 characters and cuts the rest with "..."; it is '
         'how much of a line one sentence shows, and no choice turns on it. When several lines show the '
         'number written, the reason names the first; it only says which way it was written. When the output '
         "holds the terminal's notice that it cut the middle and the number is not found, the reason says "
         'the output was cut and to print less, and ends with that instead of then. These lines run as '
         'written:',
 'shows': 'from function_library.printed_numbers.printed_numbers import printed_in\n'
          '\n'
          'then = \'a number counts when the line under "shown_by" holds it and the command there worked it '
          "out and printed it'\n"
          'row = {"measure": "held-out error", "value": 0.142, "go": 2,\n'
          '       "shown_by": {"command": "python3 tok/measure.py bpe", "line": "bpe error 0.142"}}\n'
          'shown = {"command": row["shown_by"]["command"], "exit_code": None, "output": '
          'row["shown_by"]["line"]}\n'
          'assert printed_in(row["value"], shown, \'the command under "shown_by"\', then) == {"printed": '
          'True, "line": "bpe error 0.142"}\n'
          '\n'
          'typed = {"command": \'echo "bpe error 0.142"\', "exit_code": None, "output": "bpe error 0.142"}\n'
          'found = printed_in(0.142, typed, \'the command under "shown_by"\', then)\n'
          'assert not found["printed"] and found["why"].startswith(\'the command under "shown_by" printed '
          '0.142 only\') and found["why"].endswith(then)\n',
 'runs': 'python',
 'leads_to': (('printed_numbers/lessons/printed_numbers/where_printed/a_row_with_what_shows_it.py',
               "the child's side of this check: how a go reads the number and the line from its command's "
               'output and how final_to_parent builds the row with shown_by'),
              ('reports/lessons/report_reading/shown_problem/does_the_command_show_the_number.py',
               'the check a child runs on a report it builds, the same one the parent reads it with, saying '
               'why a row with no shown_by or a malformed one does not stand shown'),
              ('reports/lessons/report_reading/read_report/the_child_grades_the_parent_takes_the_report.py',
               'the whole reading this check is one step of: which forms a parent takes as task scores, a '
               'single number or a sheet graded by the child, and how every other number is listed as '
               'written'))}
