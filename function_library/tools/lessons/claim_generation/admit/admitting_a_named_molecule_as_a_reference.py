LESSON = {'topic': 'Admitting a molecule a model named as a reference record only if lookup finds it',
 'use_when': 'a model proposes named molecules (proteins or small molecules) that must become records, and only '
             'entries found in a database may become records',
 'files': ('task.py',),
 'says': 'admit(store, name, kind) with kind "protein" or otherwise "chemical" looks the name up (find_protein or '
         'find_chemical) and, when found, writes and returns a reference record of the database entry (accession, '
         'label as the database spells it, and for a protein its sequence and length), or returns None when not '
         'found. The caller counts the Nones: generate_claims reports them as not_found, the claims that were '
         'proposed and not admitted.'}
