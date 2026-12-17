LESSON = {'topic': 'Checking the closed form of the statements that a searched database is a named population, and copying it '
          'unchanged',
 'use_when': 'an Episode is handed statements that the database a search ran against is the same as a named '
             'population with a count of its members, and must make sure the form is exactly right before using them',
 'files': ('task.py',),
 'says': 'validate_blast_database_population_context(context) copies the context (finite JSON only) and checks that '
         'it has exactly the fields schema, search_key and associations, that each association has exactly its '
         'closed set of fields with the right kinds (text where text is required, 64 hex digits for a digest, a JSON '
         'pointer, none or a record), and returns the copy. Any structural fault raises '
         "ValueError('blast_database_population_context_fields_invalid'); a value that is wrong in its content is "
         'not caught here. The value inside an assertion or a census record is left as it came, so qualification can '
         'find and name what is wrong with it. An empty list of associations is valid.',
 'shows': 'from function_library.tools.blast_database_population_associations import '
          'validate_blast_database_population_context\n'
          "key = {'artifact_key': 'r.json', 'member_ordinal': None, 'report_index': 0, 'search_pointer': "
          "'/BlastOutput2/0/report/results/search'}\n"
          "context = validate_blast_database_population_context({'schema': 'blast_database_population_context', "
          "'search_key': key, 'associations': []})\n"
          "assert context['associations'] == []",
 'runs': 'python'}
