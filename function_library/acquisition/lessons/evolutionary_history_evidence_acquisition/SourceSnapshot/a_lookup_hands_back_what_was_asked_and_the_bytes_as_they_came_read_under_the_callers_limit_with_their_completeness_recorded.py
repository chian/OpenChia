LESSON = {'topic': 'What a lookup of a public source hands back: one frozen record of what was asked and the bytes '
          'exactly as they came, read under a limit the caller gives, with whether they came whole recorded '
          'as a fact and the digest taken from the bytes',
 'use_when': 'deciding what a fetch from a public database, literature service, search service or structure '
             'archive gives back to the code that will read and judge it later; reading a reply whose size '
             'is not known beforehand; keeping a reply so that it can be read again by a better reader, '
             'checked against the question that was asked, and cited by a digest; adding a source whose '
             'questions are a small closed set',
 'files': ('task.py',),
 'says': 'SourceSnapshot is a frozen record of seven fields: service, url, request (what was asked, as the '
         'operands of the lookup), retrieved_at (UTC, as text), content (the reply as bytes, exactly as they '
         'came, never decoded or tidied), media_type and transport (a plain mapping of how the reply came: '
         'status, headers, the request as it was sent, whether the body arrived whole, how many bytes were '
         'seen). Its one property, sha256, is computed from content each time it is asked for and stored '
         'nowhere, so a digest can never disagree with the bytes; assigning to a field raises. It holds no '
         'parsed field and no verdict: reading is done afterwards by separate functions that take the bytes '
         '(parse_genbank, article_details, parse_hmmer), so a reply can be read again by a better reader and '
         'what the source said is never replaced by what a reader made of it. Use it where the reply is '
         'evidence that other parts will weigh later; where a reply is used at once and nothing will ever '
         'ask what exactly came, a decoded value is enough and keeping the bytes only costs storage.\n'
         '\n'
         'What was asked. request holds the operands, not always the address: a plain call keeps its query '
         'parameters or its JSON body, a record fetch a short mapping such as the accession, pmc_asset the '
         'advertised address and the version prefix the file was taken from, blast the public request with '
         'the sha-256 of the query. The sources whose questions are a closed set put there a deep copy of '
         'the validated arguments instead, and do so on the snapshot a failure carries as well, so a reply '
         'that failed is also known as the answer to those arguments. Two shapes of this were made. In the '
         'gene-context copy, string_request, ucsc_request and ensembl_request validate the arguments with '
         "the source's own module and ask it for the whole request as one record (service, address, "
         'parameters, media type, byte limit, redirect policy, and for the Ensembl query a body and its '
         'content type), then send that record. In the structural copy, rcsb_entry, rcsb_structure_file, '
         'alphafold_prediction, alphafold_structure_file and emdb_entry validate their arguments, take only '
         "an address from the source's module and send one GET through _bounded_provider_get: each of these "
         'is one GET with no parameters and no body, its address made from the arguments (or, for '
         'alphafold_structure_file, taken from the association below). A designer wants the spec record '
         'where a question can carry parameters or a body, and the address alone where it cannot; the '
         'sources asked by free queries (Entrez, Europe PMC) keep plain methods with a few parameters '
         'instead. Either way the address, the parameters and the limit are a function of the arguments '
         'alone, and that is what lets the reader check the snapshot against the question later: the RCSB, '
         'AlphaFold and EMDB readers refuse a snapshot whose request does not validate to the arguments or '
         'whose url is not the address they make, and the STRING reader derives the request record again '
         'from the saved address (taking back from it the caller identity, which the kept arguments do not '
         'hold) and refuses a difference (molecular_provider_snapshot_request_conflict). Every one of these '
         'six readers refuses a snapshot whose content is longer than max_bytes, and each sets the limit the '
         'transport recorded beside max_bytes: the STRING, UCSC and Ensembl readers count a difference as '
         'transport_count_conflict, the RCSB, AlphaFold and EMDB readers as transport_metadata_unavailable; '
         'both are issues kept with the result, not refusals. alphafold_structure_file takes no address from '
         'the caller at all: it checks an association against the arguments (the same metadata source, '
         'pointer and file format) and sends the address the association holds, which was selected from the '
         'kept prediction reply, so the file is one the source advertised. The caller identity STRING asks '
         'for is a setting of the gene-context client, checked at construction (a non-empty text with no '
         'surrounding space and no control character, else ValueError invalid_string_caller_identity), with '
         'a fixed name as its default, and placed in the address as a parameter.\n'
         '\n'
         'How the bytes are read. Every plain HTTP lookup goes through one method, _http (UniProt goes '
         "through an installed client and BLAST through its own path). It takes the caller's limit in bytes "
         '(max_bytes, a whole number above 0 or None), a redirect policy (a true or false; by default '
         'redirects are followed) and a timeout for the call. Without a limit the body is read to its end '
         'and only a raised error says it fell short. With a limit it is read in blocks, never more than the '
         'limit plus one byte in all, and transport records body_complete, response_byte_limit, '
         'observed_body_bytes, retained_body_bytes and declared_body_bytes (the Content-Length, used only '
         'when no Transfer-Encoding or content encoding changes it). A body longer than the limit keeps the '
         'first limit bytes, records body_complete false and raises provider_response_byte_limit; the '
         'observed count is then the limit plus one, which means more than the limit and is not the size. A '
         'read that breaks, or bytes that differ from the declared length, keep what had arrived and raise '
         "provider_body_capture_failed with the exception's type name. In each of these the raised "
         'AcquisitionError carries the snapshot of the retained bytes with these facts, so what arrived can '
         'still be used and a body that fell short is never taken for a whole one. An error status is read '
         'under the same limit and kept: provider_http_<status> with the body, all headers, the request as '
         'sent, and retry_after when Retry-After is a whole number. With the redirect policy false a 3xx '
         'reply is not followed and comes back as provider_http_<3xx> with its body, so the caller sees '
         'where it pointed. A whole reply keeps by name the headers etag, last-modified, content-type, '
         'retry-after and link, every header as ordered pairs (header_items) so a repeated one is not lost, '
         'and the request with its method, address, headers and, for a body, its base64 and sha-256; when a '
         'timeout is passed or redirects are off, transport also records that policy (request_policy), and '
         'the STRING, UCSC and Ensembl readers check the timeout recorded there. The media type of a whole '
         "reply is the one the call declared; a snapshot carried by a failure takes the reply's content-type "
         "header, and ucsc_request and ensembl_request set it back to the record's on failure too, while "
         "string_request and the structure lookups leave the header's. The UCSC and Ensembl readers refuse a "
         "snapshot whose media type is not the record's (ucsc_snapshot_request_conflict, "
         'ensembl_snapshot_request_conflict); the STRING reader only records the media type it finds.\n'
         '\n'
         'Who passes a limit: use one wherever the size of a reply is not known and the reply will be kept '
         "as evidence. The closed-record lookups always pass the limit of their record, the client's timeout "
         'and a redirect policy of false; the structure lookups always pass the limit of their arguments '
         "(max_bytes is part of every argument record, a whole number of at least 1), the client's timeout "
         'and no redirect, so a coordinate file larger than the caller will take comes back as body_complete '
         'false with the byte-limit code. ncbi_search and ncbi_sequence take an optional limit. The PMC '
         'catalog, Europe PMC, HMMER and taxonomy calls pass none. A bearer token is carried only under '
         'strict conditions (https with no user, password or fragment, no redirects, a limit; the kept '
         'request shows the scheme and that the value was not retained; a reply that echoes the token is '
         'thrown away as provider_authentication_echo_rejected with only counts and a digest); no lookup of '
         'the file passes one, so this is a capability for a source that needs a login, not a path in use.\n'
         '\n'
         'Copies: each of the five copies defines its own SourceSnapshot with the same seven fields, and a '
         "snapshot made by one copy is not an instance of another copy's class. The source modules take the "
         'class from the copy whose client calls them (STRING, UCSC and Ensembl from the gene-context copy; '
         'RCSB, AlphaFold and EMDB from the structural copy), and the readers of all six source modules '
         'refuse anything that is not an instance of it, so code that handles snapshots takes the class from '
         'the copy its client came from.\n'
         '\n'
         'Fixed numbers: blocks of 65536 bytes are only the granularity of the read; the limit is always the '
         "caller's, with no default inside the client; the bounds on a limit kept in the source modules (8 "
         'MiB for STRING, UCSC and Ensembl) are guards of the validators, not choices of an Episode; the 90 '
         'second timeout is the guard on each step of a direct request.',
 'shows': 'import hashlib\n'
          'from function_library.acquisition.evolutionary_history_evidence_acquisition import PublicClients, '
          'SourceSnapshot\n'
          '\n'
          'snapshot = SourceSnapshot("example", "https://example.org/a", {"q": 1}, '
          '"2000-01-01T00:00:00+00:00", b"abc", "text/plain", {})\n'
          'assert snapshot.sha256 == hashlib.sha256(b"abc").hexdigest()\n'
          'try:\n'
          '    snapshot.content = b"changed"\n'
          'except AttributeError:\n'
          '    pass\n'
          'else:\n'
          '    raise AssertionError("a snapshot cannot be changed")\n'
          '\n'
          'class Reply:\n'
          '    headers = {"Content-Length": "100"}\n'
          '    def __init__(self):\n'
          '        self.rest = b"x" * 100\n'
          '    def read(self, amount):\n'
          '        block, self.rest = self.rest[:amount], self.rest[amount:]\n'
          '        return block\n'
          '\n'
          'body, facts, failure = PublicClients._read_bounded_response(Reply(), 10)\n'
          'assert body == b"x" * 10 and failure == "provider_response_byte_limit"\n'
          'assert facts["body_complete"] is False and facts["retained_body_bytes"] == 10 and '
          'facts["observed_body_bytes"] == 11\n'
          'body, facts, failure = PublicClients._read_bounded_response(Reply(), 100)\n'
          'assert failure is None and facts["body_complete"] is True and facts["observed_body_bytes"] == 100',
 'runs': 'python',
 'seen_in': (('acquisition/evolutionary_history_evidence_acquisition.py',
              'SourceSnapshot; PublicClients._http and _read_bounded_response: the one transport and the '
              'bounded read'),
             ('acquisition/sequence_homology_evidence_acquisition.py',
              'the same code; ncbi_search and ncbi_sequence take an optional limit; the copy the search jobs '
              'and the sequence tools take their snapshots from'),
             ('acquisition/experimental_activity_evidence_acquisition.py',
              "the same class and transport, laid out on fewer lines; its error class is the older module's"),
             ('acquisition/gene_context_evidence_acquisition.py',
              "string_request, ucsc_request, ensembl_request: validate, ask the source's module for the "
              'request record, send it with its limit and no redirect, replace request with the validated '
              "arguments (and, for UCSC and Ensembl, the media type with the record's)"),
             ('acquisition/structural_homology_evidence_acquisition.py',
              'rcsb_entry, rcsb_structure_file, alphafold_prediction, alphafold_structure_file, emdb_entry '
              'and _bounded_provider_get: one GET with no spec record, the limit of the arguments, the '
              "client's timeout, no redirect, request replaced with the validated arguments"),
             ('acquisition/string_acquisition.py',
              'provider_request_spec and _request_spec_from_url: the request as a record and its derivation '
              'again from the saved address; MAX_RESPONSE_BYTES'),
             ('acquisition/ucsc_acquisition.py',
              'ucsc_request_spec: one fixed GET with its limit and no redirect in the record; '
              "_snapshot_response: the snapshot's request, address and media type are checked against the "
              'record'),
             ('acquisition/ensembl_acquisition.py',
              'ensembl_request_spec: a GET, or a POST with a query body and its content type; '
              '_snapshot_response: the method, address, body, headers and media type are checked against the '
              'record'),
             ('acquisition/rcsb_acquisition.py',
              'validate_rcsb_entry_arguments, rcsb_entry_url, rcsb_file_url; _response: the snapshot is '
              'checked against the arguments, its address and its limit'),
             ('acquisition/alphafold_acquisition.py',
              'validate_alphafold_file_association: the check the client repeats before it sends an '
              "advertised address; _response: the same check of the snapshot as RCSB's"),
             ('acquisition/emdb_acquisition.py',
              'validate_emdb_entry_arguments and emdb_entry_url; _response: the same check of the snapshot '
              "as RCSB's"),
             ('jobs/provider_jobs.py',
              'a job keeps the snapshot of its submission and of its result, and the snapshot a failure '
              'carries as an artifact')),
 'leads_to': [('acquisition/lessons/evolutionary_history_evidence_acquisition/PublicClients/each_method_is_one_lookup_that_decides_nothing_and_a_request_too_early_is_refused_with_how_long_to_wait.py',
               'the rule that each call is one lookup giving back one snapshot, and who waits, pages and '
               'retries'),
              ('acquisition/lessons/evolutionary_history_evidence_acquisition/AcquisitionError/a_failed_lookup_is_a_code_that_carries_what_came_back_and_whether_anything_was_sent.py',
               'the error that carries a snapshot when a reply arrived but the lookup failed'),
              ('acquisition/lessons/evolutionary_history_evidence_acquisition/PublicClients/an_installed_client_is_run_unchanged_and_the_one_http_exchange_it_makes_is_kept_from_outside.py',
               'how a snapshot is made when the source is reached through a client someone else installed'),
              ('acquisition/lessons/emdb_acquisition/emdb_entry_url/a_request_is_a_closed_checked_record_and_everything_sent_is_built_from_it_alone.py',
               "the closed request records whose validated arguments become the snapshot's request, and how "
               'a reader ties the snapshot back to them'),
              ('acquisition/lessons/alphafold_acquisition/resolve_alphafold_file_selection/ask_only_for_what_a_kept_reply_advertised_and_keep_a_fetched_file_by_its_bytes_unread.py',
               'where the advertised address of a structure file is selected and the association the fetch '
               'checks is made'),
              ('acquisition/lessons/emdb_acquisition/publish_emdb_entry_receipt/one_service_one_chain_the_reply_is_kept_before_it_is_judged_and_only_a_receipt_goes_back.py',
               'the chain one fetch is step 2 of where a service is asked through closed records: the '
               'checked request before it, and the record of the reply and the four-field receipt made after '
               'it')]}
