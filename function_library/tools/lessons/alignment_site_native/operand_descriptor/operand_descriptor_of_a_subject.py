LESSON = {'files': ('task.py',),
 'says': 'operand_descriptor(store, reference, alignment_unit=, native_length=None) reads the subject record, checks '
         "its identity (and its library's, for a read subject), and returns its reference, length, unit, the "
         "alignment unit and its molecule (dna, rna or protein; anything else is 'unknown'). The length is the "
         "record's own for a reference with no stored sequence, and the store's subject length otherwise. When "
         'native_length is given and differs from the stored length it raises '
         "ContractError('site_operand_identity_conflict'), so a native result that speaks of a sequence of another "
         'length cannot be bound to this subject. Use it for the query and for the reference of an alignment whose '
         'sites are to be graded.',
 'topic': 'Operand descriptor of a subject',
 'use_when': 'describing one sequence an alignment relates, with its length, unit and molecule checked against the '
             'store'}
