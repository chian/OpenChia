LESSON = {'topic': 'The things to fix in a gene finding request, found before anything runs',
 'use_when': 'a model asks for genes to be found on a held sequence and the request must be checked, with the '
             'choices that would fix it, before a unit is made',
 'files': ('task.py',),
 'says': 'check_prodigal_request(request, sequences=..., lengths=...) takes searched_ref and code and gives back '
         'problems (field, code, and what to choose from); an empty list means the request can run. It tests that '
         'the searched sequence is of DNA letters (the finder reads no other, U included), and that the code is one '
         "the mode given by the sequence's length can use (MODE_CODES: the pre-trained models take 4 and 11, read "
         'from the installed package; training takes the translation tables the package lists, both kept to the '
         "tables Biopython holds). The caller's schema has already bound each field to its set; this check says what "
         'the schema cannot, that the code depends on the length.'}
