LESSON = {'topic': 'Turning one UniProt web address into the canonical request that the reader and the custody check compare '
          'against',
 'use_when': 'checking and normalizing the address of a protein-database record or search before any fetch, so that '
             'the request an Episode asks for is one fixed form',
 'files': ('task.py',),
 'says': "normalize_query_uniprot(endpoint, max_results=None) takes one https address of the protein database's REST "
         "service (or a bare path) and returns {'operation': 'record', 'accession'} for a record address, or "
         "{'operation': 'search', 'query', 'size'[, 'cursor']} for a search. It fetches nothing and chooses nothing: "
         'a search with no size gets 10, a size given in the address or in max_results is kept as a page size, and '
         'if both are given and differ it raises. Everything it does not support it raises on, with a named reason: '
         'another host or scheme, a fragment, bad percent-encoding, a repeated parameter, a format other than json, '
         'a parameter other than query/size/cursor/format, an empty query or cursor, max_results on a record '
         'address, or a record path that is a search, stream or accessions path. Use it as the one place an address '
         'becomes a request, and hand its answer as request= to parse_uniprot_native or parse_uniprot_snapshot. The '
         "page size is limited to 1 to 500 (the service's own page limit, not a decision of an Episode) and the "
         'default of 10 is the size of the client that fetches; a size is always a size of the requested page and '
         'never a cut made afterwards.',
 'shows': 'from function_library.tools.sequence_and_context_sources_uniprot_native import normalize_query_uniprot\n'
          "assert normalize_query_uniprot('https://rest.uniprot.org/uniprotkb/search?query=gene:abc&size=5') == "
          "{'operation': 'search', 'query': 'gene:abc', 'size': 5}\n"
          "assert normalize_query_uniprot('/uniprotkb/P12345.json') == {'operation': 'record', 'accession': "
          "'P12345'}",
 'runs': 'python'}
