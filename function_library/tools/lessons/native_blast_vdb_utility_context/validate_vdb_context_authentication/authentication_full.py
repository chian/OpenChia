LESSON = {'topic': 'Checking a proof of authentication against the whole original capture',
 'use_when': 'an Episode receives a proof that a context was authenticated, holds the original capture, and '
             'must confirm that the proof describes this capture and not another',
 'files': ('task.py',),
 'says': 'validate_vdb_context_authentication(value, capture=, context=) first applies '
         "validate_vdb_context_authentication_shape, then requires the context's operation to be the "
         "capture's, rebuilds the whole qualified context from the capture and requires it to equal the one "
         'given (the supplied context is not trusted as the source of original facts), and requires the '
         "proof's bundle reference, request digest, document rows, provenance rows, list rows (occurrence, "
         'grammar, digest, size), dependency rows and the values of each list (the selected database list, '
         "the entry batch, and each dependency's entry) to equal what the capture and request give. It "
         'returns the proof and raises ContractError on the first difference. Use it where the capture is '
         'held; where it is not, the shape check is all that can be done.'}
