LESSON = {'topic': "read_text against read_file: the whole bytes as written, with none of the read tool's limits, "
          'numbers or markers',
 'use_when': "a go needs a file's text to pass on unchanged, such as copying it into another file with "
             'write_file, comparing it, or handing it to a judge, rather than to look at it',
 'files': ('task.py', 'episode.py'),
 'with': ('read_file',),
 'says': "read_text(path) does not go through the wrapped read tool at all: it reads the file's bytes "
         'through the file operations underneath, so nothing of that tool applies. It has no 2000-line or '
         '100,000-character limit, puts no <number>| before a line, shortens no line, and replaces nothing '
         "that looks like a secret; the read tool's refusal of credential files is not applied either. A "
         'file that is not text (an image, or bytes the binary test finds) comes back found False with error '
         "saying so. Because write_file refuses text most of whose lines are read_file's numbered display, a "
         "go that copies a file reads it with read_text and writes what text holds. A judge's reading of a "
         'handed-in file uses it for the same reason: the judge must be given the file as whoever scores it '
         'will read it. read_text gives all of the file in one answer, so a go that only needs to look at '
         'part of a long file reads that part with read_file.',
 'leads_to': (('file_tools/lessons/file_tools/write_file/overwriting_and_what_a_write_refuses.py',
               "the refusal of read_file's numbered display by write_file, which is why a copy is read with "
               'read_text, and what else a write replaces or refuses'),
              ('judging/lessons/judging/read_whole/the_judge_reads_the_whole_file.py',
               'why a handed-in file is given to the judge whole through read_text, and how a file too long '
               'for one model ask is read in windows rather than cut'),
              ('file_tools/lessons/file_tools/read_file/reading_a_long_file_in_parts.py',
               'the limits of read_file in full, and how to read a long file in parts from the last line '
               'shown'))}
