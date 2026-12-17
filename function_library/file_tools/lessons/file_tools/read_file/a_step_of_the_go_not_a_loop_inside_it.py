LESSON = {'topic': "Editing code as the Episode's own goes: one file step a go, because each next step is worth "
          'choosing from the last result',
 'use_when': 'an Episode has to write, run and fix code or files over many steps, and the designer is '
             'choosing whether each step is a go of the Episode or a step hidden inside one go',
 'files': ('task.py', 'episode.py', 'messages/internal_summary.py'),
 'with': ('write_file', 'patch_file', 'search_files', 'read_text'),
 'says': 'Each of these tools does one thing to one file and answers with what it did, with no model and no '
         'loop: nothing in it chooses a next step. Work that takes many small steps, such as writing a '
         'script, running it with run_command, reading the error and patching the line, is made as many goes '
         'of the Episode, each go one step chosen with the last result in front of it, so that every step '
         "passes through the Episode's own credit, yield estimator and messages. The steps are the Episode's "
         'goes because here there is value in controlling the iteration: which fix to try next turns on the '
         "last error, and the Episode's credit and stop rule should see each try. That is what decides it, "
         'not what is inside a tool: where only a finished output is wanted and nothing is to be learned '
         'from the steps between, a workflow of many steps and model calls behind one call is a tool like '
         'any other. For work that is written, run and fixed step by step, an Episode is given the editing '
         'tools themselves, one call a step. Bind the tools a go needs by name in TOOLS in episode.py, call '
         'one of them in a go as await tools["write_file"](path, text), and carry what it answered (written '
         'or changed, the error, the tested reading of a .py file) in the summary the next go chooses from. '
         "Each call acts in the run's terminal setting, as run_command does, and takes a path that is not "
         "absolute from the run's working folder.",
 'leads_to': (('episodes/lessons/gene_annotation/sequence_homology_evidence/a_tool_called_in_the_go_or_put_in_a_child_for_its_iterating.py',
               'the questions that decide whether a call is one step of a go or is put in a child Episode of '
               'its own, with worked cases of each, and why a workflow of many model calls is still a tool'),
              ('commands/lessons/terminal_command/run_command/one_command_a_go.py',
               'the run step of this path: one command a go with run_command, and how to hand Python a '
               'program of several statements'),
              ('file_tools/lessons/file_tools/write_file/writing_a_whole_file_and_reading_the_test.py',
               'the write step of this path: what write_file answers, with the tested reading of a .py file '
               'the next go chooses from'),
              ('file_tools/lessons/file_tools/patch_file/changing_exact_text_in_a_file.py',
               'the fix step of this path: replacing the exact text of the line at fault, and what '
               'patch_file answers when the text is missing or stands more than once'),
              ('outcome_words/lessons/outcome_words/outcome_words/every_step_kept_with_its_word.py',
               'how the summary keeps every step tried from go to go with one word for how it came out and '
               'what a failure said, so the next go neither repeats a step nor loses what came of it'))}
