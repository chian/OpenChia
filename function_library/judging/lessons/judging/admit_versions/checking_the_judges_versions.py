LESSON = {'topic': "The check that admits the stand-in judge's versions of what it would check",
 'use_when': "a designer wires the ask that writes the judge's yes-or-no questions, or needs the check of a "
             'reply that holds versions of questions',
 'files': ('task.py',),
 'says': 'admit_versions is the check, the admit argument of ask_model, for the reply of the questions ask, '
         'and versions_of already uses it with QUESTIONS_FORM, so an Episode calls judge_file and does not '
         'wire it. It takes the reply and returns every version given as {"questions": [...]}, each question '
         'with its spaces made single; questions that are not text or are empty are dropped, and nothing '
         "else is cut. A reply with no version raises Rejection('missing_part', 'versions', ...), and a "
         "version left with no question raises Rejection('malformed_part', 'versions', ...), so the ask's "
         'caller is told what to give instead.',
 'shows': 'from function_library.judging.judging import admit_versions\n'
          'from function_library.model_asking.model_asking import Rejection\n'
          '\n'
          'assert admit_versions({"versions": [{"questions": ["  Is  it  long? ", "", "Has a title?"]}]}) == '
          '[{"questions": ["Is it long?", "Has a title?"]}]\n'
          'try:\n'
          '    admit_versions({"versions": []})\n'
          'except Rejection as refused:\n'
          '    assert refused.code == "missing_part"\n'
          'else:\n'
          '    raise AssertionError("an empty list of versions was admitted")',
 'runs': 'python',
 'leads_to': (('judging/lessons/judging/versions_of/versions_in_one_reply_as_many_as_judges_differ.py',
               'why the form this check admits sets no ceiling on versions or questions and every version is '
               "kept: how many there are is the stand-in's judgment, and the sheet's spread is what keeps it "
               'honest'),
              ('model_asking/lessons/model_asking/ask_model/asking_with_a_form_and_a_check.py',
               'how a form and its check are made to agree and given to ask_model, and what a go does with a '
               'Rejection such as the ones this check raises'),
              ('judging/lessons/judging/versions_of/what_the_judge_would_check.py',
               'the ask whose reply this check admits: what it is shown, and why its versions are made once '
               'and kept for the run'))}
