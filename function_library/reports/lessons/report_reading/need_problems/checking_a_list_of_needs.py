LESSON = {'topic': 'Checking the list of needs a parent asks of a child Episode',
 'use_when': 'a parent builds a child Episode and says what it needs back, as a list of needs, before the '
             'design is accepted',
 'files': ('messages/read_from_child.py', 'goal.py'),
 'with': ('admitted_needs',),
 'says': 'need_problems(needs, measures) returns a list of sentences, one for each reason the list of needs '
         'cannot be used, and an empty list when it can. Each need is an object with the text parts name, '
         'what and for, and may carry measure, which must be one of the names in measures. A need name is a '
         "letter followed by letters, digits and underscores, it may not repeat another need's name, and it "
         'may not be settle, for, asked or given, which every message carries as its own. A part beyond '
         'those is no problem, it is simply not kept. Use it to check a request before building, and put '
         'each sentence back to whoever wrote the needs.',
 'shows': 'from function_library.reports.report_reading import need_problems\n'
          'needs = [{"name": "scores", "what": "the accuracy", "for": "to decide", "measure": "accuracy"}]\n'
          'assert need_problems(needs, ["accuracy"]) == []\n'
          'assert need_problems(needs, ["recall"])\n'
          'assert need_problems([], ["accuracy"])\n'
          'assert need_problems([{"name": "given", "what": "x", "for": "y"}], [])',
 'runs': 'python',
 'leads_to': (('reports/lessons/report_reading/need_problems/each_need_says_what_it_is_for.py',
               'why a need must say what the parent will do with it, what a parent should ask for and leave '
               'out, and which kind of answer a need with a measure and one without each fit'),)}
