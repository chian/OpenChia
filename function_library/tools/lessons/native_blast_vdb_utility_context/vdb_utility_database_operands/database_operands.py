LESSON = {'topic': 'All the databases a sequence-archive job reads: its own and the ones its request adds as '
          'dependencies',
 'use_when': 'an Episode needs the full list of databases a job touches, those it names and those only its '
             'request brings in, before addressing a file or building a binding',
 'files': ('task.py',),
 'says': "vdb_utility_database_operands(job) returns a deep copy of the job's databases followed by the "
         'dependency databases of its vdb_context_request, so that changing the result changes nothing in '
         'the job. Every address, binding and check of this module goes through this one list, and the '
         'database keys in it must be unique (validate_vdb_utility_context_request refuses a repeat). Use it '
         'wherever a database key has to be resolved to its manifest and files.',
 'shows': 'from function_library.tools.native_blast_vdb_utility_context import '
          'vdb_utility_database_operands\n'
          "job = {'databases': [{'database_key': 'a'}], 'vdb_context_request': {'dependency_databases': "
          "[{'database_key': 'b'}]}}\n"
          'rows = vdb_utility_database_operands(job)\n'
          "assert [r['database_key'] for r in rows] == ['a', 'b']\n"
          "rows[0]['database_key'] = 'changed'\n"
          "assert job['databases'][0]['database_key'] == 'a'",
 'runs': 'python'}
