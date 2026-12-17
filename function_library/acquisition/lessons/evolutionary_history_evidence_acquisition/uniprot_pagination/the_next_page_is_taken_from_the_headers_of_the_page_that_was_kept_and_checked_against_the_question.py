LESSON = {'topic': 'Reading what a kept UniProt reply says about the next page and the release, from the headers that '
          'were kept with it and the question that was asked',
 'use_when': 'paging through a search whose next page is named in a response header, not in the body; '
             'deciding what must be kept with a reply so that the next page can be asked for later, and what '
             'a reader must know of the question to read it',
 'files': ('task.py',),
 'says': 'uniprot_search(query, size=10, cursor=None) and uniprot_record(accession) make one request each '
         '(see the lesson on the installed client) and keep in the snapshot the entity, the question as its '
         'request (query, size, cursor, or the accession) and, in transport["response"], the headers of the '
         'reply in lower case. The headers have to be kept because the cursor of the next page is in the '
         'Link header, not in the body. uniprot_pagination(snapshot) rebuilds the question from the request '
         'of the snapshot (a search when it holds a query; a record when it holds an accession; nothing '
         'known otherwise), takes the headers kept with it, hands both and the bytes to the shared reader of '
         'UniProt replies, and returns next_cursor, total_results, release, release_date and '
         'pagination_metadata_available. The shared reader takes the cursor from the Link header with '
         'relation next, and a link whose query or size differs from the question that was asked is set '
         'aside as invalid and gives no cursor; a reply without the headers cannot say whether there is a '
         'next page. The caller then makes the second call itself with that cursor, so paging stays a choice '
         'of the caller. parse_uniprot(content) reads the same bytes into the records of the reply with no '
         'question and no headers (the original request is unknown to it), so it can say what the source '
         'recorded but nothing about paging or about which question it answers. A caller that must be sure a '
         'snapshot answers its question checks the recorded request, status and method before reading, as '
         "the sequence tool's _uniprot_page does; the reader trusts the request it is given. The default "
         "page size is 10 and is the caller's to change. This copy alone carries the two functions; the "
         'other copies leave UniProt reading to their tools.',
 'with': ('parse_uniprot',),
 'seen_in': (('tools/sequence_and_context_sources_uniprot_native.py',
              'parse_uniprot_native and _next_page: the shared reader, with the Link header and its checks '
              'against the question'),
             ('tools/sequence_homology_evidence_tools.py',
              '_uniprot_page: the checks of the recorded request, status and method that precede the same '
              'reader'),
             ('acquisition/sequence_homology_evidence_acquisition.py',
              'asks UniProt in the same way and has no reader of its own for the reply'),
             ('acquisition/gene_context_evidence_acquisition.py',
              'asks UniProt in the same way and has no reader of its own for the reply'),
             ('acquisition/structural_homology_evidence_acquisition.py',
              'asks UniProt in the same way and has no reader of its own for the reply'),
             ('acquisition/experimental_activity_evidence_acquisition.py',
              'asks UniProt in the same way and has no reader of its own for the reply')),
 'leads_to': (('acquisition/lessons/evolutionary_history_evidence_acquisition/PublicClients/an_installed_client_is_run_unchanged_and_the_one_http_exchange_it_makes_is_kept_from_outside.py',
               "how the headers come to be kept, by watching the installed client's one exchange from "
               'outside'),
              ('tools/lessons/sequence_and_context_sources_uniprot_native/parse_uniprot_native/page_completeness.py',
               "the shared reader's account of a page: a next page absent, unknown or invalid, and when the "
               'whole query is established as read'),
              ('tools/lessons/sequence_and_context_sources_uniprot_native/parse_uniprot_snapshot/request_custody.py',
               'the check that a retained reply was acquired for the request named before it is read, which '
               'this reader leaves to its caller'))}
