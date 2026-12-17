LESSON = {'topic': 'Taking a whole number out of a native report only when it really is one',
 'use_when': 'an Episode reads a length, an ordinal or a taxon id from a parsed report and must not let a missing, '
             'text, boolean or too-small value pass as a number',
 'files': ('task.py',),
 'says': 'integer(value, name, minimum=0) returns value when it is an int (a boolean is not) at or above minimum, '
         "and otherwise raises ValueError('blast_invalid_' + name), so the failing field is named in the code. Pass "
         'minimum=1 for a length or an id that cannot be 0. The default minimum of 0 only rules out negative counts '
         'and positions.',
 'shows': 'from function_library.tools.blast_search import integer\n'
          "assert integer(3, 'hit_length', minimum=1) == 3\n"
          'try:\n'
          "    integer(True, 'hit_length')\n"
          'except ValueError as error:\n'
          "    assert str(error) == 'blast_invalid_hit_length'",
 'runs': 'python'}
