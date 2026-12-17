LESSON = {'topic': 'What an Episode that chooses operations for another is shown of each: name, description and resource, not '
          'the instructions',
 'use_when': 'one Episode picks which operations another Episode will be given, and must choose from a short row for '
             'each operation rather than its whole manual',
 'files': ('task.py',),
 'says': 'parent_view(rows) gives, for each full tool information row, only name, description and resources; the '
         'instructions are left out. The chooser reads these short rows and answers with selectors (name and '
         'resources), and the full row, instructions included, is looked up later from the selector, so the '
         'instructions reach only the Episode that is given the operation and the chooser never has to read every '
         'manual to choose. It raises KeyError for a row lacking one of the three fields; it filters nothing and '
         'does not rank. Use it where a choice among many operations is made from descriptions; where the chooser '
         'needs the instructions to decide, show it the full rows instead. No fixed numbers.',
 'shows': 'from function_library.tools.tool_information import parent_view\n'
          "full = [{'name': 'public.x', 'description': 'd', 'resources': 'api', 'instructions': 'long manual'}]\n"
          "assert parent_view(full) == [{'name': 'public.x', 'description': 'd', 'resources': 'api'}]",
 'runs': 'python'}
