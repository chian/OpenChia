LESSON = {'topic': "Reducing a record to exactly the fields that make up the claim of a reference's identity: its "
          'identifier, full length and sequence digest',
 'use_when': 'an Episode compares what a request states about a reference with what a selected retained '
             'document holds, and must compare the same fields on both sides and nothing the document '
             'happens to carry besides',
 'files': ('task.py',),
 'says': "extract_vdb_reference_identity_claim(record) returns a deep copy of the fields ('identifier', "
         "'full_length', 'sequence_sha256') of a record, and nothing else. It raises ContractError "
         '(native_blast_utility_supplied_binding_conflict) when the record is not an object or lacks one of '
         'them. The same function is applied to the values written in the request (the identity a member '
         'binding states for a reference or a whole-genome sequence) and to the record found at the pointer '
         'of a selected document, so that authenticate_vdb_utility_context can compare the two as whole '
         'claims; a value is accepted or refused as a whole, never in part.'}
