LESSON = {'topic': 'Taking the needs as they are kept once they pass the check',
 'use_when': 'a list of needs has passed need_problems and is to be kept for the Episode being built',
 'files': ('messages/read_from_child.py',),
 'says': 'admitted_needs(needs) gives each need with name, what and for as stripped text, and its measure '
         'only when it names one. It does not check anything, so call need_problems first; it is the '
         "plumbing between that check and code_given, and a designer's own files would not normally call it.",
 'leads_to': (('reports/lessons/report_reading/code_given/requirements_written_once_by_code.py',
               'where the kept needs go next: code_given puts them under given on every run, the one form '
               'the parent, the child and the check before a run all read'),)}
