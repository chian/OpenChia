LESSON = {'topic': 'ScientificToolLibrary: a catalog of tools frozen to a directory, so that a run reads the same tools '
          'however the published catalog changes',
 'use_when': 'a run must use a fixed set of tools, each with its contract and its instructions, and later edits of '
             'the published catalog must not change that run',
 'files': ('task.py',),
 'says': 'ScientificToolLibrary.freeze(directory, catalog=..., resource_catalogs=None) checks every entry (a name, '
         'an input schema, an optional description and instructions, and one resource kind each: api, local or hpc), '
         'writes one digest-checked index.json of the tools, their information rows and resource contracts, and '
         'returns the library. Freezing exists so that a run reads a frozen copy of its libraries and a later edit '
         'of the published one cannot change the run: freezing a directory that already holds a library returns it '
         "when the catalog is the same and raises ValueError('scientific_tool_catalog_changed') when it is not, and "
         "opening a copy whose file no longer matches its digest raises 'scientific_tool_snapshot_changed'. "
         'parent_tool_info() gives the rows a parent is shown (name, description, resource kind); '
         'resolve_tool_info(selection) turns name-and-resource rows into the full rows with the frozen instructions '
         "and refuses an unknown tool; resolve_invocations(selection) gives each selected tool's contract with its "
         'instructions, which is what an Episode binds as its callable tools, and passing available_catalog also '
         'refuses a tool whose contract in the running registry differs from the frozen one. '
         'retrieve_literal_test(investigation) is a test retrieval only: it returns the rows that share a word, '
         "other than a small list of stop words, with a tool's name or description, and promises no relevance, "
         'completeness or quota.'}
