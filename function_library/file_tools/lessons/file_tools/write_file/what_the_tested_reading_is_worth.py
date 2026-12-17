LESSON = {'topic': 'The tested reading of a Python file an edit made: what it tells, what it does not, and how much '
          'credit it is worth',
 'use_when': 'an Episode writes or patches code across goes and its credit or its next choice reads whether '
             'the code is sound, such as a go that writes a script and a later go that runs it',
 'files': ('task.py', 'credit.py', 'messages/internal_summary.py'),
 'with': ('patch_file',),
 'says': 'write_file and patch_file give back, for a path ending in .py, "tested": the file as the edit left '
         'it read without running it, {"clean", "problems", "cannot_read"}, every problem {"line", "what", '
         '"text"}: it does not compile, it uses a name nothing defines, or it imports a file that is not '
         'there. Its use is to say where code is certainly broken, and on which line, in the same go as the '
         'edit, so the next go fixes that line instead of writing the same broken file again; without it an '
         'Episode could write the same broken file go after go and never learn it did not compile. An edit '
         'made as one step of a go has no outside coding loop that lints or runs it, so this test, which '
         'tells where an import is missing or a name is undefined, is put in beside the edit. A clean '
         'reading does not say the file runs or does its job: that is learned only by running it, with '
         'run_command. So whatever pays for a clean reading pays in proportion to what the test is worth as '
         'a mark of future success, as for any test. tested is {"could_not_test": why} when the run\'s '
         'terminal is not local (a file in a container or on another machine is not read from here), when '
         'the tool did not say which path it wrote, or when the reading itself raised; the edit stands in '
         'each case. An Episode whose runs use such a terminal gets no reading of any Python file it edits. '
         'For any other file, and for a write or patch that failed, tested is None.',
 'leads_to': (('file_tools/lessons/episode_folder_static/static_reading_of_file/is_this_one_python_file_sound.py',
               'exactly what the reading finds, and why a module this Python does not find goes under '
               'cannot_read rather than as a problem'),
              ('file_tools/lessons/episode_folder_static/static_reading/what_a_clean_reading_is_worth.py',
               'the same weighing for a whole Episode folder: share_clean at the lowest level of a '
               "designer's credit, beneath scripted goes and real runs"),
              ('commands/lessons/terminal_command/run_command/one_command_a_go.py',
               'running the file with run_command, which is what tells whether it works'),
              ('file_tools/lessons/file_tools/read_file/a_step_of_the_go_not_a_loop_inside_it.py',
               'the path this reading serves: write a script, run it with run_command, read the error and '
               'patch the line, each a go chosen from the last result'))}
