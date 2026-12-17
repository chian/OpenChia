LESSON = {'topic': 'Finding the first go and command that printed a number worked out, when the go is not known',
 'use_when': 'a number is to be traced to a command and the go it came from is not given, so every go of the '
             'run is searched',
 'files': ('credit.py',),
 'says': 'traced(value, goes) searches the goes (one {"go", "outcome", "calls"} for each go, in order) and '
         'returns {"traced": True, "go", "command", "line"} for the first output line, counting go and '
         'command from 1, where a command printed the number worked out, or {"traced": False, "why"}. The '
         'why says the value is no number, that it was printed only where it was written in the command, '
         "naming the go, command and which way, or that no command of the library's terminal tools printed "
         'it. A report that names its go is better checked by printed_by, which looks only in that go and '
         'gives the last such command; use traced only when nothing says where to look. The fuller lesson is '
         'of printed_by.',
 'leads_to': (('printed_numbers/lessons/printed_numbers/printed_by/did_a_command_of_this_go_print_it.py',
               'the fuller lesson, and the better call when a report names its go: it looks only in that go '
               'and gives the last command that printed the number'),
              ('printed_numbers/lessons/printed_numbers/where_printed/two_ways_a_number_was_written_and_the_three_digit_cut.py',
               'the rule behind the why that says a number was printed only where it was written in the '
               'command, and the three-digit cut'),
              ('printed_numbers/lessons/printed_numbers/commands_of/which_calls_are_commands_of_the_run.py',
               "which recorded calls count as commands of the library's terminal tools, so a folder runs the "
               'commands whose numbers are to be traced through run_command'))}
