LESSON = {'topic': "Which recorded calls are commands of the run: the terminal tool's, known by its module and its "
          'name',
 'use_when': "an Episode's numbers are to count as printed by its commands, so the folder must run its "
             'commands through the terminal tool the run records; code reads the commands of a recorded go',
 'files': ('episode.py', 'task.py'),
 'says': "commands_of reads a go's commands only from the calls the run recorded for it, never from what the "
         "go's outcome says it ran, and a call is a command only when the name it is recorded under ends in "
         "the terminal tool's module and function, terminal_command.run_command (TERMINAL_TOOLS holds that "
         "one tool). So the library's run_command counts, and so does the folder's own copy of it kept in "
         'its support as support/terminal_command.py, which a run records as '
         'support.terminal_command.run_command. A function the folder writes anywhere else, even one named '
         'run_command, gives no command, and neither does a call of another tool (a file read) or a call '
         'with no return. The module gives the reason: "an outcome is written by the Episode\'s task, and a '
         "function written in the Episode's own folder runs nothing through the run's terminal, whatever it "
         'is named." For a designer this means a command whose printed numbers are to count is run through '
         "the folder's copy of run_command, bound by name in episode.py and called in the task as await "
         'tools["run_command"](...). Code that reads the goes of a recorded run reads their commands through '
         'commands_of. These lines run as written:',
 'shows': 'from function_library.printed_numbers.printed_numbers import commands_of\n'
          '\n'
          'ran = {"command": "python3 count.py", "exit_code": 0, "output": "rows above 2.0: 7"}\n'
          '\n'
          '\n'
          'def go(library):\n'
          '    return {"go": 1, "outcome": {"ran": "python3 count.py"}, "calls": [{"library": library, '
          '"returned": ran}]}\n'
          '\n'
          '\n'
          'assert commands_of(go("support.terminal_command.run_command")) == [ran]\n'
          'assert commands_of(go("function_library.commands.terminal_command.run_command")) == [ran]\n'
          'assert commands_of(go("my_tools.run_command")) == []\n'
          'assert commands_of({"go": 1, "outcome": {"ran": "python3 count.py"}, "calls": []}) == []\n',
 'runs': 'python',
 'leads_to': (('commands/lessons/terminal_command/run_command/one_command_a_go.py',
               'how a go runs its command through run_command, one a go, and hands Python a program of '
               "several statements inside it, whose text then counts as the command's own"),
              ('printed_numbers/lessons/printed_numbers/where_printed/two_ways_a_number_was_written_and_the_three_digit_cut.py',
               'how the command must print each number, with words beside it and not typed into its own '
               'text, so that a recorded command counts as having worked it out'),
              ('findings/lessons/evolutionary_history_evidence_terminal_scientific_evidence/scientific_command_proof/whether_a_typed_command_ran_a_named_program_on_pinned_files_is_proved_by_code_from_the_executors_own_copies.py',
               'the stricter case, where credit turns on a named outside program having run on its plan and '
               "on files pinned by hash, proved by code from the executor's own copies of those files"))}
