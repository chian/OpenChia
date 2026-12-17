LESSON = {'topic': 'Turning one explicit UniProt URL or path into a canonical request, or refusing it with a named reason',
 'use_when': 'a request for protein records must be checked and put in one canonical form before anything is '
             'fetched, so that what is asked is exactly known and nothing is chosen for the caller',
 'files': ('task.py',),
 'says': 'normalize_query_uniprot(endpoint, max_results=None) gives back {"operation": "search", "query", "size", '
         'optionally "cursor"} for a search of the protein knowledge base, or {"operation": "record", "accession"} '
         'for one entry. It accepts a relative path or an https address of the one UniProt REST host, JSON format '
         'only, and only the search path or a single accession path (with or without .json); it raises ValueError '
         'with a code that names the reason (fragment, other origin, bad encoding, duplicate or unsupported '
         'parameter, missing query, bad size, size conflicting with max_results, path not supported) for anything '
         'else, and it fetches nothing. A page size is an integer from 1 to 500 and is 10 when none is selected; it '
         'describes the page asked for, never a cut of the response afterwards, and a record request cannot carry '
         'one. These bounds only limit what one request may ask: the Episode still chooses the size and the query '
         'inside them. Use it as the first check of a retrieval, and have later steps rely on the canonical request '
         'it gives.',
 'shows': 'from function_library.tools.sequence_homology_evidence_uniprot_native import normalize_query_uniprot\n'
          "assert normalize_query_uniprot('https://rest.uniprot.org/uniprotkb/search?query=kinase&size=5') == "
          "{'operation': 'search', 'query': 'kinase', 'size': 5}\n"
          "assert normalize_query_uniprot('/uniprotkb/P12345.json') == {'operation': 'record', 'accession': "
          "'P12345'}",
 'runs': 'python'}
