LESSON = {'topic': 'Reading a whole file exactly as it is written, with no line numbers and nothing shortened',
 'use_when': 'a go has to see a file as whoever reads it afterwards will, such as a table written as one '
             'long line of JSON or a file handed in to be judged',
 'files': ('task.py', 'episode.py'),
 'says': 'read_text(path) answers {"path", "found", "text", "error"}: the whole text of the file exactly as '
         'it is written, with no line numbers, no line shortened and nothing cut. read_file shortens a line '
         'past 2000 characters, so a file written as one long line came back from it as its first part only; '
         'read_text is what to bind when the whole must be seen. When the file cannot be read as text, found '
         'is False, text is an empty string and error says why (a file that is not text is said so). Use '
         'read_file instead to look at part of a long file, by line number, since read_text brings back all '
         'of it. Bind it by name in TOOLS in episode.py and call it as await tools["read_text"](path) in '
         'task.py.',
 'leads_to': (('file_tools/lessons/file_tools/read_text/how_read_text_differs_from_read_file.py',
               'everything read_text leaves out that read_file applies: the 2000-line and 100,000-character '
               'limits, the line numbers, the marker for text that looks like a secret, and the refusal of '
               'credential files'),
              ('judging/lessons/judging/read_whole/reading_a_file_whole_for_judging.py',
               "how a judge's reading takes read_text as the bound read tool, and what it hands on when the "
               'file cannot be read'),
              ('file_tools/lessons/file_tools/read_file/reading_a_long_file_in_parts.py',
               'read_file, for looking at part of a long file by line number and reading on'))}
