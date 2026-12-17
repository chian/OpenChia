LESSON = {'topic': 'Checking a saved proof of authentication against the context it belongs to, without the original '
          'bytes',
 'use_when': 'an Episode reads a saved proof that a context was authenticated, in a place where the original '
             'capture and files are no longer opened, and must still refuse a proof that does not fit its '
             'context',
 'files': ('task.py',),
 'says': 'validate_vdb_context_authentication_shape(value, context=) checks the proof against its schema '
         '(passed is true; digests, artifact references and occurrence ids in their forms), requires its '
         'context digest to equal the digest of the context given, and requires every document row and list '
         "row to agree with the context's occurrence of that id in artifact reference, digest and size, "
         'every provenance row to equal the pointer the context holds at that place and to be sourced as '
         "artifact_ or source_ as its namespace says, and every list entry to be in order, inside the file's "
         'size, of the length of its own value, and numbered by line and by token (one token a line unless '
         'the list is read by whitespace). It returns the copy. It proves nothing about the original bytes; '
         'that is validate_vdb_context_authentication, which needs the capture. Use this form where only the '
         'frozen proof and the context are held.'}
