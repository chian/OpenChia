LESSON = {'topic': 'Reading the handed-in file whole, as written, before it is judged',
 'use_when': 'a go must hand the stand-in judge the content of a file, and a file that cannot be read must '
             'be said and not crash the go',
 'files': ('task.py', 'episode.py'),
 'says': 'read_whole(read, path) is called with read, the file-reading tool the Episode has bound (the '
         "library's read_text, handed in from the Episode's tools), and the path of the file. It awaits that "
         'tool and returns {"text"} with the file whole and as written, or {"text": None, "why"} when the '
         'file was not found or could not be read. Check that text is not None before judging, and keep the '
         'whole dict to hand on as the read argument of sheet_of and judge_file. It works whatever terminal '
         'the run has, since it reads through the file tool and runs no command. Nothing is cut: a long file '
         'is handled later by the judging itself, in windows.',
 'leads_to': (('judging/lessons/judging/read_whole/the_judge_reads_the_whole_file.py',
               'why the file must reach the judge whole and never as a first part, and what an Episode does '
               'on a go whose file is empty'),
              ('file_tools/lessons/file_tools/read_text/seeing_a_file_exactly_as_written.py',
               'the read tool to bind and how: what read_text answers, and why read_file, which shortens '
               'long lines, is not the one for a judge'),
              ('judging/lessons/judging/judge_file/judging_a_file_as_the_hidden_judge.py',
               'where the text and the dict this gives are handed on: the content and read arguments of '
               'judge_file'))}
