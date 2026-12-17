LESSON = {'topic': 'The things to fix in a translation request, found before anything runs',
 'use_when': 'a model asks for a coding feature call to be turned into its protein and the request must be checked '
             'against what is held before a unit is made',
 'files': ('task.py',),
 'says': 'check_translation_request(request, features=..., made=...) takes a request holding feature_ref and code '
         'and gives back a list of problems, one entry per problem (the field, a code, and where there is one what '
         'to choose from); an empty list means the request can run, and the caller rejects one with problems so no '
         'unit is made. It tests that the feature call is held, that it is a coding sequence, that its strand is + '
         'or - (a call with no strand has no reading direction), that its length is a multiple of three because the '
         'whole call is read in codons, that the genetic code is one the translation knows, and that the same '
         '(feature call, code) translation is not already made. The three is the codon length, not a setting. Use it '
         'ahead of translate_feature_call whenever a model chooses the feature call and the code.'}
