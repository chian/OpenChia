LESSON = {'topic': 'A search of a public service that answers at once is one fixed path with no job to wait for: the '
          'question is checked and prepared whole, the very request prepared is sent as one GET, the reply '
          'is kept as it came with no retry, no redirect and no next page, a result asked for again is the '
          'reply already held, and the next page starts after the rows that really came; the same path takes '
          'a light plain request or a typed request whose preparation is kept as part of the record',
 'use_when': 'wiring a public database or search service that hands its data back in the same call (a page '
             "of rows, a count, a list of categories) into an Episode's tools: the host must check what was "
             'assigned before anything is sent, offer the Episode only the operations it can run, send one '
             'request, say in a fixed form what came of it, keep the reply as a source other steps can cite, '
             'and not ask the service again for what it already holds; or choosing between a request whose '
             'address is made at the moment of sending and one prepared, kept and later checked against the '
             'reply',
 'files': ('task.py', 'episode.py'),
 'says': 'The point: a service that answers at once needs no job, no handle and nothing to wait for, so a '
         'fetch from it is one fixed path a host walks, and each step is a method of BVBRCDataService. '
         'validate_request refuses a request that fits neither form the service accepts; capabilities, '
         'launch_catalog, result_catalog and result_capabilities offer the Episode named operations whose '
         'arguments are an empty object, because the query was assigned and checked before (what the Episode '
         'chooses is whether to run the operation, not its fields or filters); prepare makes the request '
         'that will be sent; invoke sends it as one GET through BVBRCDataClient; decode turns the kept reply '
         "into one event of a fixed shape (state 'completed' or 'failed', handoff_ready, result_available, a "
         'failure code, the facts of the page); publish keeps the reply as a source record. What the path '
         'does not have is the point: prepare and prepare_observation refuse a handle '
         "('bvbrc_data_has_no_remote_job_handle'), and so does publish for the typed form, every prepared "
         "operation says mutates_remote false, and an event's state describes the one call that was made, so "
         'a reply that read badly is a failed or partial reading and never an invented job state. Nothing '
         'loops anywhere on the path: a retry, a wait, a smaller question or another page is a choice left '
         'to the step that called it, which sees each coded failure.\n'
         '\n'
         'PREPARED WHOLE, BEFORE ANYTHING IS SENT. The request as assigned is never rewritten: the defaults '
         "are written into a separate effective request (the plain form's own comment: defaults belong to "
         'the request actually prepared, not to the commission), and the effective request is what is kept '
         'with the reply, so a reader sees what was asked for and what was filled in. A page of 25 rows from '
         'offset 0 is the default of both forms. The typed form goes further (encode_native_query, which '
         'fetches, reads and stores nothing). It first checks the request whole: a detached plain finite '
         'copy is what is checked and returned, then the combination of mode and parameters, then a closed '
         "schema loosened on purpose where a frozen table of the collection's fields decides, so that an "
         'unknown collection or field, an operator, sort or facet the field does not support, or an operand '
         'whose type does not fit the field is refused by a code of its own and not by one generic schema '
         'failure. Two equal exclusive range bounds are valid and select nothing: an empty question is not '
         'an error. The readers, the views and the publication of a typed reply apply validate_data_query '
         'again to the kept request before they trust it. It then returns one prepared record holding side '
         'by side the original request, the effective request, which fields and sort were asked for, '
         'defaulted or added, the population the question asks of, and the native GET (address, headers, no '
         "body, the query parameters in order). In page mode the collection's key field is always fetched "
         'and always among the sort keys (put last, as a tie-breaker, when the sort did not name it), and '
         'the record says whether it was defaulted or added. The population (base address, collection, '
         "filters, that it is asked without a login, the compiler's and the field table's versions) is kept "
         'apart from the window (offset, limit, fields, order) and named by the SHA-256 of its canonical '
         'text; moving the window to the next page changes no key, so two pages are known to be pages of one '
         "question. encode_native_query's docstring says the key names the question at an endpoint and does "
         'not claim the database held the same contents each time it was asked.\n'
         '\n'
         'The two forms are two query languages of one service, encoded so that a value can never change the '
         "question. The plain form (request_url) writes the service's RQL in the address: eq(field,value), "
         'in(field,(a,b)), select(...), sort(+field,-field), and always limit(limit,offset) last; every '
         'value is percent-encoded with nothing left safe, while the operator names, brackets and commas '
         'stay as the service reads them, and a field name is allowed only the shape of a plain identifier, '
         'so nothing in it can be read as syntax. The typed form writes a Solr query (q, rows, start, fl, '
         'sort, and the facet parameters in facet mode; count and facet ask for 0 rows): each value of an '
         "equality or 'in' is a quoted literal with every character the query language reads as syntax given "
         'a backslash (a range bound is written bare, after the field table has checked its type), and the '
         'whole address is percent-encoded afterwards; the code keeps the two layers apart so that a '
         'wildcard, a quote, a backslash or a word like OR in a value stays data. No filters is *:*; several '
         'are bracketed and joined with AND.\n'
         '\n'
         'THE VERY REQUEST THAT WAS PREPARED IS SENT, ONCE. BVBRCDataClient has two entrances. '
         'query(request) takes the plain form, applies the defaults, makes the address and sends it with two '
         'fixed headers. query_prepared(prepared) compiles nothing: it checks the kept preparation against '
         "its closed form and against the client itself (the preparation's base address must be this "
         "client's, the address must begin with that base, the collection and '/?', must carry no fragment, "
         "and the headers must name each header once; else 'bvbrc_prepared_endpoint_conflict' or "
         "'bvbrc_prepared_header_conflict'), then sends that address with those headers and records the "
         "preparation's own body with the request, so what was saved and what went out are one thing a later "
         'reader can compare against. Either way one GET is sent: no retry, no redirect followed (a 3xx '
         "raises 'provider_redirect_not_followed' with its reply kept), no next page. It gives back one "
         'SourceSnapshot: the address, the effective request, the time, the whole body as bytes, its media '
         'type, and a transport record of the wire (status, headers by name and again as ordered pairs, '
         'which keep a header that came twice where the record by name holds it once, the address reached, '
         'the request as sent, no automatic redirect, whether the body arrived whole). A reply header that '
         'may carry a secret (authorization, proxy-authorization, cookie, set-cookie) is recorded as '
         "'<redacted>'. Each way of not getting an answer has its own AcquisitionError code, and what "
         "brought something keeps it: 'provider_http_<status>' with the error reply attached (Retry-After "
         'passed on only when it is a whole number of seconds; an error reply whose body could not be read '
         "whole records body_complete false and keeps this code); 'provider_response_body_incomplete' with "
         "the bytes that came and body_complete false; 'provider_request_timeout' or "
         "'provider_connection_failed' with no snapshot and a diagnostic of the exception. Here a request "
         'that got no answer is a coded failure the caller may ask again, since nothing at the service is '
         'changed by it; where a send may have created something remote, the other design holds it as '
         "unknown and never sends it again on a guess. What a failure is worth is the caller's to say: the "
         'lookup of the hits of a sequence search asks in batches spaced apart, records the code of a failed '
         'request and goes on (a hit whose request failed is counted as missing), while the resolution of a '
         'subject a paper names lets a transport or provider failure raise, because there a failure is not '
         'an unresolved subject. Nothing loops inside the client.\n'
         '\n'
         'KEPT AS IT CAME, AND READ ONLY AS THE ANSWER TO WHAT WAS ASKED. For the plain form, decode and '
         'publish read the reply with _parse, which raises at the first fault: the reply must be from this '
         'service, its kept request must equal the request asked once defaults are applied to both, the body '
         'must have come whole, the status be below 300, and the body be JSON that is a list of objects; it '
         "does not compare the address or the transport with the request. Then the position: the service's "
         "range header (as 'items 0-2/57') is kept as the text it was and its total read (none when '*' or "
         "absent), but the range's end is not trusted, because the code's comment records the service "
         "sending 'items 0-2/...' for TWO rows, so reading the end as inclusive would skip a real row. The "
         'next offset is the requested offset plus the rows that came, given only when a row came and the '
         'total is unknown or not yet reached; otherwise none. With an unknown total a next offset is '
         'offered until a page comes back empty. The typed form is read by parse_data_snapshot, which checks '
         'the address, headers and transport against the saved preparation, returns a partial sheet rather '
         'than raising when part of the reply is usable, and counts the next offset the same way from the '
         'rows that came (only for a reply read as complete). For the typed form publish hands the work to '
         'publish_bvbrc_data. For the plain form it keeps the raw bytes as one artifact and the request with '
         'its transport as another, in one store transaction, and the rows as the source gave them, '
         'inferring nothing about any target. Keeping is safe to repeat: the source record is named by what '
         "it holds, the store is asked whether it exists, only 'unknown_reference' means new (any other "
         'error is raised), and a repeat lists the record without counting it as changed. The operation is '
         "named by the caller's key, the service, the effective request and the hash of the bytes.\n"
         '\n'
         'A RESULT ASKED FOR AGAIN IS THE REPLY ALREADY HELD. Each form has a query operation (which sends) '
         'and a result operation (which retains what was got). When prepare is asked for the result, it '
         'compares what the result would send with the original, canonical text against canonical text (the '
         'plain effective request with the selector laid over it; the typed native request of the selected '
         'page), and sets cache_original true when they are the same; invoke then sends nothing and raises '
         "'bvbrc_original_response_required', so the host supplies the reply it holds. Only a different page "
         '(another offset, limit or row window) makes one new GET, with its own kept reply. Reading a result '
         'again therefore never asks the service twice for one page or brings a reply other than the one '
         'judged.\n'
         '\n'
         'THE VARIATION: A LIGHT REQUEST OR A KEPT PREPARATION. The plain form is for a request that has no '
         'earlier life: its address is made at the moment of sending and only the request and its address '
         'are kept. The typed form is for a question that is part of the record and is judged later against '
         "exactly what was asked: its operation's description says it preserves the exact native request, "
         'the complete response and the population qualifications. A designer takes the typed form where '
         'evidence from the fetch is graded or cited, where pages must be known to belong to one question, '
         'or where the reply must be shown to answer the saved request before it is read; the plain form '
         'where a page of rows is simply fetched and kept. The two also reach differently: the plain form '
         'asks only three collections (genome, genome_feature, protein_family_ref) with eq, ne, gt, lt and '
         'in, and pages only; the typed form asks every collection of its field table with eq, in, range and '
         'exists, and can ask for a count or the categories of a field as well as a page.\n'
         '\n'
         'THE TWO COPIES OF THE TYPED ENCODER. gene_context_evidence_bvbrc_data_query.py and '
         'sequence_homology_evidence_bvbrc_data_query.py hold the same code and differ only in the modules '
         'they import (besides one docstring sentence and one comment): each reads its own kind of '
         "evidence's copy of the field table and that kind's domain module for its error class. For the same "
         'request the two give the same preparation, address and population key. There is no variation of '
         'behaviour: what is taught is the arrangement, in which each kind of evidence that asks the same '
         "service carries its own copy and neither imports the other kind's code. The gene-context copy is "
         'the one the service, the reply readers, the views and the publication import; the '
         'sequence-homology copy is called by the lookup of the hits of a sequence search. A designer adding '
         'a kind of evidence that asks this service makes the same copy with a table of the same contract '
         'version: that version goes into every population key, and the closed form of a preparation that '
         'query_prepared checks accepts only it.\n'
         '\n'
         'The other design. A computation the same provider runs for a caller (its analysis applications, '
         'which need a login and are submitted, awaited and collected) is built as a job with a handle; this '
         'module says it advertises no such interface and that a refusal of an unauthenticated request there '
         'does not make jobs available here. Use this path for data that comes back with the call, and the '
         'job route for work that is launched and left.\n'
         '\n'
         'Fixed numbers. The page of 25 rows when none is named is the size of a page; any limit may be '
         'named (up to 25000, the largest window the typed form allows), so no decision of an Episode turns '
         'on either. The 90-second timeout is how long one request waits before it is reported as timed out, '
         'a setting of the connection checked to be a finite number above 0. The headers are fixed and carry '
         'no login: the plain form sends a client name and Accept application/json, the typed form a client '
         "name, Accept application/solr+json and the content type of the service's query form. The base "
         'address must be http or https with a host and no login, query or fragment, and a trailing slash is '
         'removed; the client and each copy of the encoder apply the same rule, the encoder without '
         'importing the client, and query_prepared, and publish for the typed form, refuse a preparation '
         "made for another base ('bvbrc_prepared_endpoint_conflict'). The service's configuration is closed: "
         "only kind, service, base_url and timeout, any other key 'bvbrc_unsupported_configuration'.",
 'shows': 'import json\n'
          'from function_library.acquisition.api_bvbrc import BVBRCDataService, request_url\n'
          'from function_library.acquisition.gene_context_evidence_acquisition import SourceSnapshot\n'
          'from function_library.acquisition.gene_context_evidence_bvbrc_data_query import '
          'encode_native_query\n'
          'from function_library.acquisition.sequence_homology_evidence_bvbrc_data_query import '
          'encode_native_query as other_copy\n'
          '\n'
          'service = BVBRCDataService(None, {})\n'
          "plain = {'collection': 'genome_feature', 'filters': [{'field': 'patric_id', 'operator': 'eq', "
          "'value': 'fig|83332.1.peg.1'}]}\n"
          "first = service.prepare('api.bvbrc.query', plain, {}, scope=None, previous_events=[])\n"
          "assert first['mutates_remote'] is False and first['request']['limit'] == 25 and 'limit' not in "
          'plain\n'
          "print(request_url('https://www.bv-brc.org/api/', plain))\n"
          '\n'
          "again = service.prepare('api.bvbrc.result', plain, {}, scope=None, previous_events=[], "
          "selector={'offset': 0})\n"
          "assert again['cache_original'] is True\n"
          'try:\n'
          '    service.invoke(again)\n'
          "    raise SystemExit('a result asked for again was sent')\n"
          'except Exception as error:\n'
          "    assert str(error) == 'bvbrc_original_response_required'\n"
          "moved = service.prepare('api.bvbrc.result', plain, {}, scope=None, previous_events=[], "
          "selector={'offset': 2})\n"
          "assert moved['cache_original'] is False and moved['request']['offset'] == 2\n"
          'try:\n'
          "    service.prepare('api.bvbrc.query', plain, {}, scope=None, previous_events=[], handle={'job': "
          "'x'})\n"
          "    raise SystemExit('a handle was taken')\n"
          'except Exception as error:\n'
          "    assert str(error) == 'bvbrc_data_has_no_remote_job_handle'\n"
          '\n'
          "rows = [{'patric_id': 'fig|83332.1.peg.1'}, {'patric_id': 'fig|83332.1.peg.2'}]\n"
          "reply = SourceSnapshot('bvbrc_data', request_url('https://www.bv-brc.org/api', first['request']), "
          "first['request'], 't',\n"
          "    json.dumps(rows).encode(), 'application/json',\n"
          "    {'status': 200, 'header_items': [['Content-Range', 'items 0-2/57']], 'body_complete': True})\n"
          'event = service.decode(first, reply)\n'
          "assert event['state'] == 'completed' and event['facts']['next_offset'] == 2\n"
          "assert event['facts']['content_range'] == 'items 0-2/57' and event['facts']['reported_total'] == "
          '57\n'
          '\n'
          "typed = {'version': 'bvbrc_data_request', 'collection': 'genome_feature', 'mode': 'page',\n"
          "         'filters': [{'field': 'patric_id', 'operator': 'in', 'value': ['fig|83332.1.peg.1']}], "
          "'fields': ['product']}\n"
          "prepared = encode_native_query(typed, base_url='https://www.bv-brc.org/api')\n"
          "print(prepared['native_request']['url'])\n"
          "assert prepared['effective_request']['fields'] == ['product', 'feature_id'] and 'limit' not in "
          'typed\n'
          "window = encode_native_query(typed, base_url='https://www.bv-brc.org/api', "
          "page_selector={'offset': 25, 'limit': 25})\n"
          "assert window['query_population']['population_key'] == "
          "prepared['query_population']['population_key']\n"
          "assert window['native_request']['url'] != prepared['native_request']['url']\n"
          "assert other_copy(typed, base_url='https://www.bv-brc.org/api') == prepared\n",
 'runs': 'python',
 'seen_in': (('acquisition/api_bvbrc.py',
              'the whole path: BVBRCDataService (validate_request, the catalogs whose operations take an '
              'empty object, prepare with cache_original, invoke, decode, publish, prepare_observation and '
              'the handle refused); BVBRCDataClient with its two entrances, query and query_prepared, and '
              "_query_once, which sends one GET and keeps what came; request_url, the plain form's RQL "
              'address; _parse, which accepts a plain reply and counts the next page from the rows that '
              'came, with the comment on the range header'),
             ('acquisition/gene_context_evidence_bvbrc_data_query.py',
              'the typed form: validate_data_query (a detached finite copy, a loosened schema, then the '
              'field table, each refusal by its own code) and encode_native_query (original and effective '
              'request, the key field added to fields and sort, the population key apart from the window, '
              'the two layers of escaping); this copy reads the gene-context field table and is the one the '
              'service, readers, views and publication import'),
             ('acquisition/sequence_homology_evidence_bvbrc_data_query.py',
              'the same code, importing the sequence-homology field table and domain module; it gives the '
              'same preparation for the same request'),
             ('readers/gene_context_evidence_bvbrc_data_fields.py',
              'the frozen field table the gene-context copy checks a request against; its version goes into '
              'the population key'),
             ('readers/sequence_homology_evidence_bvbrc_data_fields.py',
              'the same table, read by the sequence-homology copy: the same collections, fields and contract '
              'version; the gene-context table holds one more issue code in a list no query code reads'),
             ('readers/bvbrc_data_readers.py',
              'parse_data_snapshot: decode reads a typed reply through it, after the address, headers and '
              'transport are shown to answer the saved preparation; its next offset is counted from the rows '
              'that came. _prepared first rebuilds the effective request, the field and sort selections and '
              'the population key from the original request by the same rules and refuses a kept preparation '
              'that differs; it does not make the address again'),
             ('readers/bvbrc_data_views.py',
              'validate_data_result_selector: the selected page of a typed result that prepare compares with '
              'the original'),
             ('records/bvbrc_data_publication.py',
              'publish_bvbrc_data: the keeping of a typed reply, to which publish hands the work'),
             ('forms/bvbrc_data_schema.py',
              'the closed shapes of the prepared query and the result selector that the service embeds and '
              'query_prepared checks'),
             ('acquisition/gene_context_evidence_acquisition.py',
              'SourceSnapshot and AcquisitionError, which the client fills and raises'),
             ('tools/bvbrc_hit_metadata.py',
              '_ask prepares one typed request for each batch of identifiers with the sequence-homology '
              'copy, waits its spacing, sends it with query_prepared, and records the code of a failed '
              'request instead of trying again'),
             ('literature/literature_subject_resolution.py',
              '_bvbrc_rows prepares and sends with query_prepared in one line and reads the rows from the '
              'kept bytes; a transport or provider failure is let raise, since it is not an unresolved '
              'subject'),
             ('tools/literature_bvbrc_query.py',
              'a further copy of the typed encoder, which the subject resolution prepares with: it allows an '
              'exact filter on a case-insensitive text field and holds only the collections it reads, under '
              'the same contract version, and its preparation is sent by the same query_prepared'),
             ('acquisition/bvbrc_analysis_transport.py',
              "the other design: the provider's authenticated analysis service, where a job is submitted and "
              'an unanswered send is unknown'),
             ('jobs/bvbrc_job_route.py',
              'the route of that other design, for work that is launched and left')),
 'leads_to': (('readers/lessons/bvbrc_data_readers/parse_data_snapshot/a_reply_becomes_controlled_data_through_one_frozen_field_table_after_it_is_shown_to_answer_the_saved_request.py',
               'how a typed reply is shown to answer the saved preparation before it is read, and the frozen '
               'field table every layer of the path reads'),
              ('readers/lessons/bvbrc_data_readers/parse_data_snapshot/a_page_or_a_list_of_categories_says_what_it_tells_of_the_whole_population_and_whether_it_can_be_a_denominator.py',
               'what a typed page or list of categories says of the whole population its key names, and when '
               'its total may serve as a denominator'),
              ('records/lessons/bvbrc_data_publication/publish_bvbrc_data/from_captured_or_fetched_bytes_to_kept_records_custody_one_whole_grading_the_selection_published_and_a_repeat_changes_nothing.py',
               'what publish hands the keeping of a typed reply to: custody by digest, one whole grading '
               'kept beside the bytes, and a repeat that changes nothing'),
              ('jobs/lessons/api_job_route/ApiJobRoute/a_job_at_an_outside_service_is_sent_once_asked_at_its_pace_and_fetched_once.py',
               'the design for the other kind of work at an outside service, launched and left: sent at most '
               'once, asked at its pace, fetched once'),
              ('episodes/lessons/gene_annotation/feature_calling/feature_calling_bvbrc_blast/a_remote_job_with_a_wait_is_its_own_episode.py',
               'how an Episode decides between the two: a service that answers in the call is a tool that '
               'blocks, and a service that queues the work gets an Episode of its own'))}
