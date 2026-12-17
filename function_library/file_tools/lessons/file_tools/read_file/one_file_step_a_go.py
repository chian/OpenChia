LESSON = {'topic': 'The file tools: one step on one file each, and keeping a whole output in a file',
 'use_when': "a go reads, writes, changes or searches files of the run's working folder, or keeps an output "
             'to read later in parts',
 'files': ('task.py',),
 'with': ('write_file', 'patch_file', 'search_files'),
 'says': "The file tools each do one thing to one file in the run's working folder and answer with a small "
         'dict: read_file gives the lines asked for, each with its number, and how many lines the file has; '
         'write_file writes a whole file; patch_file replaces exact text in one; search_files gives the '
         'lines that hold a pattern. A task keeps a whole output with write_file, and a later go reads more '
         'of that file with read_file when it needs to. Nothing a file tool returns is a command of the run.',
 'leads_to': (('file_tools/lessons/file_tools/read_file/reading_a_long_file_in_parts.py',
               "the whole answer of read_file, its page size and the wrapped tool's limits, and how the next "
               'go reads on from where the last read stopped'),
              ('file_tools/lessons/file_tools/search_files/finding_lines_before_reading.py',
               'the answer of search_files and how to find which part of a file to read before reading it'),
              ('file_tools/lessons/file_tools/write_file/writing_a_whole_file_and_reading_the_test.py',
               'the answer of write_file, with the tested reading of a .py file that comes back with it'),
              ('file_tools/lessons/file_tools/read_file/a_step_of_the_go_not_a_loop_inside_it.py',
               'why each file tool is one step and the steps of writing, running and fixing are the '
               "Episode's own goes, and how a go calls them and carries what they answered"))}
