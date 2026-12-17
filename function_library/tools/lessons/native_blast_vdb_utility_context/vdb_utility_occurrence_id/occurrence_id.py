LESSON = {'topic': "The identity of one captured file of a job: the input's key, or a digest for everything else",
 'use_when': 'an Episode must refer to a captured input or database file by one name that stays the same '
             'wherever the capture is read',
 'files': ('task.py',),
 'says': 'vdb_utility_occurrence_id(capture, row) returns the input key for an input row, and for any other '
         "row the text native_blast_utility_occurrence_ followed by a digest of the capture's original "
         "bundle identity and of the row's direction, input key, database key, role, ordinal and original "
         'path. The same file of the same capture therefore always gets the same name, and a different file '
         'or capture gets a different one. Use it to link documents, lists, dependencies and database '
         'bindings to the occurrences of the context.',
 'shows': 'from function_library.tools.native_blast_vdb_utility_context import vdb_utility_occurrence_id\n'
          "capture = {'original_bundle': {'identity': 'bundle-1'}}\n"
          "assert vdb_utility_occurrence_id(capture, {'direction': 'input', 'input_key': 'list_a'}) == "
          "'list_a'\n"
          "row = {'direction': 'database', 'role': 'manifest', 'database_key': 'db', 'ordinal': 0, "
          "'original_path': 'x.json'}\n"
          'name = vdb_utility_occurrence_id(capture, row)\n'
          "assert name.startswith('native_blast_utility_occurrence_') and name == "
          'vdb_utility_occurrence_id(capture, dict(row))',
 'runs': 'python'}
