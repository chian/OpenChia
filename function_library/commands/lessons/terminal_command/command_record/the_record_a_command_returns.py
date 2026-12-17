LESSON = {'topic': 'The command, exit code and output record that comes back',
 'use_when': 'a go reads the exit code or output of a command that run_command returned, or a number must be '
             'shown printed by a command',
 'files': ('task.py',),
 'says': 'command_record(command, result) turns what the terminal tool answered into {command, exit_code, '
         "output}, the record run_command returns, and it is plumbing that an Episode's own files do not "
         'call; they call run_command and read this record. The output holds what was printed, and an error '
         "the tool gave is added after it on a new line. exit_code is the tool's integer and None when it "
         'gave none or gave something else. When the answer is not a JSON object, text is kept as the output '
         'and anything else leaves the output empty. A failing command raises nothing here: read exit_code, '
         'and print what shows the result, because a number counts as printed only where a command like '
         'run_command printed it.',
 'shows': 'from function_library.commands.terminal_command import command_record\n'
          'r = command_record("ls", \'{"output": "a.txt", "exit_code": 0} trailing note\')\n'
          'assert r == {"command": "ls", "exit_code": 0, "output": "a.txt"}\n'
          'r = command_record("false", {"output": "", "error": "boom", "exit_code": 1})\n'
          'assert r["output"] == "boom" and r["exit_code"] == 1\n'
          'assert command_record("x", "plain text")["exit_code"] is None',
 'runs': 'python',
 'leads_to': (('printed_numbers/lessons/printed_numbers/where_printed/two_ways_a_number_was_written_and_the_three_digit_cut.py',
               "when a number in this record's output counts as worked out by the command and when only as "
               'written in its text, and so how a measuring command should print it'),
              ('printed_numbers/lessons/printed_numbers/where_printed/a_row_with_what_shows_it.py',
               "how a number read from this record's output is reported up as a row carrying the command and "
               'the line that show it'),
              ('commands/lessons/terminal_command/run_command/how_long_a_command_may_run.py',
               "what an exit_code of 124 in this record means: the command ran past the run's time limit for "
               'one command'))}
