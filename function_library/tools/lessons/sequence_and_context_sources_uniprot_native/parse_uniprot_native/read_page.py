LESSON = {'topic': 'Reading one retained protein-database record or search page into a closed, pointer-addressed projection '
          'that keeps every invalid field in the original bytes',
 'use_when': 'turning the bytes of a protein-database JSON answer (and its response headers) into records an Episode '
             'can ground claims on, where a malformed field must be reported and not guessed at or silently dropped',
 'files': ('task.py',),
 'says': 'parse_uniprot_native(content, request=..., response_headers=...) reads the bytes of one answer and gives '
         "back {'version', 'content_sha256', 'page', 'records', 'issues'}. It acquires nothing, creates no artifact "
         "and gives no score. Every field it reads is {'state', 'value', 'pointer'}: state is present, absent, null "
         'or invalid, and the pointer is a JSON pointer into the retained bytes (pointers beginning /headers point '
         'into the retained header mapping), so what is wrong stays visible in the original and nothing is repaired. '
         'A record with no primary accession, one that is not an object, or (on a record request) one that is '
         "neither the requested accession nor a secondary of it, is left out of 'records' and named in 'issues'; the "
         'ordinals of the records kept are the original ordinals, never renumbered. Per record it gives metadata, '
         'the amino-acid sequence (checked as capital letters, its observed length against the reported one), the '
         "organism, every evidence entry with its owner, the features (each with whether it is on the entry's own "
         'sequence, and, when it is on that sequence and both ends are exact and inside it, its 0-based half-open '
         'interval), cross references, and the recommended or submitted name and enzyme numbers kept as '
         "source_fields marked as an outside annotation and not the Episode's own experiment. The page says whether "
         'it is one record, one selected page, or not established; the next-page cursor from the Link header (a Link '
         "that cannot be read is 'invalid', never proof that there is no next page); and whole_query_complete, which "
         'is True only when no cursor was asked, no next page is offered, every issue is only a qualification and '
         'the total-results header equals the count, False when a cursor was asked, a next page is offered or the '
         'total is greater than the count, and None when that cannot be known. request=None means the request is not '
         'known: nothing is then invented for it, and whole_query_complete is None. It raises ValueError for content '
         'that is not bytes and for a request or headers of the wrong form; the result is always checked by '
         'validate_uniprot_projection before it is returned. Use it where the caller holds the retained bytes and '
         'can name the request; where it must also be shown that the transport really answered that request, go '
         'through parse_uniprot_snapshot.',
 'shows': 'from function_library.tools.sequence_and_context_sources_uniprot_native import parse_uniprot_native\n'
          'import json\n'
          "body = json.dumps({'primaryAccession': 'P12345', 'sequence': {'value': 'MKV', 'length': 3}}).encode()\n"
          "parsed = parse_uniprot_native(body, request={'operation': 'record', 'accession': 'P12345'}, "
          'response_headers=None)\n'
          "assert parsed['page']['selection_extent'] == 'one_record' and parsed['page']['whole_query_complete'] is "
          'None\n'
          "assert parsed['records'][0]['sequence']['length_relation'] == 'agree'\n"
          "assert parse_uniprot_native(b'not json', request=None, response_headers=None)['page']['projection_state'] "
          "== 'invalid'",
 'runs': 'python'}
