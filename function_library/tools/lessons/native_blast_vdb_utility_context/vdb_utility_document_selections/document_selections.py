LESSON = {'topic': 'Resolving each requested document to the exact retained file it is, with its recorded identity',
 'use_when': 'an Episode must name, for each document a request selects, which retained file of which '
             'database it is, so that exactly those bytes can be read and nothing else',
 'files': ('task.py',),
 'says': 'vdb_utility_document_selections(job) returns, for each document of the request, the row as written '
         'plus the address it resolves to: the database key, the role of the file (manifest, '
         'metadata_manifest, database_file, input_manifest or preparation_receipt), its original path and a '
         'copy of its recorded identity. It reads no file and discovers none: the address comes only from '
         'the manifest the job already holds. It raises ContractError with '
         'native_blast_utility_supplied_binding_conflict when the database key is unknown, a metadata '
         'manifest or file index is out of range, or a preparation sidecar is absent. Use it to learn which '
         'captured occurrences must be read for the documents.'}
