LESSON = {'topic': 'Running one command a go, and handing Python a program of several statements',
 'use_when': 'a go runs a command, measures by a command, or hands Python a program inside a command',
 'files': ('task.py',),
 'says': "run_command runs one exact command in the run's working folder and returns what it printed with "
         'its exit code. Whatever a command starts through the terminal is stopped when the command returns, '
         'so a command waits for what it starts. A whole output stays in a file when the command writes it '
         'there. Hand Python a program of more than one statement as a here-document with a quoted tag, the '
         "program's lines and the closing tag at the left edge of the text, as the lines below show. python3 "
         '-c "import json; errors = {}; try: ..." is not Python, because a try:, for or with cannot follow a '
         "semicolon. The program is part of the command's own text, so a number of three or more digits "
         'written in it (the 0.142 of error < 0.142, say) is not counted as a row when the command prints it '
         'written the same way, and nor is a line it prints that stands whole in it (print("count: 2")); a '
         'one- or two-digit number in it shows nothing, and the 3 of python3 is part of a word and is no '
         'number.',
 'shows': "python3 - <<'PY'\n"
          'import json\n'
          'try:\n'
          '    errors = json.load(open("tok/errors.json"))\n'
          'except FileNotFoundError:\n'
          '    errors = {}\n'
          'print("measured", len(errors))\n'
          'PY',
 'runs': 'shell',
 'leads_to': (('commands/lessons/terminal_command/command_record/the_record_a_command_returns.py',
               'what comes back from the command: the exit code, the output with any error of the tool added '
               'after it, and nothing raised when the command fails'),
              ('printed_numbers/lessons/printed_numbers/where_printed/two_ways_a_number_was_written_and_the_three_digit_cut.py',
               'the whole rule behind the three-digit cut this lesson mentions: when a printed number counts '
               'as written in the command, and how to print each number with words beside it'),
              ('printed_numbers/lessons/printed_numbers/commands_of/which_calls_are_commands_of_the_run.py',
               'for printed numbers to count, the command must go through run_command bound by name in '
               "episode.py (the folder's own copy as support/terminal_command.py), never a function the "
               'folder writes itself'),
              ('file_tools/lessons/file_tools/read_file/a_step_of_the_go_not_a_loop_inside_it.py',
               'the path a command is one step of: writing a script, running it, reading the error and '
               'patching the line as separate goes, each chosen from the last result'))}
