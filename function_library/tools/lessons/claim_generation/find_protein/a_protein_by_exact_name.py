LESSON = {'topic': 'Finding one protein by its exact name, reviewed entries first',
 'use_when': 'checking that a protein a model named is a real database entry before it is written into a record',
 'files': ('task.py',),
 'says': 'find_protein(store, name) makes one UniProt search for entries whose gene or protein name matches, then '
         'returns (source record, entry, the name as UniProt spells it) for the first entry, reviewed entries first, '
         'one of whose names is exactly name, case apart; it returns None when none is. The spelling given back is '
         'the name to use from then on, so a record never holds text a model wrote. A failing service is asked '
         'again; other failures raise.'}
