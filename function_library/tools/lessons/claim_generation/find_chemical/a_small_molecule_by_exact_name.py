LESSON = {'topic': 'Finding one small molecule in ChEBI by its exact name',
 'use_when': 'checking that a small molecule or ion a model named is a real database entry before it is written into '
             'a record',
 'files': ('task.py',),
 'says': 'find_chemical(store, name) searches ChEBI by name and returns (source record, accession as CHEBI:number, '
         'the name as ChEBI spells it) for the hit whose name is exactly name, case apart, or None. ChEBI answers a '
         'term that matches no compound with HTTP 404 and the detail "No compound matches"; that one answer is read '
         'as none found, and every other failure raises. A failing service is asked again.'}
