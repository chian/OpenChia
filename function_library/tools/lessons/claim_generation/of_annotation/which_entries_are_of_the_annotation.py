LESSON = {'topic': 'Keeping only the entries of a search that are of the annotation',
 'use_when': 'a search of a database by name matches loosely and only the entries that really carry the name should '
             'be read',
 'files': ('task.py',),
 'says': 'of_annotation(rows, annotation) gives back every row when the annotation is a profile family (the search '
         'was by its cross-reference, so each entry is of it), and otherwise only the rows one of whose names (gene, '
         "full, short, alternative) is exactly the annotation's name, case apart. A search by protein name matches "
         'loosely: a name such as "hypothetical protein" returns many unrelated entries that carry those words in a '
         'synonym, and reading those would put statements of other proteins in front of the model. If no entry '
         'carries the name the result is empty and the model is shown no database statements.',
 'shows': 'from function_library.tools.claim_generation import of_annotation\n'
          '\n'
          "rows = [{'genes': [{'geneName': {'value': 'parB'}}]}, {'genes': [{'geneName': {'value': 'parBx'}}]}]\n"
          "assert of_annotation(rows, {'vocabulary': 'protein_name', 'name': 'PARB'}) == rows[:1]\n"
          "assert of_annotation(rows, {'vocabulary': 'profile_family', 'name': 'x'}) == rows",
 'runs': 'python'}
