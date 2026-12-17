LESSON = {'topic': 'write_file: writing a whole file in one step and reading what the test of a Python file says',
 'use_when': 'a go writes a file, such as a script or an answer, and the next go has to know whether it was '
             'written and whether the Python in it is sound',
 'files': ('task.py',),
 'says': 'write_file(path, text) writes text as the whole file at path, making the folders above it, and '
         'answers {"path", "written", "error", "tested"}. written is how many bytes went in, or None with '
         'error saying why, so written alone tells whether the file is there; a path that is a folder is '
         'answered as an error and nothing is written. For a path ending in .py, tested is what reading the '
         'file without running it says: {"clean", "problems", "cannot_read"}, every problem {"line", "what", '
         '"text"} (it does not compile, it uses a name nothing defines, or it imports a file that is not '
         'there), or {"could_not_test": why}. For any other file tested is None. The test is in the same '
         'call as the write so the next go chooses with it in front of it: an Episode that keeps the tested '
         'result in what it carries on learns that a file does not compile without running it. A clean test '
         'is no proof the file works. To change a part of a file use patch_file; this replaces the whole of '
         'it.',
 'leads_to': (('file_tools/lessons/file_tools/write_file/overwriting_and_what_a_write_refuses.py',
               'that a write replaces whatever the file held without asking, why, and what it refuses: '
               "read_file's numbered display and paths its guards name as sensitive"),
              ('file_tools/lessons/file_tools/write_file/what_the_tested_reading_is_worth.py',
               'what a clean tested reading is worth as a mark of later success, and when could_not_test '
               'comes back'),
              ('file_tools/lessons/file_tools/patch_file/changing_exact_text_in_a_file.py',
               'patch_file, to change a part of a file and leave the rest as it is'),
              ('file_tools/lessons/file_tools/read_file/a_step_of_the_go_not_a_loop_inside_it.py',
               'the path a write is one step of: write a script, run it, read the error and patch the line, '
               'each a go chosen from the last result'))}
