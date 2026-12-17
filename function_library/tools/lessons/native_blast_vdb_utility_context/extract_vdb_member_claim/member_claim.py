LESSON = {'topic': 'Reducing a record to the claim about one member (read, reference or sequence) of a dataset',
 'use_when': 'an Episode compares what a request states about one member of a selected dataset with what a '
             'retained document holds, where the document may name the member either by a plain identifier '
             'or by a description object',
 'files': ('task.py',),
 'says': 'extract_vdb_member_claim(record) returns a deep copy of dataset_key, member_kind, '
         'member_identifier, relationship, read_identity, reference_identity and sample_key, plus '
         "native_identifier. The native identifier is the record's native_identifier or, when the record has "
         "a native_description, that description's 'id'; if both are given they must agree, and the result "
         'must be a non-empty text. A read identity or reference identity that is not None is itself reduced '
         'with extract_vdb_read_identity_claim or extract_vdb_reference_identity_claim. It raises '
         'ContractError (native_blast_utility_supplied_binding_conflict) for a missing field, a description '
         'without an id, two identifiers that disagree, or a missing identifier. Use it for both sides of a '
         'member comparison, so that either spelling of the identifier gives the same claim.',
 'shows': 'from function_library.tools.native_blast_vdb_utility_context import extract_vdb_member_claim\n'
          "record = {'dataset_key': 'd', 'member_kind': 'read', 'member_identifier': 'm1', 'relationship': "
          "None, 'read_identity': None, 'reference_identity': None, 'sample_key': None, "
          "'native_description': {'id': 'SRR1.1'}}\n"
          'claim = extract_vdb_member_claim(record)\n'
          "assert claim['native_identifier'] == 'SRR1.1' and 'native_description' not in claim",
 'runs': 'python'}
