LESSON = {'topic': 'The JSON schema of the request that says where each claim about a sequence-archive search job '
          'came from',
 'use_when': 'an Episode must check or build the request that tells a later check where each biological '
             'claim about the selected datasets, entries, reads, references and samples can be found, and '
             'which database files it may open',
 'files': ('task.py',),
 'says': 'vdb_utility_context_request_schema() returns a fresh copy of the schema of the request. The '
         'request lists the selected documents (each addressed as a database manifest, a metadata manifest '
         'or a preparation sidecar of a named database), the source inputs, entry identifier bindings, '
         'member bindings and sample links, the dependency databases, the database lists with the grammar '
         "each is read by, and the declared dependencies. Each claim carries an origin: either 'request' "
         "(its values are given in the request itself) or 'selected_json' (a document key and a JSON pointer "
         'into one of the selected documents); a sample link may also point at a sample of a dataset record. '
         'Use it as the schema of the request field of a job; the request is only a statement of where '
         'claims can be found, and validate_vdb_utility_context_request and authenticate_vdb_utility_context '
         'are what check it. Its patterns (non-empty text without whitespace for keys, 64 hexadecimal '
         'characters for digests, a JSON pointer for pointers) define what a well-formed key, digest and '
         'pointer are and take no decision from an Episode.',
 'shows': 'from function_library.tools.native_blast_vdb_utility_context import '
          'vdb_utility_context_request_schema\n'
          'schema = vdb_utility_context_request_schema()\n'
          "assert schema['properties']['documents']['type'] == 'array'\n"
          "schema['properties'].pop('documents')\n"
          "assert 'documents' in vdb_utility_context_request_schema()['properties']",
 'runs': 'python'}
