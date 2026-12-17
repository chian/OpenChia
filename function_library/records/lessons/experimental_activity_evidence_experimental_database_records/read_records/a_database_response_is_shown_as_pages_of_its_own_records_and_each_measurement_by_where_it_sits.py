LESSON = {'topic': 'An Episode that must score on a number held in a database response is shown pages of the '
          "response's own records, made only from a complete, successful response it received: each "
          'measurement cell carries a selector (source, row, field) that holds no number, the page says how '
          'many rows are held and matched and where both the held rows and the provider continue, and the '
          "provider's own links come as ready next requests",
 'use_when': 'letting an Episode look through what a public database sent back (search hits, assay '
             'activities, kinetic parameters, deposited scores, a web page of an entry) in pages it asks '
             'for, pick the measured value it will be judged on without typing or rounding it, and tell "not '
             'in what is held" from "not in the database"',
 'files': ('task.py',),
 'says': 'The point. A captured response is kept whole as a source; the Episode never sees it as one blob '
         "and never copies a number out of it. It sees pages of the response's own rows, each row summarized "
         'by the fields that identify it (a row of a table or of a web page is shown whole), its values '
         'included so that the Episode can choose, and every cell that is a measurement carries a selector '
         '{kind: database_measurement, source_ref, record_index, field, metadata_source_ref}: a place, never '
         'a value. The Episode hands that selector to the grader as the quantity assessed, and the '
         'measurement reader reads the value, unit, relation and native type again from the kept bytes. '
         'Search results are discovery leads: the Episode chooses records and reads the actual assay and its '
         'publication before it judges; a page decides nothing about the evidence.\n'
         '\n'
         'The path. (1) At capture (publish of the acquisition) the whole response is kept with the request '
         'that made it and its transport outcome, and the first page is made with project at offset 0, limit '
         '10. (2) Later pages, and pages narrowed by literal terms, come from read_records, one step of a '
         'go. (3) The Episode puts a selector in the effect role of the grading input. (4) read_measurement '
         'opens the kept bytes, goes to the row and field, and takes what the provider wrote.\n'
         '\n'
         'Only a complete, successful response the Episode received is paged. read_records checks, in this '
         'order, and raises a coded ContractError at the first that fails, repairing nothing: the source is '
         'one the Episode was handed and lies, with every source it derives from, inside its scope '
         '(received_source); the request is read back from the store, not taken again from the caller, and '
         "its provider must be the source's (source_request); the stored outcome must be status 200 with a "
         'complete body. Only then are the original bytes (never the readable text) projected. A failed or '
         'cut-off capture is unavailable, never an empty page. The capture step makes the same distinction '
         'and is stricter: it also treats a truncated body, a capture failure, a body capture error or a '
         'byte limit reached as incomplete, and it turns a response the page maker cannot parse into status '
         'unavailable with reason provider_representation_unrecognized and a kept diagnostic, where '
         'read_records lets the parse error raise. The measurement reader checks status 200 and a complete '
         'body once more before it reads a cell. Use this order wherever code reads back what an earlier '
         'step captured: custody and scope before bytes, the recorded outcome before the content, the stored '
         'request instead of arguments supplied again.\n'
         '\n'
         'One numbering. native_rows decides once what one record is for each provider and shape (a SABIO-RK '
         'entry; a row of a parsed BRENDA page, table rows and div rows in document order; a BRENDA graph '
         'binding; the ChEMBL list under the collection, or the one record read; a MaveDB score set of a '
         'search, the metadata record, or a row of a scores or counts table; a PubChem assay id of a search, '
         'each description, each summary, or a row of a results table). The page maker calls it, and the '
         'measurement reader calls it for the MaveDB and PubChem tables and indexes the same lists for '
         'SABIO-RK and ChEMBL, so a row number means one row of the kept response. A CSV table must have '
         'present, distinct headers and every row exactly as many cells, or it is refused, not repaired. '
         'PubChem rows whose PUBCHEM_SID is not a number are dropped before numbering: they are annotation '
         "rows, not measurements on a substance. record_index is the row's place among ALL held rows, taken "
         'before the filter and the offset, so a selector is valid whatever page or filter showed it.\n'
         '\n'
         'Selectors only on measurement cells, and only where the reader can read them (summarize, '
         'selector). SABIO-RK: each kinetic parameter, field parameter:i. ChEMBL: an activity row, field '
         'standard_value (the reader also accepts value). MaveDB: in a scores row every field but the '
         'identifying accession, hgvs_nt, hgvs_splice and hgvs_pro; a counts row is shown with no selector. '
         'PubChem: in a results row every column not beginning PUBCHEM_. Where a number cannot be understood '
         'from its row alone (MaveDB scores and counts, PubChem results) the record says metadata_required '
         'with the score set urn or assay id, and the Episode names the source holding that metadata as '
         'metadata_source_ref; the reader refuses a score or result whose metadata is missing, not the '
         'matching one, or does not declare that column. A BRENDA page row and a BRENDA graph binding carry '
         'no selector: the measurement reader reads only SABIO-RK, ChEMBL, MaveDB and PubChem, and a number '
         'in a BRENDA table is read by the ordinary literal-source readers (the kinetic reader takes a '
         'parameter with its unit in a separate header). Beside the identifying fields a record names what '
         'comes next: a read_query (the SABIO-RK entry id; the MaveDB score set metadata; for a graph '
         'binding the EC number and numeric reference id taken from the native identifiers, because the '
         'provider labels EC classes with enzyme names). The original bytes stay the source, so a field not '
         'shown is not lost.\n'
         '\n'
         'What a page says (project). retained_record_count is how many rows the response holds, '
         'matching_retained_records how many pass the filter, reported_total what the provider says exists '
         "(None when it says nothing); the three are never mixed. The filter is the Episode's: every term of "
         'contains and contains_all must occur, ignoring case, in the JSON text of the whole row, native '
         'field names, headers and section labels included. There are two continuations, and they are '
         'different requests: next_records_query asks for the next held rows (None when no matching row is '
         'left); next_query asks the provider for a NEW capture, built from what the provider reported '
         '(SABIO-RK page against total_pages; the ChEMBL offset of page_meta.next; the MaveDB search count '
         'against the rows seen; PubChem retstart against count). The BRENDA graph search and the MaveDB '
         'score and count tables report no total, so they give a next_query when the rows returned fill the '
         "request's limit (10 and 100 when the request names none); PubChem results, BRENDA pages and "
         'single-record reads without page_meta give none. coverage says in a sentence what the page does '
         'not prove ("selected provider query and page"; "retained result rows; scores and counts require '
         'matching assay metadata"; "retained_public_page; no exhaustive database absence claim"; for the '
         'graph "discovery metadata, not kinetic measurements or exhaustive coverage"). An empty page '
         "describes that query only. A PubChem search page also carries the provider's query translation and "
         'warnings.\n'
         '\n'
         "The provider's own links as next requests (a BRENDA page). Each link is made absolute and kept "
         "only on the provider's three hosts; a literature.php link with an EC number and a numeric "
         'reference becomes {ec_number, reference_id}, an enzyme.php link {ec_number}; other links are '
         'dropped and each request is listed once, with its label and URL. A link of the full-text results '
         "page that asks for hits of a category in the provider's own field list (BRENDA_FIELDS) becomes a "
         'search request {query, result_field, include_text_mining, fields, max_bytes} under '
         'search_result_queries, which the same search tool follows. Links are read from the whole page and '
         'paged apart from the records (by the same offset and limit as the records, unfiltered), with their '
         'own count and next_links_query; record_links_scope says the record filter does not apply to them. '
         'So the Episode follows a lead by asking for a tool request, never by writing a URL.\n'
         '\n'
         'When another design is right: a number printed in a paper, which no response row holds, enters the '
         'grader as a number with its printed unit in the text or through a reader of a received component; '
         'a selector is for a number a database response holds in a row.\n'
         '\n'
         'Fixed numbers. The page holds 10 records unless the Episode asks otherwise; the schema '
         '(reader_schema) takes limit 1 to 100, offset from 0, contains up to 500 characters, contains_all '
         'up to 10 distinct terms. These are the size of a view and of a request: the Episode chooses limit, '
         'offset and terms, so none takes a decision from it. The defaults 10 and 100 in the continuation '
         "are the provider requests' own defaults, used only to tell whether a page came back full. The "
         "three hosts and the link paths are the provider's own. Status 200 is the only success accepted.\n"
         '\n'
         'The three files are the same code; only their import lines differ (the kind of evidence whose '
         'domain, source-location reader and acquisition they bind). Which Episode binds which differs: see '
         'seen_in.',
 'shows': 'import json\n'
          'from function_library.records.experimental_activity_evidence_experimental_database_records import '
          'project, native_rows\n'
          '\n'
          "raw = json.dumps({'page_meta': {'total_count': 3, 'next': '/x?offset=2&limit=2'}, 'activities': "
          '[\n'
          "    {'activity_id': 1, 'standard_value': '6.0', 'standard_units': 'nM', 'standard_type': "
          "'IC50'},\n"
          "    {'activity_id': 2, 'standard_value': '9.0', 'standard_units': 'nM', 'standard_type': "
          "'Ki'}]}).encode()\n"
          "page = project(raw, 'public.chembl.read', {'collection': 'activities', 'record_id': 'CHEMBL1'}, "
          "'source_a', contains='ki')\n"
          "assert page['retained_record_count'] == 2 and page['matching_retained_records'] == 1\n"
          "assert page['records'][0]['measurement_selector'] == {'kind': 'database_measurement', "
          "'source_ref': 'source_a',\n"
          "    'record_index': 1, 'field': 'standard_value', 'metadata_source_ref': None}\n"
          "assert page['next_records_query'] is None and page['reported_total'] == 3 and "
          "page['next_query']['offset'] == 2\n"
          '\n'
          "table = b'PUBCHEM_SID,PUBCHEM_RESULT_TAG,Standard Value\\n,,\\n5,1,2.0\\n'\n"
          "assert native_rows(table, 'public.bioassay.read', {'section': 'results'}) == [\n"
          "    {'PUBCHEM_SID': '5', 'PUBCHEM_RESULT_TAG': '1', 'Standard Value': '2.0'}]\n"
          "record = project(table, 'public.bioassay.read', {'aid': 9, 'section': 'results'}, "
          "'source_b')['records'][0]\n"
          "assert list(record['measurement_selectors']) == ['Standard Value'] and "
          "record['metadata_required'] == 9\n"
          '\n'
          'html = (b\'<div class="row" id="tab1r0"><div class="cell">Km 0.5 <a '
          'href="/literature.php?e=1.1.1.1&r=42">[1]</a></div></div>\'\n'
          '        b\'<a href="https://example.org/x">elsewhere</a>\')\n'
          "page = project(html, 'public.brenda.read', {'ec_number': '1.1.1.1'}, 'source_c')\n"
          "assert 'measurement_selector' not in page['records'][0]\n"
          "assert [link['read_query'] for link in page['record_links']] == [{'ec_number': '1.1.1.1', "
          "'reference_id': 42}]",
 'runs': 'python',
 'with': ('project', 'summarize', 'selector', 'native_rows', 'source_request', 'reader_schema'),
 'seen_in': (('records/experimental_activity_evidence_experimental_database_records.py',
              'read_records (the checks before a page), native_rows (one numbering), summarize and selector '
              '(identifying fields, selectors on measurement cells only), project (counts, the two '
              "continuations, coverage, the provider's links). This copy is the one the experimental "
              'activity evidence Episode offers; its measurement reader and grading inputs take the '
              'selectors'),
             ('records/evolutionary_history_evidence_experimental_database_records.py',
              'the same code, importing the evolutionary history evidence domain, source-location reader and '
              'acquisition; its measurement reader and the grading inputs that call it are in the library, '
              'and no tool registry of the library offers this copy'),
             ('records/sequence_homology_evidence_experimental_database_records.py',
              'the same code, importing the sequence homology evidence domain, source-location reader and '
              'acquisition; its tool registry offers it, and the library holds no database-measurement '
              'reader for this evidence, so its selectors are shown but read by no grader here'),
             ('acquisition/experimental_activity_evidence_experimental_database_acquisition.py',
              'publish: the whole response kept with its request and outcome, the stricter completeness '
              'test, and the first page through project; BRENDA_FIELDS is the field list search links are '
              'matched against'),
             ('acquisition/*_evidence_experimental_database_acquisition.py',
              'the same capture step for the other kinds of evidence'),
             ('readers/experimental_activity_evidence_source_locations.py',
              'received_source: custody and scope, checked before any bytes are opened'),
             ('readers/*_evidence_experimental_database_measurements.py',
              'read_measurement, the other end of the selector: the same completeness check, native_rows on '
              'the kept bytes, the same row and field'),
             ('tools/experimental_activity_evidence_tools.py',
              '_EXPERIMENT_RECORDS_DESCRIPTION is what the Episode is told the tool gives; _perform hands '
              'its permitted references to read_records'),
             ('tools/sequence_homology_evidence_tools.py',
              'offers source.experimental.records with its own description of what the records locate'),
             ('episodes/gene_annotation/experimental_activity_evidence/task.py',
              'definitions() offers source.experimental.records with reader_schema; '
              'source_experimental_records runs it as one step of a go'),
             ('literature/*_evidence_literature_assay_grading_inputs.py',
              'a database_measurement is accepted for the effect role only'),
             ('literature/*_evidence_literature_assay_grading_prompt.py',
              'the instruction to use a selector directly as the effect')),
 'leads_to': (('records/lessons/experimental_activity_evidence_experimental_database_records/html_projection/a_provider_html_page_becomes_text_and_rows_that_keep_their_place_and_bytes_that_do_not_decode_show_as_hex.py',
               "how a provider's web page becomes the rows and links this page shows, with bytes that do not "
               'decode shown as they are'),
              ('acquisition/lessons/experimental_activity_evidence_experimental_database_acquisition/publish/a_response_is_kept_whole_as_a_source_with_its_outcome_and_unavailable_is_said_with_its_reason.py',
               'the capture step that keeps the response whole with its outcome, makes the first page, and '
               'says unavailable with its reason'),
              ('readers/lessons/experimental_activity_evidence_experimental_database_measurements/read_measurement/a_model_names_the_place_of_a_database_cell_and_code_reads_it_from_a_complete_request_keyed_by_the_providers_own_identifiers.py',
               'the other end of the selector: how code reads the value from the kept bytes and keys it by '
               "the provider's own identifiers"),
              ('literature/lessons/evolutionary_history_evidence_literature_assay_grading_inputs/read_assay_grading_inputs/a_held_cell_or_printed_number_enters_the_common_sheet_as_one_operand_routed_by_its_quantity_keeping_its_limits_origin_and_measurements.py',
               'the whole set of operands a grader takes, of which a database measurement is one, and the '
               'route for a number printed in a paper'))}
