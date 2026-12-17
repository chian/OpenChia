LESSON = {'topic': 'Comparing two catalog entries by the part that decides what an operation accepts',
 'use_when': 'a catalog is checked again later against what is available now, and a different description or '
             'availability must not count as a changed operation but a different input schema must',
 'files': ('task.py',),
 'says': 'comparable_contract(entry) gives a copy of only the name and the input_schema of a catalog entry (a field '
         'the entry lacks is left out). Two entries whose comparable contracts are equal accept the same arguments, '
         'whatever their descriptions or instructions say in the context they were written for. The catalog uses it '
         'to refuse an operation whose schema has changed since the information was built and to let one whose only '
         'difference is wording pass. Use it wherever an operation chosen earlier is checked before it is run again. '
         'No fixed numbers.',
 'shows': 'from function_library.tools.tool_information import comparable_contract\n'
          "a = {'name': 'x', 'input_schema': {'type': 'object'}, 'description': 'one'}\n"
          "b = {'name': 'x', 'input_schema': {'type': 'object'}, 'description': 'another'}\n"
          'assert comparable_contract(a) == comparable_contract(b)',
 'runs': 'python'}
