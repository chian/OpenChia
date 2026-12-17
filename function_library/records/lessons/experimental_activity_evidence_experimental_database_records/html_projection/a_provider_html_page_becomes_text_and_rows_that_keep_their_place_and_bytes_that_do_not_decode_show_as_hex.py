LESSON = {'topic': "A provider's HTML page is projected into readable text and into rows that keep their section, "
          'column headers, ids, place in the page and links, with bytes that are not UTF-8 shown as hex '
          'escapes at their byte offsets, no encoding guessed, and the original bytes kept as the source',
 'use_when': "reading a database's web page whose tables are built of tags or nested divs, that holds "
             'summary rows and expanded detail rows and may hold bytes of another encoding than it declares, '
             'where the Episode must find a row again by what it is, decide itself which rows are one '
             'experiment, and must not have units, symbols or names silently changed by a guessed encoding',
 'files': ('task.py',),
 'says': 'The point. One parse of the page gives two views and a report of what could not be read: the '
         'readable text (html_projection, html_text) and the rows and links that the record pages show and '
         'offer as next requests. Nothing is merged, dropped or guessed: every row keeps what it needs to be '
         'cited, and every byte that is not text is shown as what it is.\n'
         '\n'
         'Decoding. The bytes are decoded as UTF-8 (a leading byte-order mark allowed); each valid character '
         'is kept and each byte that does not decode is written into the text as a visible \\xNN escape. The '
         'decoding returned beside the text says: encoding utf-8, invalid_byte_count, invalid_span_count, '
         'the spans (start and end byte offset in the original bytes, and the bytes in hex), whether the '
         'list of spans was cut, and invalid_bytes_representation "literal_hex_escape; '
         'encoding_not_inferred". No other encoding is tried: the code\'s reason is that a mixed-encoding '
         'scientific page is not to be guessed at; the original bytes remain the source and the offsets '
         'identify the limited loss of the projection. The page of records of such a source carries the same '
         'decoding as text_decoding. If the projection itself fails, the capture step keeps the original '
         'response, marks the source unavailable with reason source_text_projection_failed and keeps the '
         "error as a diagnostic, so a fault of the provider's page is not reported as the Episode's bad "
         'arguments and the bytes are not thrown away.\n'
         '\n'
         'Text. Script and style are dropped; lines break at paragraphs, divs, table rows, headings, list '
         'items and line breaks; each table cell ends with " | "; spaces are collapsed and empty lines '
         'dropped.\n'
         '\n'
         'Rows, in document order in one list. A tr gives {section, columns}. A div whose class includes row '
         "(the page's own markup) gives a richer record: section, columns (its child divs of class cell or "
         'header), column_ids, the links inside it, its html id and classes, its place (line and column), '
         'its table id (the tab-number prefix of its id) and whether it is a header row (id ending _head). A '
         'row whose cells are all empty is dropped. After the parse every div row of a table is given the '
         "headers of that table's header row (the header row stays a row too). The section is the text of "
         'the last heading (h1 to h4) or the name of the last named anchor without a link, which is how this '
         'provider labels its sections; it is stamped on every row that follows. Links are kept with their '
         'text, in order, both for the whole page and inside the div row that holds them.\n'
         '\n'
         "Why it is built so. The provider's enzyme pages are built of div tables and can run to several "
         'megabytes; the reader keeps their section labels, column headers, row ids, places and citation '
         'links, expanded detail rows included. Collapsed summaries and expanded rows remain representations '
         'to interpret; they are not automatically separate experiments, so the reader neither merges nor '
         'drops them and leaves to the Episode which rows are the same experiment. Because a row carries its '
         'headers and section, a literal filter by organism, section or header finds it.\n'
         '\n'
         'For another provider: the class names row, cell and header, the id forms (tab number, _head) and '
         'the named anchors are those of the one provider this reads; a page of other markup gets the tr '
         'rows and the text, and its own div rules would be written the same way, from its own markup.\n'
         '\n'
         'Fixed numbers: at most 100 invalid spans are listed, while the counts cover all and '
         'invalid_spans_truncated says when the list was cut. This bounds the size of the record kept; no '
         'decision of an Episode turns on it, and the whole is measured by the counts.\n'
         '\n'
         'The three files are the same code; only their import lines differ.',
 'shows': 'from function_library.records.experimental_activity_evidence_experimental_database_records import '
          'html_projection, project\n'
          '\n'
          'text, decoding = '
          "html_projection(b'<h2>Km</h2><table><tr><td>a\\xff</td><td>b</td></tr></table>')\n"
          "assert text == 'Km\\na\\\\xff | b |'\n"
          "assert decoding['invalid_byte_count'] == 1 and decoding['invalid_spans'][0]['hex'] == 'ff'\n"
          "assert decoding['invalid_bytes_representation'] == 'literal_hex_escape; encoding_not_inferred'\n"
          '\n'
          'page = (b\'<a name="KM"></a><div class="row" id="tab12_head"><div '
          'class="header">Organism</div><div class="header">Km</div></div>\'\n'
          '        b\'<div class="row" id="tab12r0"><div class="cell">Homo sapiens</div><div '
          'class="cell">0.5</div></div>\')\n'
          "row = project(page, 'public.brenda.read', {'ec_number': '1.1.1.1'}, 'source_c', "
          "contains='sapiens')['records'][0]\n"
          "assert row['section'] == 'KM' and row['headers'] == ['Organism', 'Km'] and row['columns'] == "
          "['Homo sapiens', '0.5']\n"
          "assert row['html_id'] == 'tab12r0' and row['table_id'] == 'tab12' and row['record_index'] == 1",
 'runs': 'python',
 'with': ('html_text',),
 'seen_in': (('records/experimental_activity_evidence_experimental_database_records.py',
              '_html_decoding (the hex escapes and spans), _HTML (text, tr rows, div rows, sections, links), '
              '_html (headers given to rows), html_projection and html_text; project returns the decoding as '
              'text_decoding for a BRENDA page'),
             ('records/evolutionary_history_evidence_experimental_database_records.py',
              'the same code; only its import lines differ'),
             ('records/sequence_homology_evidence_experimental_database_records.py',
              'the same code; only its import lines differ'),
             ('acquisition/*_evidence_experimental_database_acquisition.py',
              'publish makes the readable text through html_projection for a complete HTML response, returns '
              'text_decoding, and on a failed projection keeps the source unavailable with a diagnostic')),
 'leads_to': (('records/lessons/experimental_activity_evidence_experimental_database_records/read_records/a_database_response_is_shown_as_pages_of_its_own_records_and_each_measurement_by_where_it_sits.py',
               'how these rows and links are paged, filtered and offered to the Episode as ready next '
               'requests'),
              ('acquisition/lessons/experimental_activity_evidence_experimental_database_acquisition/publish/a_response_is_kept_whole_as_a_source_with_its_outcome_and_unavailable_is_said_with_its_reason.py',
               'the capture step that makes the readable text through this projection and keeps a failed '
               'projection as unavailable with its reason'))}
