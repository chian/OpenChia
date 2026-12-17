LESSON = {'topic': "Checking that a request about a sequence-archive job agrees with the job's own operation and "
          'databases',
 'use_when': 'an Episode accepts a request that says where claims about datasets, entries, members, samples '
             'and dependencies come from, and must refuse one that contradicts the operation it is attached '
             'to, before any file is read',
 'files': ('task.py',),
 'says': 'validate_vdb_utility_context_request(value, job=) copies the request as finite JSON, checks it '
         'against the request schema, and then against the job: unique database keys with valid database '
         'operands, unique document keys, unique list keys naming different files, every non-request origin '
         'naming a requested document, source inputs equal in order, ordinal, kind, value and native path to '
         "the operation's database selection, entry bindings equal to the operation's entry selectors, a "
         'whole-reference selection having a sequence-run dataset, unique member binding keys whose datasets '
         'exist, read identity only on read members and reference identity only on reference or wgs_sequence '
         "members, and every member's sample key resolving to one agreed link. Declared dependencies must "
         'have unique ordinals, a known database and native path, a list reference exactly when they come '
         'from a dblist or vdblist file, and an origin that fits their source. It returns the copy and '
         'raises ContractError (a native_blast_utility_ code) on the first disagreement. It reads no file; '
         'whether the claims are true is for authenticate_vdb_utility_context. Use it where the job is built '
         'and again wherever a saved job is read.'}
