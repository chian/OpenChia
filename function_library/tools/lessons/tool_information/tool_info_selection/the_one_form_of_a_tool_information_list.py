LESSON = {'topic': 'The one checked form of a list of tool information rows, as a selection or as full rows',
 'use_when': 'a list naming operations an Episode may be given (by name and kind of resource, or with their '
             'description and instructions) crosses from a model, a record or a catalog builder, and every reader '
             'must see the same checked form',
 'files': ('task.py', 'goal.py'),
 'says': 'tool_info_selection(value) takes a list whose rows are mappings and gives back deep copies of them in the '
         'same order, or raises ValueError. A row is either a selector, exactly {name, resources}, or full, exactly '
         '{name, resources, description, instructions}; name and every text field are non-empty strings and '
         'resources is one of api, local or hpc (RESOURCE_KINDS). Two rows with the same name and resources raise '
         'scientific_child_tool_info_duplicate; any other fault raises scientific_child_tool_info_invalid. The same '
         'name may appear once for each kind of resource, since a tool may be offered through more than one. Use it '
         'wherever such a list is accepted, so that a selector list and a full list are checked by one function: the '
         'catalog builder checks the rows it makes with it, and a selection saved in a record is checked with it and '
         'must then be full. There are no fixed numbers in it.',
 'shows': 'from function_library.tools.tool_information import tool_info_selection\n'
          "rows = tool_info_selection([{'name': 'public.x', 'resources': 'api'}, {'name': 'public.x', 'resources': "
          "'local'}])\n"
          "assert [row['resources'] for row in rows] == ['api', 'local']\n"
          'try:\n'
          "    tool_info_selection([{'name': 'a', 'resources': 'api'}, {'name': 'a', 'resources': 'api'}])\n"
          'except ValueError as error:\n'
          "    assert str(error) == 'scientific_child_tool_info_duplicate'",
 'runs': 'python'}
