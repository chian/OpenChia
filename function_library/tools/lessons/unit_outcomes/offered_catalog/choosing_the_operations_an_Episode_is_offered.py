LESSON = {'topic': 'The part of a registry the Episode is offered: the whole catalog, or the named subset',
 'use_when': 'an Episode is started with a commission that may name which operations it gets, and the catalog shown '
             'to its model must be exactly those, failing loudly if a named operation does not exist',
 'files': ('task.py',),
 'says': 'offered_catalog(catalog, selected=None) takes a mapping of name to contract. With selected None it gives a '
         'copy of the whole mapping; with a list or tuple of names it gives only those, in the order named and each '
         'once. A catalog that is not a mapping, a selection that is not a list or tuple (a string counts as not), '
         'or a name the catalog lacks raises ContractError (offered_catalog_requires_a_catalog_mapping, '
         'offered_catalog_selection_must_be_a_list, offered_tool_not_in_catalog with the missing names listed). It '
         'drops nothing quietly, so an Episode never believes it has an operation it was not given. Use it as the '
         "one place where the commission's tools become the offered catalog. No fixed numbers.",
 'shows': 'from function_library.tools.unit_outcomes import offered_catalog\n'
          "catalog = {'a': {'name': 'a'}, 'b': {'name': 'b'}}\n"
          "assert list(offered_catalog(catalog, ['b', 'a', 'b'])) == ['b', 'a']\n"
          'assert offered_catalog(catalog) == catalog',
 'runs': 'python'}
