LESSON = {'topic': "How long one command may run: the run's setting, long enough for a training run, and what comes "
          'back past it',
 'use_when': 'a go starts something long as one command (training a model, a chain of searches, a long '
             'experiment), or a command came back saying it ran out of time',
 'files': ('task.py',),
 'says': 'run_command has no time limit of its own, and the Episode does not give one: the command runs '
         'under the run\'s terminal setting, supplied("terminal"), whose "timeout" is how long any one '
         'command may run. Past it the terminal ends the command and run_command comes back with exit_code '
         "124, with what the command had printed until then or with the terminal's words that it timed out; "
         "nothing is raised. 124 is the terminal's own way of saying a command ran out its time: no choice "
         'of the Episode turns on that number, and the go reads it as it reads any exit code. A go waits for '
         'its command, so a long job, such as training a model, is one command, and the go that ran it reads '
         'its output when it ends. The run these tools were built for sets that limit to the time its task '
         "allows, and to a day where the task names none, in place of the wrapped terminal's own 180 "
         'seconds, which ends commands that are still working: the limit is there to end only a command that '
         'is stuck, never one that is working (a search, a training run).',
 'leads_to': (('yield_estimators/lessons/stop_rules/spans/a_go_counts_for_its_real_time.py',
               'a long command makes a long go; there is how a ready stop rule weighs a go by its real time '
               'when the task names a time limit, and counts it as one go when it does not'),
              ('commands/lessons/terminal_command/acting_in/the_sandbox_a_command_runs_in.py',
               'why a long job cannot be left running in the background past its go: every process the '
               'command started is ended and its sandbox torn down when it returns'))}
