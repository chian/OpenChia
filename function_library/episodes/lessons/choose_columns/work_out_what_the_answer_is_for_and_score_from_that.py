LESSON = {'topic': 'When the task does not say what makes the answer good: first work out what the answer is for, '
          'then write the checks from that purpose, each resting on the words of the task',
 'use_when': 'the request names a thing to make but not what makes it good; an Episode has to write its own '
             'criteria; deciding how a score made by a model is kept tied to the request and to evidence',
 'files': ('task.py', 'goal.py', 'messages/internal_summary.py', 'messages/msg_to_child.py'),
 'says': 'Before making anything, have the model say what the answer is for, and only then how it will be '
         'scored. These are two asks. The first asks where the answer will stand and what the people making '
         'that are working on, what its reader already has without it, and the one thing the answer itself '
         'must do for that reader. The second is shown the task and that purpose and asks for yes-or-no '
         'checks that tell whether an answer does it. The task does not say what the answer is for, so '
         'checks asked for straight away would rest on nothing that says what a good one does; the second '
         'ask says that an answer is good as far as it does what was worked out, and no further. This step '
         "is one of the model's choices and is not forced: it earns a small share of credit once the checks "
         'are written, and an answer put together while no column check is in use has no score and counts '
         'nothing. The purpose is then given to every child Episode, so that each searches and writes for '
         'the same end. Three things keep such a score honest. Each check carries the words of the task it '
         'follows from, and code uses it only if those words stand in the task as it was given, here the '
         'request, the caption and the title and abstract of every paper; a check without them is kept and '
         'shown, and counts for nothing unless a later change, carried by words from the papers, adds it. A '
         'check names no particular answer, so it can be asked of any that is tried. A yes must be shown: it '
         "carries the source's own words, and counts only when code finds them in what was shown of that "
         'source: its entry, the words its facts rest on, and the pages read of it. Checks that only read '
         'the answer as a whole, with no source to show a yes by, are answered and shown to the model to '
         'steer its next choice, and are no part of the score. Where the request does state what makes the '
         'answer good, score by that and leave this step out.',
 'seen_in': (('episodes/choose_columns/task.py',
              '_say_purpose makes the two asks in turn; PURPOSE_ASK and SCORING_ASK are their words; '
              "_scoring_form looks for each check's words in the task; _shown_form counts a yes only when "
              'its words are found'),
             ('episodes/choose_columns/messages/internal_summary.py',
              'scoring_course keeps the checks whose words stand in the task as the starting scoring, and '
              '_scored uses the share of checks shown'),
             ('episodes/choose_columns/messages/read_from_parent.py',
              "the statement: the one text a check must rest on, the request and caption with every paper's "
              'title and abstract'),
             ('episodes/choose_columns/messages/msg_to_child.py',
              'the purpose goes down to both children, and the checks in use to the one that fills columns'),
             ('episodes/choose_columns/fill_cells/task.py',
              'the check step has the same checks answered of each column as it is filled, a yes shown in '
              'the same way')),
 'leads_to': (('episodes/lessons/choose_columns/criteria_that_change_during_a_run_are_pulled_to_where_they_started.py',
               'What happens when the Episode wants to change these checks later.'),
              ('episodes/lessons/answer_question/find/never_code_that_looks_for_words_to_decide_what_counts.py',
               'Why code checks here only that words were copied, and leaves what they show to a reading.'),
              ('judging/lessons/judging/judge_file/judging_a_file_as_the_hidden_judge.py',
               'The other way to score what nobody spelled out: a stand-in for the judge the answer will '
               'meet.'))}
