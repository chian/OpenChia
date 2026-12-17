LESSON = {'files': ('task.py',),
 'runs': 'python',
 'says': 'same_json(left, right) is True only when two values are equal JSON values of exactly the same types: '
         'strings, integers, booleans and None by ==, floats only when both are finite and equal, dicts only with '
         'string keys on both sides and the same keys, lists item by item. Tuples are read as lists first. So 1 and '
         '1.0 differ, True and 1 differ, and a NaN or infinity never equals anything. Use it wherever a stored '
         'result must be shown to be the very one recomputed from its native source, so that a loose comparison '
         'cannot let a changed record pass. It is plain code with no fixed number.',
 'shows': 'from function_library.tools.alignment_site_native import same_json\n'
          "print(same_json({'a': [1, 2.0]}, {'a': (1, 2.0)}), same_json(1, 1.0))",
 'topic': 'Exact json equality',
 'use_when': 'comparing two saved or recomputed JSON-like values exactly, with no numeric or key coercion'}
