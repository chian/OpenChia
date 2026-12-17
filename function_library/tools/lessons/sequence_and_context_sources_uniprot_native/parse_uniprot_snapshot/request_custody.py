LESSON = {'topic': 'Reading a retained protein-database response only when it was acquired for the request the caller names',
 'use_when': 'parsing a response that was fetched and kept earlier, where the request the caller names has to be '
             'shown to be the one the transport recorded and the answer successful',
 'files': ('task.py',),
 'says': 'parse_uniprot_snapshot(snapshot, request=...) checks a retained response before it reads it: the '
         "snapshot's service must be the protein database, its recorded request must hold exactly the operands of "
         'the given request (accession, query, size, cursor, with the same type and value; format may be left out or '
         'json) and nothing else, its transport and response must be mappings, every status given must be a 2xx '
         'integer, the method (if given) must be GET, and the headers (taken from the response, else the transport) '
         'must be a mapping. Each failure raises ValueError with its own reason (missing, conflict, invalid, not '
         "successful). Then it calls parse_uniprot_native with the snapshot's bytes and those headers. The reader "
         'alone trusts the request it is given and cannot know what the transport really sent; this is the step that '
         'ties the two together, and it guesses nothing that is missing. Use it for any response read from a '
         'retained snapshot; use parse_uniprot_native directly when the request is not known (request=None) or no '
         'snapshot exists.'}
