LESSON = {'topic': 'tool_names: a list of tool names that is checked to be non-empty strings with no repeats',
 'use_when': 'a selection of tools handed to an Episode, or read from a stored catalog, must be sure to name each '
             'tool once',
 'files': ('task.py',),
 'says': 'tool_names(value) returns a copy of the list when it is a list of non-blank strings with no name twice, '
         "and raises ValueError('scientific_selected_tools_invalid') otherwise. It checks the shape of the names "
         'only; whether a name is in a catalog is checked when the library resolves it.',
 'shows': 'from function_library.tools.tool_catalog import tool_names\n'
          "print(tool_names(['kraken2_classify', 'vitap_assign']))",
 'runs': 'python'}
