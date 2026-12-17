LESSON = {'topic': 'Telling one page of a protein-database search from the whole query: next-page cursor and total-results '
          'header',
 'use_when': 'paging a search of a database that answers a page at a time, where an Episode must not treat the first '
             'page as the whole answer or an unreadable page link as the end',
 'files': ('task.py', 'goal.py'),
 'says': 'A search answer is only one selected page: the page of parse_uniprot_native has selection_extent '
         "'one_selected_page', next_state (present, absent, invalid, unknown, or not_applicable for a record), "
         'next_cursor and next_url from the Link header, and total_results from the x-total-results header. The next '
         "state is 'unknown' when no headers were retained at all and 'invalid' when the Link cannot be read or "
         'names another query or size than the request (a Link is read piece by piece, since addresses and quoted '
         "values may hold commas); both are different from 'absent', which is a readable answer that offers no next "
         'page. whole_query_complete is True only on a body that parsed, with no next page, readable headers, no '
         'issue other than a qualification, and a total equal to the count of the page; it is False when more is '
         'known to exist (a cursor was asked, a next page is offered, or the total is greater than the count) and '
         'None otherwise. An Episode that must say a search found everything reads this field and treats None as not '
         'established, rather than as complete; uniprot_page_metadata gives the cursor, total, release and release '
         'date of an already parsed page. The cursor travels only when the original request is kept: the Link may '
         'carry just the cursor, and the query and size stay those of the request.'}
