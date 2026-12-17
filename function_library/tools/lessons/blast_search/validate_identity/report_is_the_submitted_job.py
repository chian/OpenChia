LESSON = {'topic': 'Checking that a returned BLAST report answers the job that was submitted',
 'use_when': 'an Episode has parsed a report fetched for a job and must make sure it is the report of the program '
             "and the query it submitted, not another job's",
 'files': ('task.py',),
 'says': "validate_identity(parsed, request) takes document()'s result and a request holding 'algorithm', "
         "'subject_ref' and 'query_length', and returns nothing when they agree; otherwise it raises ValueError: "
         "'blast_program_conflicts_with_selected_search' when the report's program is not the algorithm, "
         "'blast_query_title_conflicts_with_submitted_subject' when the first word of the query title is not "
         "subject_ref, 'blast_query_length_conflicts_with_submitted_subject' when the query length differs. The "
         'title and the length are checked only when the report gives them. The query id and the database name are '
         'deliberately not compared, because the service may give the query a generated id (Query_1) and may resolve '
         'the database name nt to core_nt; a report is not rejected for those.',
 'shows': 'import json\n'
          'from function_library.tools.blast_search import document, validate_identity\n'
          "report = {'BlastOutput2': [{'report': {'program': 'blastp', 'results': {'search': {'query_title': 'q1 x', "
          "'query_len': 10, 'hits': []}}}}]}\n"
          'parsed = document(json.dumps(report).encode())\n'
          "validate_identity(parsed, {'algorithm': 'blastp', 'subject_ref': 'q1', 'query_length': 10})\n"
          'try:\n'
          "    validate_identity(parsed, {'algorithm': 'blastn', 'subject_ref': 'q1', 'query_length': 10})\n"
          'except ValueError as error:\n'
          "    assert str(error) == 'blast_program_conflicts_with_selected_search'",
 'runs': 'python'}
