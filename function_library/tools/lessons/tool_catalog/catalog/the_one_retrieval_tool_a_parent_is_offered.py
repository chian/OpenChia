LESSON = {'topic': 'catalog: the single tool a parent Episode is offered to look up the tools it can commission',
 'use_when': 'a parent Episode must be offered a way to ask which tools exist for an investigation before it '
             "commissions one, without being shown the tools' instructions",
 'files': ('task.py',),
 'says': 'catalog() returns a list of one tool entry, process.tools, with one required string field, investigation. '
         'Its description says what it is: it retrieves the operation information for the investigation (name, '
         'description and one resource kind for each row), the host supplies the matching frozen instructions and '
         'the actual invocation contract, descriptions and instructions are never composed by the caller, and the '
         'retrieval does no scientific work and launches nothing.',
 'shows': 'from function_library.tools.tool_catalog import catalog\n'
          'entry = catalog()[0]\n'
          "print(entry['name'], sorted(entry['input_schema']['properties']))",
 'runs': 'python'}
