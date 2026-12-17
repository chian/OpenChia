LESSON = {'topic': "Reading the original retained bytes to show that a context's claims are true, and returning the "
          'proof',
 'use_when': 'an Episode holds the bytes of the selected documents, lists, alias files and database '
             'manifests of a captured job and the context built from its request, and must show that each '
             'claim of the context is what those bytes say',
 'files': ('task.py',),
 'says': 'authenticate_vdb_utility_context(capture, context=, contents_by_occurrence=) is where original '
         "bytes are read: each needed occurrence's bytes must match its recorded size and digest "
         '(input_identity_mismatch otherwise), each database manifest read from its bytes must equal the '
         'manifest the job holds, each claim whose origin is a selected document is extracted again from '
         "that document with the extractor of its kind and must equal the request's claim (compared as JSON, "
         'so true and 1 are different), each list is read into entries with byte positions, and each '
         'declared dependency must be found where its declaration says (a selected JSON row, or a token of a '
         'directive row of an alias file). It returns a proof that passed, with its documents, provenance, '
         'lists and dependencies, after validating it with validate_vdb_context_authentication. Use it once, '
         'where the bytes are available; every later reader checks the frozen proof with the validate '
         'functions.'}
