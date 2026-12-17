LESSON = {'topic': 'The claims of a candidate annotation: one set path, called once per annotation, writing only looked-up '
          'names',
 'use_when': 'turning a candidate annotation of a protein into checkable statements (binds, catalyzes, transports '
             'one named molecule) for evidence Episodes to test, when the molecules must be real database entries '
             'and not text a model wrote',
 'files': ('task.py',),
 'says': 'generate_claims(store, model, operation_key, *, annotation, rivals, subject_ref, organism=None) is a set '
         'workflow with no iteration, and a caller needs to know nothing but the claims: first one UniProt search of '
         'what the public record states about proteins of the annotation (within the organism when it is known, '
         'since a name such as "capsid protein" is carried by unrelated organisms), then one model call that reads '
         'the annotation, what was found, the organism and the rivals and writes every claim it knows of (the claims '
         'that set the annotation apart from its rivals first) and the name the literature uses, then a lookup of '
         'every molecule. A claim is written only when its molecule is found by lookup, a protein in UniProt, a '
         'small molecule in ChEBI, so every name in a record is a looked-up name; a molecule not found drops its '
         'claim and is counted in not_found. The model is asked for every claim it knows because the list it writes '
         'differs from call to call. A claim that the protein binds itself is kept: the molecule is the looked-up '
         'protein of the same name. It writes the sources of the lookups, one reference record for the subject under '
         'the annotation (carrying the protein name, so that an evidence head searches under that name and compares '
         "the result with the subject's own sequence), one reference per admitted molecule, one hypothesis record "
         'per claim, and one trace source record (provider TRACE_PROVIDER) holding what was read, answered and '
         'written, which tells an Episode which annotations already have claims. It returns a completed result with '
         'the claims, how many were proposed and how many were not found. It raises ValueError for a subject that is '
         'not a protein, and raises when a lookup fails for a reason other than the service being unavailable. A '
         'lookup whose service fails (no answer, status 429 or 500 and above) is asked again, waiting 10 seconds, '
         'doubled each time up to 300: this only spaces the tries of a failing service and decides nothing for an '
         'Episode. The page sizes (25 UniProt entries, 10 ChEBI entries) are the sizes the clients of those services '
         'read; no decision turns on them.'}
