LESSON = {'topic': 'Taking a finite number (whole or fractional) out of a native report only when it really is one',
 'use_when': 'an Episode reads a score, an e-value or an identity from a parsed report and must not let a missing, '
             'text, boolean, infinite or not-a-number value pass',
 'files': ('task.py',),
 'says': 'scalar(value, name, minimum=None) returns value when it is an int or a float (a boolean is not) that is '
         "finite and, if a minimum is given, not below it; otherwise it raises ValueError('blast_invalid_' + name). "
         "It is integer()'s sibling for values that may be fractional. No upper bound is applied, and no bound is "
         'given by default.',
 'shows': 'from function_library.tools.blast_search import scalar\n'
          "assert scalar(0.5, 'evalue', minimum=0) == 0.5\n"
          'try:\n'
          "    scalar(float('inf'), 'evalue')\n"
          'except ValueError as error:\n'
          "    assert str(error) == 'blast_invalid_evalue'",
 'runs': 'python'}
