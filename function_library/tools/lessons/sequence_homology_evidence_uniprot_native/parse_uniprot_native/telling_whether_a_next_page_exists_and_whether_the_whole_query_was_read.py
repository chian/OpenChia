LESSON = {'topic': 'Reading the continuation link and the total count of a protein search page without taking a missing '
          'signal for an end',
 'use_when': 'a search is read one page at a time and the design must know whether a next page exists and whether '
             'the records in hand are the whole answer, without guessing from silence',
 'files': ('task.py',),
 'says': 'For a search, parse_uniprot_native reads the response headers for the total count, the release and its '
         'date, and the Link header for the continuation. next_state is "present" with the cursor and url when '
         'exactly one link has rel=next and agrees with the query and size of the request (a link that gives only '
         'the cursor is fine, its omitted parameters are not replaced); "absent" when headers were observed and no '
         'next link is there; "unknown" when no headers were given at all; "invalid" when the Link header is '
         'malformed, has two next links or conflicts with the request, with an issue named, since a malformed link '
         "is not proof that no page follows. Commas inside a link's URL or quoted value are not split points. A "
         'record request has next_state "not_applicable". whole_query_complete is True only when the body is whole '
         'JSON, there is no cursor and no next page, the total header is present and equals the number of records, '
         'and no issue is more serious than a qualification; it is False when a cursor was used, a next page exists '
         'or the total is larger than the count; otherwise None, which means it is not established. A page is one '
         'selected page, never the whole query by default.'}
