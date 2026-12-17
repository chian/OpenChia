LESSON = {'topic': 'Why the file is read whole before judging, and never judged on a first part',
 'use_when': 'a handed-in file may be long, and a designer is tempted to read or judge only its first part, '
             'or to cut a long text before a model reads it',
 'files': ('task.py',),
 'says': 'read_whole hands the judging the file whole, through read_text, which shortens no line and cuts '
         'nothing; a file too long for one model ask is then read in windows by answers_to, never cut. '
         "judge_file reads a file's content as the judge would, and read_text is for code that has to see a "
         'file as whoever reads it afterwards will, a judge reading what is handed in: a reader that '
         'shortens long lines gives back only the first part of a table written as one line of JSON. A text '
         'too long for one ask is read in windows; it is never cut. An empty file comes back as text "", and '
         'a file that cannot be read as text None with why; nothing is raised. An Episode that holds a '
         'measure for the judge makes no reading on a go whose file has no text or only spaces, and reads it '
         'again at the end of the next go.',
 'leads_to': (('file_tools/lessons/file_tools/read_text/how_read_text_differs_from_read_file.py',
               "each of read_file's limits and markers that read_text leaves out, which is why a judge is "
               'handed what read_text gives'),
              ('judging/lessons/judging/answers_to/a_long_file_in_windows_seams_overlap_and_combining.py',
               'how a file too long for one ask is read in windows with nothing cut: where a window ends, '
               "what it repeats and how the windows' answers combine"),
              ('judging/lessons/judging/read_whole/reading_a_file_whole_for_judging.py',
               'the call itself: its arguments, and the dict it returns to check before judging and hand '
               'on'))}
