LESSON = {'topic': 'Following a path of keys and positions into what a report found',
 'use_when': 'a piece of found must be read at the place row_forms or a report names',
 'files': ('messages/read_from_child.py',),
 'says': 'value_at(value, at) steps into value by each key or list position of at in turn and returns what stands '
         'there, or None when a step has no such key or position or the value cannot be indexed. It is plumbing for '
         "needs_answered and read_report; a designer's own files would not normally call it.",
 'shows': 'from function_library.reports.report_reading import value_at\n'
          'assert value_at({"a": [{"b": 5}]}, ["a", 0, "b"]) == 5\n'
          'assert value_at({"a": 1}, ["x"]) is None',
 'runs': 'python'}
