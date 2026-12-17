LESSON = {'topic': "Why a Python file's static reading comes back with every write and patch of it",
 'use_when': 'an Episode edits code with the file tools and has no command to run or lint what it wrote, and '
             'the next go should choose knowing whether the edit compiles',
 'files': ('task.py',),
 'says': 'static_reading_of_file is what the file tools give back as "tested" with every .py file write_file '
         'or patch_file writes. With no loop that runs or lints what it writes, an Episode could write the '
         'same broken file go after go and never learn it did not compile; with the test in the same go as '
         'the edit, the next go chooses with the result in front of it. So an Episode that edits code binds '
         'write_file and patch_file and reads "tested" from what they answer; the test takes no go and no '
         'command of its own, asks no model and runs nothing of the file. The file tools read the file only '
         "when the run's terminal is on this machine (backend local); in another terminal, or when the "
         'reading raises, "tested" says could_not_test with why, and the edit stands either way. A clean '
         'reading says the file compiles, names nothing undefined and asks for nothing that cannot be found '
         'whichever Python runs it; it does not say the file does what it is for.',
 'leads_to': (('file_tools/lessons/file_tools/write_file/writing_a_whole_file_and_reading_the_test.py',
               'the whole answer of write_file, where tested sits beside written and error, and what tested '
               'holds for a .py file and for any other'),
              ('file_tools/lessons/file_tools/write_file/what_the_tested_reading_is_worth.py',
               'how much a clean tested reading may pay in credit, since it marks where code is broken and '
               'never that the file runs'),
              ('file_tools/lessons/file_tools/read_file/a_step_of_the_go_not_a_loop_inside_it.py',
               'the path this test serves: write a script, run it, read the error and patch the line, each a '
               'go chosen from the last result'))}
