LESSON = {'topic': 'The reference records of a list of BV-BRC hits, asked of the public data service in batches',
 'use_when': 'an Episode holds the accessions of the hits of a BV-BRC BLAST report and needs to know what each hit is '
             '(its protein name, the source that assigned it, its family ids, its genome and taxon) from the '
             'database\'s own records, to grade or compare the report against',
 'files': ('task.py',),
 'says': 'lookup(accessions) asks the public data service (no login) for the hits named by feature ids '
         '(<genome id>.peg.<n> or .CDS.<n>; the lookup key is fig| in front of the accession) and gives back '
         '{features, families, genomes, requests, failures, responses, duplicate_feature_ids}. Features come from '
         'the genome_feature collection, then the family records of the family ids found, then the genome records of '
         'the genome ids found, and every record keeps BV-BRC\'s own field names and values unchanged. A hit whose '
         'feature the service did not return, or whose request failed (the failure code is kept in failures), has no '
         'row: it is missing, never a hit with no function. A feature that comes back more than once is counted in '
         'duplicate_feature_ids and one record is kept, the one whose annotation sorts first as text, which does not '
         'depend on the order the service answered in. Use it when the whole list is wanted at once; when the list '
         'is long and the value of the answer may settle early, name_hits asks batch by batch instead. Fixed numbers: '
         'a batch is 100 ids and requests are at least 10 seconds apart, so that 300 hits take a handful of '
         'requests; each request asks for four times as many records as ids (at least 25) so that a feature held '
         'under several annotations is returned whole. These are the tool\'s own paging and pacing toward an '
         'outside service, and no decision of an Episode turns on them.'}
