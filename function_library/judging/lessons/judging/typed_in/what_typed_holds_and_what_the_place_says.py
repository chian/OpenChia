LESSON = {'topic': 'What to pass as typed: the commands the run carried out, then the task statement, and what the '
          'place found says',
 'use_when': "a check must refuse evidence whose words the run put there itself, in a command's own text or "
             'in the task statement, before a command printing them is taken as showing something found',
 'files': ('task.py',),
 'says': 'typed_in(words, typed) gives the place of the first text in typed that holds the words (case and '
         'runs of spaces aside), or None. Its docstring says why: "Words that stand in a command\'s own '
         'text, or in the task statement, were put there by the run, so a command printing them shows '
         'nothing found." Its one caller, the check of an entry that says where a command\'s output shows a '
         'requirement met, passes the command of each go carried out, in order, and then the task statement '
         'as the last text. The place then says which it was: a place before the number of commands is the '
         'command of that go, and the words are refused as words the run typed itself; the last place is the '
         "task statement, and they are refused as the task's own words; None lets them stand. That check "
         'first finds the words in what the named command printed, and asks typed_in only of evidence for '
         'the subject or a condition, what the run had to find. It does not ask it of what is handed in: '
         'there the thing printed back is what shows it, so words the named go printed count even when its '
         "own command holds them. Nothing in the stand-in judge's own reading calls it.",
 'shows': 'from function_library.judging.judging import typed_in\n'
          '\n'
          'commands = ["grep -c Otter survey.csv"]\n'
          'statement = "Count the otters in survey.csv."\n'
          'typed = [*commands, statement]\n'
          'assert typed_in("otter", typed) == 0\n'
          'assert typed_in("count  the otters", typed) == len(commands)\n'
          'assert typed_in("42 otters", typed) is None',
 'runs': 'python',
 'leads_to': (('printed_numbers/lessons/printed_numbers/printed_in/when_a_number_must_be_shown_worked_out.py',
               'the same rule for a number: one typed into a command or a report shows nothing and only one '
               'a command of the run printed worked out earns credit, with when that check is the right one'),
              ('episodes/lessons/answer_question/find/never_code_that_looks_for_words_to_decide_what_counts.py',
               'why matching exact words is right only where the question is itself about exact words, such '
               'as whether a quote was copied from a text, and never to decide what a text shows, and what '
               'is built instead'))}
