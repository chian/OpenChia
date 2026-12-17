LESSON = {'topic': 'Reading pages from an outside data service into controlled data: one frozen table says what every '
          'field is and every layer reads it, a reply is read only after it is shown to answer the request '
          'that was saved, every value is kept as the source wrote it with a number projected only where the '
          'table allows, and a kept sheet is trusted again only by making it over',
 'use_when': "an Episode's step fetches rows or category counts from an outside database or search service, "
             'the reply bytes are kept, and what the reply says is to become data that later steps select '
             "from, count, calculate with and cite; the service's fields differ in what can be filtered, "
             'sorted or taken as a number, its declared types are not fully dependable (numbers sent as '
             'text, fields absent or null, numbers too large for a float, integers that are only '
             'identifiers), and a later step must be able to tell a value that was never asked for from one '
             'the source did not have',
 'files': ('task.py', 'messages/final_to_parent.py'),
 'with': ('validate_data_sheet', 'extract_collection_rows'),
 'says': 'The point: a reply from an outside service is turned into controlled data along one path, and '
         "every step of the path reads the same frozen table of the service's fields instead of working "
         "anything out from a field's name or type. Before a request is sent the table refuses what the "
         'service cannot answer; when the reply comes it is first shown to be the reply to the request that '
         'was saved, and only then read; each value is kept as the source wrote it, beside the reason it is '
         'missing or not a number; and a sheet read back from where it was kept is trusted only after it is '
         'made over from what it holds. parse_data_snapshot fetches nothing, retries nothing, follows no '
         'page and scores nothing: it returns a status, a sheet or none, the failures and the hash of the '
         'kept bytes, and the kept bytes stay the source of every field not selected and every value that '
         'could not be read.\n'
         '\n'
         'THE TABLE. One table, written as code with a version label, holds for each collection the field '
         'that names one of its rows (its unique key), the hash of the schema it was written from (no '
         'function reads that hash), and for each field the same seventeen properties, all written out: the '
         "service's own type, whether it holds a list, whether it is indexed and stored, whether an exact, "
         'range or existence filter, a sort and a facet are supported, whether it is projected as a number, '
         'the text form of a number sent as text, the kind of quantity, the unit and what the unit rests on, '
         'the coordinate convention, and the observed variants. Nothing is read from a file, discovered or '
         'refreshed at run time, and no capability is inferred: in this table the capabilities follow the '
         'type (plain text takes exact, existence, sort and facet, a list no sort; case-insensitive text '
         'only existence, and sort when it holds one value; numbers exact, range and existence, and sort '
         'when they hold one value, never facet; booleans no range and no facet; the text of a sequence and '
         "a family's product text are not indexed and take nothing), and they are still written row by row. "
         'A field being in the table does not claim the service fills it; whether a row has a value is found '
         "by reading. Being a number to calculate with is a column of its own and not the service's type: a "
         "genome's length, a feature's lengths, a count, a score are quantities; a taxon id, a gene id, a "
         'genetic code stay metadata, and the derived lists of numeric and metadata fields are what '
         'selections are checked against, so an identifier cannot be handed on as something to sum. Three '
         'text fields carry the grammar their text must fit (an e-value as a finite non-negative decimal or '
         "scientific number; a variant's genome count and a set's entity count as non-negative decimal "
         'integers); a protein-interaction score declared as a list of text but sent as a JSON number is '
         "written as an observed variant of that field, in data and not in code. A quantity's kind is the "
         'collection and field joined by a dot, so two fields of one name in different collections are never '
         "the same quantity. A unit is written only for five lengths, on the basis 'field_definition'; every "
         "other quantity has no unit and the basis 'unknown', so the molecular measurement fields carry none "
         'and their units come only from records a supplier hands in. A coordinate convention is written '
         "only for a feature's start and end ('one_based_inclusive'), and no function reads that column. "
         'Beside the table are closed lists: the reasons a value is unavailable (not selected, absent, null, '
         'not measured, a missing page, join key or record, an ambiguous join, unknown units, an inexact or '
         'conflicting population, partial results, an incomplete transport and the rest), the issue codes, '
         'each issue carrying its phase (transport, format, field, population, join or projection), the '
         'seven measurement slots every measurement row has, and the seven metadata fields the service does '
         'not hold and a supplier must hand in.\n'
         '\n'
         'THE TWO COPIES OF THE TABLE: a variation of arrangement, not of behaviour. The same table is kept '
         "once for each kind of evidence that fetches from this service, and each kind's request check "
         "imports its own copy, so neither kind's code imports the other's. The copies hold the same "
         'collections, fields, properties and version label, so a request prepared under either has the same '
         'population key. The gene-context copy is the one the reader of replies, the selectors, the join of '
         'measurements, the feature sequences and the publication import; it lists one more issue code than '
         "the other, 'bvbrc_expected_native_row_array', which the data client raises when a reply to the "
         "plain form of request is not an array of rows and which the receiver's projection treats as an "
         'unverified format, and its docstring names the hash of the contract it was written from. The '
         'sequence-homology copy is read only by its own request check (the registry and the version label); '
         "its list of issue codes is the nineteen of the form's closed list. A designer who adds a kind of "
         'evidence that fetches from the same service makes the same copy and keeps it equal, since the '
         'version label goes into every population key.\n'
         '\n'
         'BEFORE THE REQUEST IS SENT. The request check refuses with a code what the table does not allow '
         '(an unknown collection or field, an operator the field does not support, an operand whose type '
         "does not fit the field's type, a sort or facet the field does not take). A lookup of records by a "
         'batch of keys passes because each key is plain text with exact filtering; a search by words in '
         'case-insensitive text is refused by this table. For a page request the request builder adds the '
         "collection's unique key to the fields asked for (it is the only field when none were asked) and as "
         'the last sort key unless the sort already names it (the only one when no sort was asked), records '
         "that it did, and for every request puts the table's version label into the record of the "
         'population whose hash is the population key.\n'
         '\n'
         'THE REPLY IS SHOWN TO ANSWER THE SAVED REQUEST, THEN READ. The order is the point. The saved '
         'prepared request must agree with itself: the effective request is the original with its defaults '
         '(25 rows a page) and the unique key added, the population key is the digest of what defines the '
         'population, the address is the base address, the collection and the parameters in order, the '
         'headers are the expected ones. The transport record must agree with it: the same address asked and '
         'finally reached, the same method, no body, no automatic redirect, each expected header once with '
         'its exact value, and no authorization, proxy-authorization or cookie header. The query text itself '
         'is not rebuilt: its origin is the saved prepared request. Any disagreement, or a saved request '
         "that does not parse, gives a failed result 'bvbrc_response_request_mismatch' (a wrong service name "
         "'bvbrc_response_service_mismatch'), never a sheet read from the reply to some other question. What "
         'the source did wrong is then reported by how much survives. Failed, no sheet: a status outside '
         '200-299, a media type other than application/solr+json, a body that is not valid JSON (an object '
         'naming a key twice and the words NaN or Infinity count as invalid), a body that is not the '
         "envelope of a response with a list of documents ('bvbrc_native_error' when it has an 'error' key, "
         "otherwise 'bvbrc_expected_solr_response'). Partial, the sheet kept: a body not captured whole, a "
         'native error beside a well-formed envelope, an invalid row or cell, a count that cannot be '
         'trusted, a page the source flags as partial, a header that disagrees with the body. Complete: none '
         'of these. A body is whole only on an explicit fact that it was captured whole and, when a length '
         'header is given with no content encoding, that length equals the bytes kept; an HTTP success is '
         'never taken for it. The failures are all issues but the one warning of an observed variant. A '
         "caller's wrong input (not a kept snapshot, content not bytes) raises ValueError and is never "
         'coerced; what the service sent that cannot be used is returned, because it is a finding about the '
         'source to be kept. The sheet records its custody (the hash of the kept bytes, the time, the '
         "addresses, the media type, the hash of the prepared request, the table's version label) and a "
         'qualification of what held (service, request, transport, format, population, partial results, '
         'fields).\n'
         '\n'
         'EACH VALUE AS THE SOURCE WROTE IT. The JSON is decoded with every number held as its own text, so '
         'for each row and selected field a cell keeps four things a simple reader would run together. '
         'Presence: absent (no such key), null, or present. Shape: scalar, array or object. Atoms: each '
         'value as a kind (null, string, number, boolean), a number with its original text beside the number '
         "projected from it, so 50.50 is kept as '50.50' and 50.5, an integer of any length is exact, and a "
         'token that fits no finite float (1e999, or a nonzero number that rounds to zero) has no value and '
         "the status 'unrepresentable' (or 'invalid' when the value also does not match the table), never "
         'infinity or zero. Status: valid, invalid, unrepresentable or missing, with whether the value '
         'matched the table (an integer type needs an integer token, a float any number, a boolean a '
         'boolean, any other type a string; and one value or a list as declared). A mismatch is invalid with '
         'its atoms kept; a value with objects or lists inside is invalid and kept only at its place in the '
         'raw bytes, never flattened and never given a made-up null atom. An observed variant is accepted, '
         "marked 'observed_exception' with the warning 'bvbrc_schema_observed_variant', and is no failure. "
         'Absent and null are no failures either: what a missing field means is left to the step that asked. '
         'A row is valid when none of its issues is a failure, partial when some is, invalid when it is not '
         'an object; a row whose unique key is not a non-empty string has no identity and gets '
         "'bvbrc_missing_native_identity'. Every row and cell has a key made from the hash of the kept bytes "
         'and its position, and a path in the bytes, so a value cited later is found again in what was kept. '
         'For each field the table projects as a number, a numeric cell beside the cell says where the '
         "number came from: a JSON number is 'reported'; text is read as a number only under the field's "
         "grammar ('parsed_numeric_text', derived from text); text with no grammar is 'incompatible' with "
         "the reason 'native_format_unverified', because the reader does not guess that text is a number; "
         'text that breaks its grammar or is negative is invalid; absent and null each have their reason. '
         'Unit and kind come from the table, and the denominator is always unknown here.\n'
         '\n'
         'UNSELECTED IS NOT MISSING. extract_collection_rows(sheet, fields=(...)) chooses columns from a '
         'page already read: it checks the sheet first, keeps every row in order with its key, path and '
         'identity, keeps each cell the page carried as it was read (an absent or null one stays missing), '
         "makes a field the page never asked for a cell with presence and status 'unselected' and the "
         "numeric reason 'not_selected', rebuilds the numeric cells, and carries the sheet's issues whole, "
         "so a failure of the page is not lost by looking at fewer columns. 'Unselected' says nothing was "
         'asked, so nothing is said of the source. It is made only here: the reader marks every cell it '
         'makes selected, and the check of a kept sheet refuses an unselected cell. It refuses a category '
         'sheet, a field list that is not a tuple of distinct names, and a field the table does not know.\n'
         '\n'
         'A KEPT SHEET IS TRUSTED AGAIN BY MAKING IT OVER. validate_data_sheet returns a detached copy of a '
         'sheet that holds together and raises ValueError with a code when it does not. It checks the closed '
         'shape, then makes each cell again from its own atoms with the same function that read the reply '
         "and the numeric cells again from the cells, and compares; it checks each row's key, path, identity "
         "and status, a number's text against the number stored, the counts of rows against the rows, the "
         "mode, and for a category sheet each bucket's key, path and term and the window and completeness "
         'the buckets give. A partial sheet, or one that records a population conflict, is valid and stays '
         'usable with its reasons. It checks relationships inside the sheet, not who made it, and it leaves '
         'the count and population parts for the calculators to compare. The two calculators of a page, the '
         "receiver's projection, the publication and the extraction each open by calling it, so none works "
         "on a sheet unchecked in the same call. The cost is that it repeats the reader's logic, and the two "
         'change together.\n'
         '\n'
         'When to use this design: where the same service is read through several layers (request, reply, '
         'selection) and later steps count, calculate and cite what was read. Without the table, the layers '
         'disagree about a field and a request fails late, an identifier is summed, or a label is asked for '
         'as a quantity. Without the check before the read, a reply to another page, filter or field list is '
         'read as the answer. Coercing each value to its declared type with None or zero for what does not '
         'convert lets a bad value look measured and loses why a number is missing. Where values are only '
         'shown to a reader and never calculated from, the numeric columns and cells are more than is '
         'needed. Where one small reader needs only a few collections, a smaller table is enough: the '
         'literature arm keeps its own table of only four collections, and it allows an exact filter on '
         'case-insensitive text as a whole-value phrase match, which this table refuses.\n'
         '\n'
         'Fixed numbers: the page size 25, the sort on the unique key, the expected headers and the one '
         'media type accepted are restated by the reader only to check that the saved request carries what '
         'the encoder produced; the two grammars, the five unit fields, the two coordinate fields and the '
         'counts of the table (22 collections, 318 fields, seventeen properties, 24 reasons, 20 issue codes '
         'in one copy and 19 in the other, seven measurement and seven supplied fields) are what the frozen '
         'table records of the service. All are applied by automatic code; no decision of an Episode turns '
         'on them.',
 'shows': 'import copy\n'
          'import json\n'
          'from function_library.acquisition.gene_context_evidence_acquisition import SourceSnapshot\n'
          'from function_library.acquisition.gene_context_evidence_bvbrc_data_query import '
          'encode_native_query\n'
          'from function_library.readers.bvbrc_data_readers import parse_data_snapshot, validate_data_sheet, '
          'extract_collection_rows\n'
          'from function_library.readers.gene_context_evidence_bvbrc_data_fields import FIELD_REGISTRY\n'
          '\n'
          'genome = FIELD_REGISTRY["genome"]["fields"]\n'
          'assert genome["genome_length"]["numeric_projection"] and genome["genome_length"]["unit_code"] == '
          '"nucleotide"\n'
          'assert not genome["taxon_id"]["numeric_projection"]\n'
          '\n'
          'request = {"version": "bvbrc_data_request", "collection": "genome", "mode": "page", "filters": '
          '[],\n'
          '           "fields": ["genome_length", "gc_content"]}\n'
          'prepared = encode_native_query(request, base_url="https://www.bv-brc.org/api")\n'
          'assert prepared["effective_request"]["fields"] == ["genome_length", "gc_content", "genome_id"]\n'
          'native = prepared["native_request"]\n'
          'q = native["query_parameters"][0]["value"]\n'
          'transport = {"status": 200, "header_items": [], "effective_url": native["url"], '
          '"automatic_redirects": False,\n'
          '             "body_complete": True, "request": {"method": native["method"], "url": '
          'native["url"],\n'
          '                                                "headers": native["headers"], "body": None}}\n'
          'docs = \'[{"genome_id": "a", "genome_length": 4411532, "gc_content": 50.50}, {"genome_id": "b", '
          '"genome_length": null}, {"genome_id": "c", "genome_length": "12"}, {"genome_id": "d", '
          '"gc_content": 1e999}]\'\n'
          'body = (\'{"responseHeader": {"status": 0, "params": {"q": %s, "fq": "public:true"}}, "response": '
          '{"numFound": 4, "start": 0, "numFoundExact": true, "docs": %s}}\' % (json.dumps(q), '
          'docs)).encode()\n'
          '\n'
          'def kept(url):\n'
          '    return SourceSnapshot("bvbrc_data", url, prepared["effective_request"], "t", body, '
          '"application/solr+json", transport)\n'
          '\n'
          'refused = parse_data_snapshot(kept(native["url"] + "&x=1"), prepared=prepared)\n'
          'assert refused["status"] == "failed" and refused["sheet"] is None\n'
          'assert refused["failures"][0]["code"] == "bvbrc_response_request_mismatch"\n'
          '\n'
          'result = parse_data_snapshot(kept(native["url"]), prepared=prepared)\n'
          'assert result["status"] == "partial"\n'
          'a, b, c, d = result["sheet"]["rows"]\n'
          'assert a["cells"][1]["atoms"][0]["number_lexeme"] == "50.50" and '
          'a["cells"][1]["atoms"][0]["number_value"] == 50.5\n'
          'assert a["numerical_cells"][0]["status"] == "reported" and a["numerical_cells"][0]["unit_code"] '
          '== "nucleotide"\n'
          'assert b["cells"][0]["presence"] == "null" and b["numerical_cells"][0]["reason"] == '
          '"native_null"\n'
          'assert b["status"] == "valid" and b["cells"][1]["presence"] == "absent"\n'
          'assert c["cells"][0]["status"] == "invalid" and c["status"] == "partial"\n'
          'assert d["cells"][1]["status"] == "unrepresentable" and '
          'd["cells"][1]["atoms"][0]["number_lexeme"] == "1e999"\n'
          '\n'
          'sheet = result["sheet"]\n'
          'assert validate_data_sheet(sheet) == sheet\n'
          'altered = copy.deepcopy(sheet)\n'
          'altered["rows"][0]["cells"][0]["atoms"][0]["number_value"] = 6\n'
          'try:\n'
          '    validate_data_sheet(altered)\n'
          '    raise SystemExit("an altered number was accepted")\n'
          'except ValueError as error:\n'
          '    assert str(error) == "bvbrc_invalid_numeric_lexeme"\n'
          '\n'
          'chosen = extract_collection_rows(sheet, fields=("genome_length", "taxon_id"))\n'
          'row = chosen["rows"][1]\n'
          'assert row["cells"][0]["presence"] == "null" and row["cells"][1]["presence"] == "unselected"\n'
          'assert row["numerical_cells"][0]["reason"] == "native_null"\n',
 'runs': 'python',
 'seen_in': (('readers/bvbrc_data_readers.py',
              '_prepared and _request_matches show the reply answers the saved request before '
              "_decode_native_payload reads it; _native_cell and _numeric_cell make each value's cell and "
              'its numeric twin; _validated_sheet makes a kept sheet over with the same two functions; '
              "extract_collection_rows is the one place a cell becomes 'unselected'"),
             ('readers/gene_context_evidence_bvbrc_data_fields.py',
              'the frozen table: seventeen properties for each of 318 fields, the derived numeric, metadata '
              'and selectable lists, the closed lists of reasons and issue codes; particular to this copy: '
              "one more issue code ('bvbrc_expected_native_row_array') and the docstring naming the "
              "contract's hash; every reader, selector, join and the publication import this copy"),
             ('readers/sequence_homology_evidence_bvbrc_data_fields.py',
              'the same table, read only by the sequence-homology request check (its registry and version '
              "label); particular to this copy: nineteen issue codes, equal to the form's closed list"),
             ('acquisition/gene_context_evidence_bvbrc_data_query.py',
              "validate_data_query refuses by the table's flags and types before anything is sent; "
              'encode_native_query adds the unique key to the fields and the sort and puts the version label '
              'into the population key'),
             ('acquisition/sequence_homology_evidence_bvbrc_data_query.py',
              'the same request check and builder, importing the other copy of the table'),
             ('tools/bvbrc_hit_metadata.py',
              "a lookup of records by batches of keys (a feature's patric id, then family ids, then genome "
              'ids), each request built by the sequence-homology builder and passing the table because each '
              'key is plain text with exact filtering'),
             ('acquisition/api_bvbrc.py',
              'decode calls parse_data_snapshot on the kept reply of a typed request and keeps the first '
              "failure's code as the event's; the plain form of request is read instead by _parse, which "
              'raises at the first fault'),
             ('forms/bvbrc_data_schema.py',
              'the closed shapes PreparedQuery, ParseResult, DataSheet and CollectionRowsExtraction; the '
              'version label is a constant of the request and sheet forms; the reasons and issue codes are '
              'closed enumerations'),
             ('readers/bvbrc_data_views.py',
              "validate_data_result_selector holds numeric, metadata and feature fields to the table's "
              "derived lists and refuses a measurement slot as metadata of a result row; the receiver's "
              'facts are projected from checked sheets'),
             ('readers/bvbrc_data_molecular.py',
              'the measurement slots and supplied fields of the table; a native measurement cell must carry '
              'no unit'),
             ('readers/bvbrc_data_feature_sequences.py',
              "a page's selected fields must be stored fields of its collection; each row's identity is the "
              'unique key'),
             ('records/bvbrc_data_publication.py',
              'parses the supplied bytes with the saved prepared request and keeps the whole parse result, '
              'failures included; _row_failures counts an invalid selected value as a failure and leaves '
              'native absence an answer'),
             ('calculations/bvbrc_data_calculators.py',
              'each calculator opens with validate_data_sheet and counts valid and invalid rows from each '
              "row's status"),
             ('tools/literature_bvbrc_query.py',
              'the smaller table of four collections, for an arm that searches case-insensitive text by '
              'whole-value phrase')),
 'leads_to': [('readers/lessons/bvbrc_data_readers/parse_data_snapshot/a_page_or_a_list_of_categories_says_what_it_tells_of_the_whole_population_and_whether_it_can_be_a_denominator.py',
               'What the same sheet says of the whole population: the reported total and its exactness, '
               "whether it can be a denominator, the page's coverage, the next page, and whether a list of "
               'categories is whole.'),
              ('acquisition/lessons/api_bvbrc/BVBRCDataService/a_search_service_that_answers_at_once_is_one_fixed_path_prepared_whole_sent_as_saved_kept_as_it_came_and_never_asked_twice_for_the_same_page.py',
               'The request side of the same table: how a question is checked and prepared whole before it '
               'is sent, each refusal with its own code, and the reply kept as it came.'),
              ('forms/lessons/bvbrc_data_schema/schema/a_fetched_value_carries_its_absence_its_exactness_and_its_unit_beside_it.py',
               'The closed words of presence, status and reason that every cell this reader makes is written '
               'in.'),
              ('readers/lessons/bvbrc_data_feature_sequences/extract_feature_sequence_join/joining_fetched_collections_by_a_key_without_fetching_and_naming_what_to_fetch.py',
               'How the pages this reader makes are joined across collections without fetching, each link '
               'saying what happened and each gap naming what to fetch.'),
              ('records/lessons/bvbrc_data_publication/publish_bvbrc_data/from_captured_or_fetched_bytes_to_kept_records_custody_one_whole_grading_the_selection_published_and_a_repeat_changes_nothing.py',
               'How a reading that came out partial is kept with its failures and its selection published, '
               'instead of being held back.'),
              ('forms/lessons/bvbrc_data_schema/schema/the_shapes_of_a_fetched_result_layered_from_request_to_what_a_receiver_is_handed.py',
               'Every closed shape of the path this reader is one step of, from the request a model asks to '
               'the values a receiving Episode is handed, each record naming the one it came from by digest '
               'or reference.')]}
