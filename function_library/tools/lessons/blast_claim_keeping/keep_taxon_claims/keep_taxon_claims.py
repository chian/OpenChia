LESSON = {'topic': 'Keeping, from one graded sequence search, the claims of which taxa its hits name, for the organism side',
 'use_when': 'following the grading of a similarity search of a sequence with the keeping of what its hits say about '
             'which organisms the sequence may come from, as one unit with the grading',
 'files': ('task.py',),
 'says': 'keep_taxon_claims(store, search_source_ref=..., searched_ref=...) reads the one graded sheet of the search '
         '(the grading whose sheet schema is the database sheet; it must be exactly one), makes the taxon claim '
         'sheet from it (per taxon the hits name: its hits, and the closeness and the share covered of its best one) '
         'and keeps it in one transaction as a retained grading, a source of its own provider, and a data-product '
         'row labelled as a tool grading sheet, all about the sequence searched. If the searched sequence is a '
         'product derived from another (it has a mapping, such as a translation or an extracted stretch) the claims '
         "are about the sequence its mapping leads back to. It returns the references of the claims' source, the "
         'retained sheet and the product row, and decides and checks nothing: whether and what to search is the '
         "caller's. A scoring sheet of candidate taxa reads that source. Use it alone where a search is made to "
         'learn about organisms (the caller keeps it as one unit with the grading); keep_blast_claims calls it as '
         'well, when the same search also gives claims about features.'}
