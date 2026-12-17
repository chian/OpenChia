LESSON = {'topic': 'Reducing full tool information rows to their selectors, checked',
 'use_when': 'a list of full tool information rows (or any rows that carry a name and a kind of resource) must be '
             'turned into the plain list of what they select, with the same checking as any other selection',
 'files': ('task.py',),
 'says': 'selectors(value) takes a list of mappings that each hold at least name and resources and no field beyond '
         'the four of a full row (name, resources, description, instructions), keeps only name and resources from '
         'each, and passes the result through tool_info_selection, so the duplicates and invalid kinds of resource '
         'are refused as there. A row lacking name or resources, or holding another field, raises '
         'scientific_child_tool_info_invalid. It gives back selectors; it does not look anything up, so a selector '
         'names an operation without saying that it is available. No fixed numbers.',
 'shows': 'from function_library.tools.tool_information import selectors\n'
          "full = [{'name': 'public.x', 'description': 'd', 'resources': 'api', 'instructions': 'i'}]\n"
          "assert selectors(full) == [{'name': 'public.x', 'resources': 'api'}]",
 'runs': 'python'}
