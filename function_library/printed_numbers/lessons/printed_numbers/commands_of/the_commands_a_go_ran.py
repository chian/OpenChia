LESSON = {'topic': 'The commands a recorded go ran through run_command, each with its output',
 'use_when': 'code reads the recorded goes of a run and needs the commands a go ran, to look for a printed '
             'number in their output',
 'files': ('task.py',),
 'says': 'commands_of(go_entry) takes one entry of a run\'s recorded goes, {"go", "outcome", "calls"}, and '
         'returns the commands that go ran through run_command, in order, each {"command", "exit_code", '
         '"output"}. A call of any other tool gives none, and so does a call with no return, so what an '
         'outcome says was run counts for nothing: only the recorded calls do. An entry that is not a dict, '
         'or whose calls is not a list, gives an empty list. Its list is what where_printed takes as '
         'commands; traced and printed_by read goes through it, so a reader that wants only to know whether '
         'a number was printed calls printed_by instead. These lines run as written:',
 'shows': 'from function_library.printed_numbers.printed_numbers import commands_of\n'
          '\n'
          'returned = {"command": "python3 count.py", "exit_code": 0, "output": "rows above 2.0: 7"}\n'
          'go = {"go": 1, "outcome": {}, "calls": [{"library": "terminal_command.run_command", "returned": '
          'returned}, {"library": "file_tools.read_file", "returned": {"text": "x"}}]}\n'
          'assert commands_of(go) == [returned]\n'
          'assert commands_of({"go": 2, "outcome": {}, "calls": []}) == [] and commands_of("no go") == []\n',
 'runs': 'python',
 'leads_to': (('printed_numbers/lessons/printed_numbers/commands_of/which_calls_are_commands_of_the_run.py',
               "which recorded calls this list holds: only those of run_command, the library's or the "
               "folder's own copy bound by name in episode.py, so a folder knows how to run a command whose "
               'numbers are to count'),
              ('printed_numbers/lessons/printed_numbers/where_printed/two_ways_a_number_was_written_and_the_three_digit_cut.py',
               'what is done with this list once made: where_printed takes it as commands and tells a number '
               'the command worked out from one only written in its text'),
              ('printed_numbers/lessons/printed_numbers/printed_by/did_a_command_of_this_go_print_it.py',
               'the one call to make when all that is wanted is whether a command of a given go printed a '
               'number, with the reason in a sentence when it did not'))}
