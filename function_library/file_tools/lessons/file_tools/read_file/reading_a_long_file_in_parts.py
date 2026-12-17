LESSON = {'topic': 'read_file: what one read gives back, how much of a file it holds, and how to read on',
 'use_when': 'a go looks at part of a file, such as a long log, a data file or a script, by line number, and '
             'the next go reads on from where it stopped',
 'files': ('task.py', 'messages/internal_summary.py'),
 'says': 'read_file(path, first_line, lines) answers {"path", "found", "text", "first_line", '
         '"lines_in_file", "cut", "error"}. text holds the lines read, each as <number>|<line>; '
         'lines_in_file is how many lines the file has; cut is True when the file goes on after what came '
         'back; when the file cannot be read, found is False, text is an empty string and error says why. '
         'When the call names no number it gives 400 lines (LINES_AT_ONCE): that is a page size, and the go '
         "chooses another by passing lines, so no decision of the Episode turns on it; the module's own "
         'comment says it is there so that a longer file is read in parts. The wrapped tool adds limits of '
         'its own: at most 2000 lines in one read (its tool_output.max_lines setting), a read cut on a line '
         'boundary once it passes about 100,000 characters (its file_read_max_chars setting), and a single '
         'line longer than 2000 characters shortened (its max_line_length setting). So a read can stop '
         'before first_line + lines; cut is True then, and the next read starts after the last number that '
         'text shows, not after the number asked for. Text that looks like a secret, such as a key, comes '
         'back replaced by a marker. A summary that keeps the last line read, beside lines_in_file, lets the '
         'next go read on. To see a file whole and as written, bind read_text instead; to find which part to '
         "read, search_files first. These tools act only inside a run of an Episode folder, in the run's "
         'terminal and working folder: called outside a run they raise LookupError, since nothing is '
         'supplied.',
 'leads_to': (('file_tools/lessons/file_tools/read_text/how_read_text_differs_from_read_file.py',
               "read_text, for a file to be seen or passed on whole and as written: which of read_file's "
               'limits, numbers and markers it does not have'),
              ('file_tools/lessons/file_tools/search_files/finding_lines_before_reading.py',
               'search_files, to find the line numbers worth reading before reading a long file'))}
