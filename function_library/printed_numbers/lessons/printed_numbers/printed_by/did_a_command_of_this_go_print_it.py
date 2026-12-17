LESSON = {'topic': 'Whether a command of one go printed a number worked out, and why not when it did not',
 'use_when': "code that holds the goes of a run (an Episode's own credit, or a check that runs an Episode "
             'and reads its record) accepts a number reported for a go only if a command of that go printed '
             'it',
 'files': ('credit.py',),
 'with': ('traced', 'printed_in'),
 'says': 'printed_by(value, goes, go, command=None) takes the goes of the run, one {"go", "outcome", '
         '"calls"} for each go in order, and the go number counted from 1. It returns {"printed": True, '
         '"line", "command_number", "command", "exit_code"} for the last command of that go that printed the '
         'number worked out, or the command numbered command when one is given, and {"printed": False, '
         '"why"} otherwise. The why is one sentence: it says whether there was no such go or command, no '
         "command ran, none printed it, it was written in the command's text, or the output was cut, and it "
         'ends with what would count, so it can be shown on the next go as the reason. A parent is never '
         "handed its child's goes: it checks a number its child reports from the command and line the report "
         'names, with printed_in. Leave command out, since a report is written before any run and does not '
         'know which command printed the number. A value that is not a finite number is refused with printed '
         'False, not raised. traced(value, goes) looks through every go instead of one and returns '
         '{"traced": True, "go", "command", "line"} for the first line that shows it worked out, or '
         '{"traced": False, "why"}; printed_in(value, command, called) answers for one command whose place '
         'it is told, and is what both call. These lines run as written:',
 'shows': 'from function_library.printed_numbers.printed_numbers import printed_by, traced\n'
          '\n'
          'def call(command, output):\n'
          '    return {"library": "terminal_command.run_command", "returned": {"command": command, '
          '"exit_code": 0, "output": output}}\n'
          '\n'
          'goes = [\n'
          '    {"go": 1, "outcome": {}, "calls": [call(\'echo "count: 2"\', "count: 2")]},\n'
          '    {"go": 2, "outcome": {}, "calls": [call("python3 count.py", "rows above 2.0: 7")]},\n'
          ']\n'
          'found = printed_by(7, goes, 2)\n'
          'assert found["printed"] and found["line"] == "rows above 2.0: 7" and found["command_number"] == '
          '1\n'
          'assert not printed_by(2, goes, 1)["printed"] and "written" in printed_by(2, goes, 1)["why"]\n'
          'assert not printed_by(7, goes, 5)["printed"]\n'
          'assert traced(7, goes) == {"traced": True, "go": 2, "command": 1, "line": "rows above 2.0: 7"}\n',
 'runs': 'python',
 'leads_to': (('printed_numbers/lessons/printed_numbers/printed_in/when_a_number_must_be_shown_worked_out.py',
               'whether a number is to be checked this way at all: a measured score, error or count that '
               'earns credit, and not an expectation or an answer in words'),
              ('printed_numbers/lessons/printed_numbers/printed_in/a_reported_row_checked_from_its_own_shown_by.py',
               "how a parent, which is never handed its child's goes, checks a number its child reports from "
               'the command and line the report itself names'),
              ('printed_numbers/lessons/printed_numbers/where_printed/two_ways_a_number_was_written_and_the_three_digit_cut.py',
               'the rule behind a refusal as written in the command: a line that stands whole in the '
               "command's text, or a number of three or more digits written there the same way"),
              ('printed_numbers/lessons/printed_numbers/commands_of/which_calls_are_commands_of_the_run.py',
               'which calls of a go count as its commands, so that a folder runs the commands whose numbers '
               'are to count through run_command bound by name in episode.py'))}
