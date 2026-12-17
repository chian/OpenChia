LESSON = {'topic': "Keep a provider's response whole as a source before anything is read from it, and report a failed "
          'or incomplete capture as unavailable with its reason, never as an empty result',
 'use_when': 'an Episode fetches from a public provider and decides later what the response means; designing '
             'what a fetch step records and what it reports back, including how a failed, truncated or '
             'unreadable response is told apart from a successful search that found nothing',
 'files': ('task.py',),
 'says': "The path. The Episode chooses one operation and its arguments. The registry's _acquisition_request "
         "returns request and its arguments; the registry runs it and gets the snapshot; the registry's "
         '_perform passes that snapshot to publish(registry, operation, arguments, snapshot). publish makes '
         "the source and the first page of its records (with the records module's project); the Episode's "
         'later pages come from the records reader (the lessons on the records module say how that page is '
         'read, which checks it makes and how a selector names a cell), and a measurement is later read '
         'again from the kept bytes. Fetching, keeping and reading are three separate steps.\n'
         '\n'
         'What publish does, in order. (1) It refuses a snapshot whose recorded operation or arguments are '
         'not the ones being published (experimental_database_selected_request_mismatch). (2) It works out '
         'whether the capture is complete: the status is the one in the transport outcome, and the body '
         'counts as complete only if the transport says body_complete is true and none of truncated, '
         'capture_failure, body_capture_error or body_limit_exceeded is set in the transport, the response '
         'or the capture. (3) A complete 200 response of media type text/html is given a readable text '
         'projection; if that fails the original is kept anyway and the failure is kept as a diagnostic '
         'artifact. (4) It registers the response as a source with its bytes, its media type, its text when '
         'there is one, and the accession it can take from the arguments (entry_id, aid, record_id or urn), '
         'under the service name experimental.<provider>. (5) It returns the result and the list of source '
         'ids it made.\n'
         '\n'
         'The result says what was captured and how to read it: version experimental_database_source, '
         'provider, operation, source_ref, artifact_ref, http_status, captured_bytes, capture_complete, '
         'source_format, a read_query (the source, as readable text when text was made and as the original '
         'otherwise), a records_query, and a qualification sentence saying that what the response holds is '
         'source discovery and deposited measurements, and that the actual construct, protocol, controls and '
         'original experiment are to be assessed before scoring. Nothing in it chooses a match or says a '
         'measurement is evidence.\n'
         '\n'
         'Unavailable is a fact about the capture, said with its reason. If the status is not 200 or the '
         'body is not complete, status is unavailable and reason is the failure the transport named (for '
         'example a provider byte limit), else http_response_unsuccessful, else http_response_incomplete; '
         'when the transport reports the byte limit it applies, response_byte_limit is returned, so that the '
         'Episode can ask again with a larger max_bytes. A failed text projection gives reason '
         'source_text_projection_failed. A body whose shape the page maker does not recognize (a ValueError, '
         'TypeError or KeyError while projecting) gives provider_representation_unrecognized with the '
         "error's type and a diagnostic artifact. Only a complete 200 response whose projection works is "
         'available, and only then does the result carry the first page of records.\n'
         '\n'
         'Why it is built so. The original bytes are the custody: whatever the reader cannot make of a '
         "response, the response is still kept, so a provider's odd representation is not lost and is not "
         'reported as the Episode\'s own invalid arguments (the code\'s comment: "A provider representation '
         'error must not discard the response or masquerade as invalid caller arguments"). A failed or '
         'truncated request is unavailable, and an empty page describes that query only: if both were '
         'returned as an empty result the Episode would read a failed fetch as absence of evidence. The '
         'qualification sentence travels with every result: it says the response is source discovery and '
         'deposited measurements, to be assessed before scoring.\n'
         '\n'
         'Use the same order in another fetch step: check what was asked, work out whether the capture is '
         'whole, keep the bytes, then make the readable view; and let the result say why a capture is '
         'unavailable.\n'
         '\n'
         'Fixed numbers: status 200 is the one success accepted. The first page is made with the records '
         "reader's own defaults (offset 0, limit 10). Neither takes a decision from an Episode: the Episode "
         'asks for other pages with the records reader.',
 'seen_in': (('acquisition/sequence_homology_evidence_experimental_database_acquisition.py',
              'the same publish; for an Episode looking for experimentally characterized homologs, whose '
              'tools file calls it from _perform and whose records tool is described as locating the '
              'characterized homolog and its source evidence'),
             ('acquisition/evolutionary_history_evidence_experimental_database_acquisition.py',
              'the same publish; no tool file of the library calls it, only the records module of this kind '
              'of evidence imports the copy'),
             ('tools/experimental_activity_evidence_tools.py',
              '_acquisition_request and _perform: the registry runs request, then hands the snapshot to '
              'publish, and routes source.experimental.records to the records reader'),
             ('tools/sequence_homology_evidence_tools.py',
              'the same two routes for the sequence homology copy'),
             ('episodes/gene_annotation/experimental_activity_evidence/task.py',
              'run_registry_tool runs one operation as one step of a go and a failed selected operation '
              'becomes an outcome of that go'),
             ('records/experimental_activity_evidence_experimental_database_records.py',
              'project and html_projection, called here to make the first page and the readable text')),
 'leads_to': (('records/lessons/experimental_activity_evidence_experimental_database_records/read_records/a_database_response_is_shown_as_pages_of_its_own_records_and_each_measurement_by_where_it_sits.py',
               'the first page this step returns and its continuations, the checks made when a later page of '
               'the kept response is read, and how a number held in it reaches a grader'),
              ('records/lessons/experimental_activity_evidence_experimental_database_records/html_projection/a_provider_html_page_becomes_text_and_rows_that_keep_their_place_and_bytes_that_do_not_decode_show_as_hex.py',
               'how the readable text of an HTML page is made, and what is kept when that projection fails'))}
