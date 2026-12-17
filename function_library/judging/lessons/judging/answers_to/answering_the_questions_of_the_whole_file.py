LESSON = {'topic': 'Answering every judge question yes or no from the whole file, reading in windows when it is too '
          'long',
 'use_when': 'versions of questions are made and the content of a file must be scored against them, however '
             'long the file is',
 'files': ('task.py',),
 'says': 'answers_to(content, versions, ask) returns (by_version, reading). by_version holds, for each '
         'version in order, one bool for each of its questions, true for yes. reading is {"answer_asks", '
         '"file_windows"}, and, when the file was read in windows, "how": for each question, the window that '
         'settled it and the words it rests on, or that it was answered so far to the last window. The file '
         'is read whole when one ask can take it with at least one question; the questions are asked all at '
         'once, and an ask refused or unusable is made again over each half of them. Only when one question '
         'cannot be asked of the whole file is the file read in windows, in order, each shown what the '
         'earlier windows showed for each question; a settled answer must quote words of its window, and one '
         'whose quote is not found is taken as an answer so far. Nothing is cut. A window down to one new '
         'character that is still refused raises RequestRefused, a reply for one question alone that cannot '
         'be used raises Rejection, and ModelUnavailable passes through; judge_file turns each into a '
         'failure, so call judge_file unless you want only the answers.',
 'leads_to': (('judging/lessons/judging/answers_to/a_long_file_in_windows_seams_overlap_and_combining.py',
               'how the windows are made and combined: where a seam falls, what is repeated and shown as '
               "read already, and how settled and so-far answers make the file's answer"),
              ('judging/lessons/judging/sheet_of/the_stand_in_judges_sheet.py',
               "how the yes-or-no answers this returns become each version's share of yes, their mean and "
               'its range, with the questions answered no'),
              ('judging/lessons/judging/judge_file/judging_a_file_as_the_hidden_judge.py',
               'the one call that makes the versions, answers them with this and builds the sheet, and hands '
               'back a failure where this would raise'))}
