LESSON = {'files': ('task.py',),
 'says': "reference_source_operands(store, alignment, source) checks that the source record's saved operand_refs "
         "equal the alignment's query and then its reference, in that order, with a repeated sequence listed once. "
         "It raises ContractError('site_native_source_operands_unavailable') when the source keeps no operand "
         "references and ('site_native_source_operand_conflict') when they differ, and returns nothing otherwise. A "
         'new observation that merely carries a valid hash and equal lengths is not proof that it concerns the '
         'sequences the producer was run on, so use this check whenever the original producer retained its operands '
         '(pairwise and phmmer sources) before grading its sites.',
 'topic': 'Source operands must match alignment',
 'use_when': 'proving that the sequences an alignment names are those its source tool was run on'}
