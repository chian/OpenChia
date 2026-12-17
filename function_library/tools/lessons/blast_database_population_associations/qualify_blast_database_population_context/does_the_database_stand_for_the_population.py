LESSON = {'topic': 'Deciding whether stated facts let a searched database stand for a named population, with each reason that '
          'it cannot',
 'use_when': 'an Episode adjusts or weighs what a database search found by how common something is in the population '
             'the database stands for, and may do so only when sources it was given say the database is that '
             'population',
 'files': ('task.py',),
 'says': 'qualify_blast_database_population_context(context, normalized_result=, database_identity=, '
         'database_profile=) checks every association against the search, the selected database and the census and '
         "returns {'schema', 'search_key', 'status', 'association_results', 'reason_codes'}, with one status and "
         "list of reasons for each association and one for the whole. Status is 'available' when there are no "
         "reasons, 'unavailable' when every reason is only a missing fact (association missing, source record, "
         "selected database, release or scope), and 'incompatible' when any reason is a conflict between facts given "
         '(search key, source address, operand, manifest, population identity, census, or a report used as its own '
         "population source). An empty list of associations is 'unavailable' and grants nothing; an association "
         "whose assertion or census record is absent is 'unavailable', one whose record is invalid is "
         "'incompatible', and every association takes part, so one valid statement does not hide an unresolved one "
         'beside it. It states what the sources assert and measures nothing, and it leaves the older exact-name '
         "check of the database to the grader's own numbers. The database grader that calls it adds the reason codes "
         'to those it keeps for the database profile whenever associations were given and the status is not '
         "'available'; an empty list changes nothing there. It raises "
         "ValueError('blast_database_population_context_fields_invalid') if the search result handed in is "
         'malformed.',
 'shows': 'from function_library.tools.blast_database_population_associations import '
          'qualify_blast_database_population_context\n'
          "key = {'artifact_key': 'r.json', 'member_ordinal': None, 'report_index': 0, 'search_pointer': "
          "'/BlastOutput2/0/report/results/search'}\n"
          "context = {'schema': 'blast_database_population_context', 'search_key': key, 'associations': []}\n"
          "result = {'schema': 'blast_normalized_result', 'search': {}, 'native': {'sha256': 'a' * 64},\n"
          "    'source_locator': {'search_key': key, 'report_index': 0, 'pointer': key['search_pointer'], "
          "'member_ordinal': None, 'artifact_ref': 'a'}}\n"
          'relation = qualify_blast_database_population_context(context, normalized_result=result, '
          'database_identity=None, database_profile=None)\n'
          "assert relation['status'] == 'unavailable'\n"
          "assert relation['reason_codes'] == ['blast_database_population_association_missing']",
 'runs': 'python'}
