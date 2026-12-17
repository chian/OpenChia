LESSON = {'topic': "Listing the judge's questions answered no, those most versions ask first",
 'use_when': "an Episode must see what in the file is missing by the stand-in judge's reading, to fix it, "
             'after the answers are in',
 'files': ('task.py', 'messages/internal_summary.py'),
 'says': 'answered_no(versions, answers) takes the versions and the answers_to booleans, and returns each '
         'question answered no once, as {"question", "versions"}, where versions is how many versions ask it '
         'in the same words (case and punctuation aside) and had it answered no. Those asked by the most '
         'versions come first, then the order the versions give them. It is already in the sheet as '
         'answered_no, so an Episode that has the sheet needs no separate call; it is what to show the next '
         'go so that it knows what to add to the file.',
 'shows': 'from function_library.judging.judging import answered_no\n'
          '\n'
          'versions = [{"questions": ["Is A there?", "Is B there?"]}, {"questions": ["is a there", "Is C '
          'there?"]}]\n'
          'answers = [[False, True], [False, False]]\n'
          'assert answered_no(versions, answers) == [\n'
          '    {"question": "Is A there?", "versions": 2},\n'
          '    {"question": "Is C there?", "versions": 1},\n'
          ']',
 'runs': 'python',
 'leads_to': (('judging/lessons/judging/answered_no/every_no_given_the_episode_shows_them.py',
               "why the list comes with no cap, why how much of it to show is the showing Episode's "
               'decision, and how two Episodes show it whole'),
              ('judging/lessons/judging/sheet_of/the_stand_in_judges_sheet.py',
               'the sheet that carries this list beside the value, its range and every answer, so an Episode '
               'that holds the sheet reads the list from there'))}
