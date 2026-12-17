LESSON = {'topic': "write_file replaces whatever the file held, without asking, and refuses text that is read_file's "
          'numbered display',
 'use_when': 'a go writes over a file that is already there, such as an answer file handed in again, or '
             'writes back text it read from another file',
 'files': ('task.py', 'messages/internal_summary.py'),
 'says': 'write_file(path, text) replaces the whole file at path with text, whatever it held, and nothing is '
         'asked first. The wrapped tool would refuse to overwrite a file its own conversation had not read '
         'whole; here every call is a task of its own with no conversation, so that guard is switched off '
         'for the whole process, by an environment variable set on the first call (_NO_CONVERSATION_GUARD '
         'names it). The code\'s comment gives the reason: "the Episode that writes has been shown what it '
         'overwrites by its own summary". So what a file held, when it matters, is in the summary of the '
         'Episode that writes over it. The answer_question example writes its report as the answer file with '
         'write_file each time it hands in, and when a report that earns less than the best was judged, it '
         'writes the best back with a second write_file, so that the file left behind is the best handed in. '
         "The wrapped tool refuses text most of whose lines are read_file's display, <number>|<line> with "
         "the numbers in a row, and says so in error: to copy a file's text, read it with read_text, which "
         'gives it as written, or take the numbers off. It also refuses paths its own guards name as '
         'sensitive; every refusal comes back as written None with error saying why.',
 'leads_to': (('episodes/lessons/answer_question/grading_and_handing_in_done_by_code.py',
               'the Episode whose code writes its report into the answer file each time it hands one in, and '
               'how a write that failed is reported to its model and its parent'),
              ('episodes/lessons/answer_question/credit_for_the_best_handed_in.py',
               'why that Episode writes the best report back after a worse one is judged: credit is the best '
               'handed in, and the file must hold the best'),
              ('file_tools/lessons/file_tools/read_text/how_read_text_differs_from_read_file.py',
               "read_text, which gives a file as written with no numbers, for copying a file's text into "
               'another with write_file'))}
