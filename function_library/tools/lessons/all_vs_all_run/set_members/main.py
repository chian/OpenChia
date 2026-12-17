LESSON = {'topic': "The set an all-against-all is run on: the target and the chosen candidates' top hits, with plain ids",
 'use_when': 'an all-against-all comparison of one query protein with the best hits of several candidate products '
             'from one held database search, where every later record must name the same members the same way',
 'files': ('task.py',),
 'says': 'set_members(reader, commission, per_candidate) gives the members of the set in file order, each {id, '
         'candidate, accession, md5, length}. The first is the target (id "target", candidate None, accession None); '
         "then, in the order of the candidates, each candidate's hits from the held search, ids r1, r2 and so on. "
         'Which hits is the rule of the alignment tool the same search feeds (plan_rows over search_rows: highest '
         'value first, one per distinct sequence, the first per_candidate of them), so this set and that alignment '
         'take the same sequences. Nothing is stored: the map from plain id to candidate and accession is recomputed '
         'from the held search whenever a record, a check or a message needs it, and the same search always gives '
         'the same map. The plain ids are what the sequence file, the BLAST report and the clustering carry; the map '
         'from them to candidate and accession is kept in code. Use it wherever the set is needed, instead of '
         'keeping a second copy of it.'}
