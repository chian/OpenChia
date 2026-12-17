LESSON = {'topic': "Reducing a record to exactly the fields that make up the claim of a read's identity: its native "
          'name, spot and index',
 'use_when': 'an Episode compares what a request states about a read with what a selected retained document '
             'holds, and must compare the same fields on both sides and nothing the document happens to '
             'carry besides',
 'files': ('task.py',),
 'says': "extract_vdb_read_identity_claim(record) returns a deep copy of the fields ('native_read_name', "
         "'spot_id', 'read_index') of a record, and nothing else. It raises ContractError "
         '(native_blast_utility_supplied_binding_conflict) when the record is not an object or lacks one of '
         'them. The same function is applied to the values written in the request (the identity a member '
         'binding states for a read) and to the record found at the pointer of a selected document, so that '
         'authenticate_vdb_utility_context can compare the two as whole claims; a value is accepted or '
         'refused as a whole, never in part.'}
