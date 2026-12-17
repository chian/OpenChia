LESSON = {'topic': 'When a credited number must be shown worked out by a command, and when another check, or none, is '
          'right',
 'use_when': 'deciding whether a number an Episode reports must be traced to a command that computed it '
             "before it earns credit; a measured score, error or count reported by the Episode's own model; "
             'an answer in words, or an expectation, that is not a measurement',
 'files': ('credit.py', 'messages/read_from_child.py', 'messages/final_to_parent.py', 'task.py'),
 'says': 'The printed-number check is for a number that is to earn credit as a measured result and that the '
         "Episode's own model reports from commands it wrote and ran: a score, an error, a count. The module "
         'gives the reason: "An Episode that credits a reported number needs to know the number came out of '
         'a command that ran." A number typed into a command or a report shows nothing, so only a number a '
         'command of the run printed worked out counts (printed_in, with where_printed under it); the '
         'reading of reports lists every other number as only written, with why, and it earns nothing. It is '
         'not for everything an Episode says. What an Episode expects of a step is not a measured result: it '
         'is written as a plain number in the report ({"expected_accuracy": 0.71}), is listed as written, '
         'and is not counted; row form is only for a value a command of the run printed. An answer in words '
         'needs no such check: its check, where it has one, is a relevance check or a model check, with the '
         "model used sparingly. Where an answer's evidence is words, the library's example Episode find "
         'keeps each finding as a quote copied from the page or from what a search said of it, which code '
         'checks against that text, and its card says it is not for a measured number.',
 'leads_to': (('printed_numbers/lessons/printed_numbers/where_printed/a_row_with_what_shows_it.py',
               "how a number that must be shown worked out is reported: the go reads it from its command's "
               'output and the report carries it as a row with the command and the line'),
              ('reports/lessons/report_reading/read_report/the_child_grades_the_parent_takes_the_report.py',
               'how the parent takes such numbers as task scores, a single row or a sheet the child graded '
               'with a test, and lists every other number as only written'),
              ('episodes/lessons/answer_question/find/quotes_checked_against_the_text.py',
               'the design for the other case, an answer whose evidence is words: each finding kept as a '
               'quote that code checks against the text it names'),
              ('judging/lessons/judging/typed_in/words_the_run_typed_itself.py',
               "the same rule for words that show a requirement met: words that stand in a command's own "
               'text or in the task statement were put there by the run and show nothing'))}
