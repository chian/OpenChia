LESSON = {'topic': 'The pagination fields of a parsed protein-database page, as the keys an older caller reads',
 'use_when': 'getting the next cursor, total result count, release and release date from a page already read by '
             'parse_uniprot_native, without reading the answer a second time',
 'files': ('task.py',),
 'says': "uniprot_page_metadata(parsed) takes the result of parse_uniprot_native and gives {'next_cursor', "
         "'total_results', 'release', 'release_date', 'pagination_metadata_available'}: the values of the page (None "
         'where the field was absent, null or invalid) and whether any response headers were retained. It decides '
         'nothing and adds nothing to the parse. Use it when a caller wants those five keys and not the whole page; '
         'ask the page itself (next_state, whole_query_complete) when it matters why a value is missing.',
 'shows': 'from function_library.tools.sequence_and_context_sources_uniprot_native import parse_uniprot_native, '
          'uniprot_page_metadata\n'
          'import json\n'
          "body = json.dumps({'results': []}).encode()\n"
          "parsed = parse_uniprot_native(body, request={'operation': 'search', 'query': 'kinase', 'size': 10}, "
          'response_headers=None)\n'
          "assert uniprot_page_metadata(parsed)['pagination_metadata_available'] is False\n"
          "assert uniprot_page_metadata(parsed)['next_cursor'] is None",
 'runs': 'python'}
