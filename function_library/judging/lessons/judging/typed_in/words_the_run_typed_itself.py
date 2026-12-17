LESSON = {'topic': 'Finding words in what the Episode typed itself, not in what a command printed',
 'use_when': 'a check must tell whether the Episode typed some words, a requirement shown met, and a command '
             'that merely prints them must not count',
 'files': ('task.py', 'credit.py'),
 'says': 'typed_in(words, typed) takes the words to look for and typed, the list of texts the run typed '
         'itself (the commands it carried out, then the task statement). It returns the place in typed of '
         'the first text that holds the words, or None when none does. Case and runs of spaces are ignored, '
         "so 'Hello  World' stands in 'echo hello world'. Words that stand in a command's own text, or in "
         'the task statement, were put there by the run, so a command printing them shows nothing found. '
         "Test the result with 'is not None', because place 0 is a found result.",
 'shows': 'from function_library.judging.judging import typed_in\n'
          '\n'
          'typed = ["ls data", "echo hello world"]\n'
          'assert typed_in("Hello  World", typed) == 1\n'
          'assert typed_in("goodbye", typed) is None\n'
          'assert typed_in("ls", typed) == 0',
 'runs': 'python',
 'leads_to': (('judging/lessons/judging/typed_in/what_typed_holds_and_what_the_place_says.py',
               'what to pass as typed and in what order, so the place returned says whether the words stood '
               'in a command or in the task statement, and which evidence the check asks it of'),
              ('printed_numbers/lessons/printed_numbers/printed_in/when_a_number_must_be_shown_worked_out.py',
               'the same rule for a number: one typed into a command or a report shows nothing and only one '
               'a command of the run printed worked out earns credit'))}
