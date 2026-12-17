LESSON = {'topic': "Reducing a record to exactly the fields that make up the claim of an entry's identifier: "
          'namespace, value and version',
 'use_when': 'an Episode compares what a request states about a identifier with what a selected retained '
             'document holds, and must compare the same fields on both sides and nothing the document '
             'happens to carry besides',
 'files': ('task.py',),
 'says': "extract_vdb_identity_claim(record) returns a deep copy of the fields ('namespace', 'value', "
         "'version') of a record, and nothing else. It raises ContractError "
         '(native_blast_utility_supplied_binding_conflict) when the record is not an object or lacks one of '
         'them. The same function is applied to the values written in the request (the identifier an entry '
         'binding states for a selected entry) and to the record found at the pointer of a selected '
         'document, so that authenticate_vdb_utility_context can compare the two as whole claims; a value is '
         'accepted or refused as a whole, never in part.',
 'shows': 'from function_library.tools.native_blast_vdb_utility_context import extract_vdb_identity_claim\n'
          "record = {'namespace': 'ncbi', 'value': 'SRR1', 'version': '1', 'extra': 'dropped'}\n"
          "assert extract_vdb_identity_claim(record) == {'namespace': 'ncbi', 'value': 'SRR1', 'version': "
          "'1'}",
 'runs': 'python'}
