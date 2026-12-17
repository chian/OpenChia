LESSON = {'topic': 'The UniProt search text for one annotation, within the organism when known',
 'use_when': 'searching a protein database for the entries of a candidate annotation, as a protein name or as a '
             'profile family, and narrowing to the organism the protein is from',
 'files': ('task.py',),
 'says': 'annotation_query(annotation, organism=None) gives the search text: for a profile family, the reviewed '
         'entries cross-referenced to its Pfam accession without the version; otherwise the entries of that protein '
         'name, quoted. When the organism is known (its NCBI taxon_id) the search is narrowed to that taxon and '
         'everything below it, because a name such as "capsid protein" is carried by the proteins of many unrelated '
         'organisms and only the organism says which are meant. A double quote in a name is replaced by a space.',
 'shows': 'from function_library.tools.claim_generation import annotation_query\n'
          '\n'
          "assert annotation_query({'vocabulary': 'profile_family', 'identifier': 'PF00001.5'}) == "
          "'(xref:pfam-PF00001) AND (reviewed:true)'\n"
          "query = annotation_query({'vocabulary': 'protein_name', 'name': 'ParB'}, {'taxon_id': 1234})\n"
          'assert query == \'(protein_name:"ParB") AND (taxonomy_id:1234)\'',
 'runs': 'python'}
