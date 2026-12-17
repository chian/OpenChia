LESSON = {'topic': 'The sandbox and home a single command runs in',
 'use_when': 'someone asks how a command is kept from writing outside the run, or whether a started process '
             'outlives a command',
 'files': ('task.py', 'episode.py'),
 'says': "acting_in(state_dir, terminal) is a context manager inside run_command, not something an Episode's "
         'own files call; use run_command instead. It makes a fresh home under state_dir for the terminal '
         'tool holding the terminal setting, sets HERMES_HOME to a folder under state_dir when it is unset, '
         "so nothing is written in the user's home, and yields the task id the one command runs under. When "
         'the block ends, however the command ended, the processes the terminal started under that id are '
         'ended whole and the sandbox is torn down, so a command that starts something in the background or '
         'detaches it does not leave it running, and nothing it started writes into the working folder after '
         'the command has returned. A command that must keep a process alive across goes cannot rely on it.',
 'leads_to': (('commands/lessons/terminal_command/run_command/one_command_a_go.py',
               "how a go calls run_command, the one entry an Episode's own files use, and how to hand Python "
               'a program of several statements inside that one command'),
              ('commands/lessons/terminal_command/run_command/how_long_a_command_may_run.py',
               'since nothing a command starts outlives it, a long job is run as one command the go waits '
               'for; there is how long one command may run and what comes back past that limit'))}
