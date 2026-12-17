LESSON = {'topic': 'patch_file: changing a part of a file by replacing the text named, and what it refuses',
 'use_when': 'a go changes a few lines of an existing file, such as fixing the line a test named, without '
             'writing the whole file again',
 'files': ('task.py',),
 'says': 'patch_file(path, old, new) replaces old, text that stands once in the file at path (found exactly '
         'first, else by a close match), by new, and answers {"path", "changed", "diff", "error", "tested"}. '
         'When changed is True, diff holds the change as a unified diff; when it is False, diff is empty and '
         'error says why: old is not in the file, or it is there more than once, or there is no such file. '
         'So old must be long enough to be unique; a close copy can still land, so the diff, not old, says '
         'what changed. tested is given as write_file gives it, for a .py file the reading of what the edit '
         'left (clean, problems, cannot_read), and None otherwise or when nothing changed. Prefer it to '
         'write_file for a small change, since the rest of the file is left as it is.',
 'leads_to': (('file_tools/lessons/file_tools/patch_file/read_the_diff_for_what_changed.py',
               'how old is found by ever looser matches, so the diff and not old says what changed, and what '
               'changed True with an empty diff means'),
              ('file_tools/lessons/file_tools/write_file/writing_a_whole_file_and_reading_the_test.py',
               'write_file for a change a patch cannot make, and what the tested reading of a .py file '
               'holds, as patch_file gives it too'),
              ('file_tools/lessons/file_tools/read_file/a_step_of_the_go_not_a_loop_inside_it.py',
               'the path a patch is one step of: write, run, read the error and patch the line, each a go '
               'chosen from the last result'))}
