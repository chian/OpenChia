LESSON = {'files': ('task.py',),
 'says': 'reference_operands(store, alignment, body, molecule=) returns the descriptors of the query and the '
         'reference of an alignment, which must each name exactly one subject (else '
         "ContractError('site_operand_identity_conflict')). Each descriptor is made by operand_descriptor with the "
         "alignment unit 'aa' for protein and 'nt' otherwise, and the length each must have is the query_length or "
         'reference_length written in the native body. Use it for pairwise alignments, phmmer results and mapping '
         'rows, where the native result itself states the lengths of both sequences.',
 'topic': 'Operands of a reference alignment',
 'use_when': 'binding the query and the reference of a pairwise alignment to checked subjects of the store'}
