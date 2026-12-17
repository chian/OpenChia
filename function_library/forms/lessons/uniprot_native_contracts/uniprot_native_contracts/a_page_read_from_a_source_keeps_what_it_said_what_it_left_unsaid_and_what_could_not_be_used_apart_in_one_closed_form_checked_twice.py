LESSON = {'topic': 'The closed form of one page read from an outside source: every field says how it was present and '
          'where in the bytes it lies, a derived value sits beside the values it came from, the page says '
          "what it covers, faults are coded issues whose worst effect gives the page's state, and one table "
          'of definitions gives the page and its publication: the page checked first for shape and then for '
          'the agreement of its parts, the publication made by checks of how its parts bind and then closed '
          'by its shape',
 'use_when': 'designing the form a reader of an outside source (a database entry, an API response, one page '
             'of a paged search) produces, where a later step must act on the values and also on what the '
             'source failed to say, must tell a missing value from a null or a malformed one, must know '
             'whether it holds the whole answer or should fetch more, must see what could not be used and '
             'how much of the page that spoils, and must be able to go back to the bytes each value came '
             'from',
 'files': ('task.py',),
 'says': 'The form is the one contract between the reader of a retained response (a JSON body and the '
         'response headers that were observed) and everything that uses what was read. It keeps four things '
         'apart that a flat record runs together: what the source said, what it did not say, what code '
         'worked out from it, and what could not be used. It is internal: the module says it is no scoring '
         "sheet and no form an Episode returns. It is what a go's reader produces and what the run keeps "
         'beside its stored records; what goes up to a parent is a selection made from it under the '
         'selection form of uniprot_return_contracts.\n'
         '\n'
         '(1) A field is a closed triple. Every scalar is an object with exactly state (present, absent, '
         'null, invalid), value and pointer (a JSON pointer into the retained body, or /headers/<name> for a '
         'header), all required and no others, in three kinds: text, integer (value at least 0) and text '
         'array. The value is set only when the state is present; for absent (the key was not there), null '
         '(the source wrote null) and invalid (wrong type or out of range) it is null and the state alone '
         'says which, which a bare null or an empty string cannot. The pointer is there even when the field '
         'is not, so a reader can go to where it would have been. A container (sequence, organism, features, '
         "evidence, cross-references, a feature's ends) has a state of its own from the same four words, and "
         'when it is not present everything inside it is absent or empty. A field whose value cannot be used '
         'is kept as invalid with its pointer, never repaired, and the value stays in the original bytes; a '
         'row of a list that is not an object (a feature, an evidence row, a cross-reference, a property) is '
         'not listed, and an issue points at it there. Text and sequence have no maximum length: what the '
         'source holds is kept whole, not cut for display.\n'
         '\n'
         '(2) A value code works out sits beside the source values it came from, fixed to its unit, and is '
         'null when it cannot be exact. The sequence keeps its text, the length the source reported and the '
         'length seen in the text, with length_relation (agree, conflict, unavailable) between them and the '
         'constant unit aa: a disagreement is kept as data and neither length overwrites the other. A '
         "feature keeps each end's value and modifier as written, the sequence its location names, and "
         'sequence_binding (entry_sequence, explicit_other_sequence, unresolved); '
         'exact_interval_0based_half_open is a pair only when both ends are EXACT, the feature lies on the '
         "entry's own sequence and the ends are in order inside the length seen, and null otherwise. The "
         'source counts from 1 and the derived interval from 0, half open, so the conversion is made once, '
         'by the reader, and named in the key. Every evidence list anywhere in the entry is gathered into '
         'one list, each row with the pointer of its owner, and a feature or cross-reference lists the '
         'pointers of its own rows instead of holding copies. A record also says how it answers the request: '
         "accession_relation is primary, secondary (the accession asked for is one of the entry's secondary "
         'accessions), search_member or unverified (no request known); a looked-up entry where the accession '
         'asked for is neither the primary nor a secondary accession is left out of the records with the '
         'issue accession_unmatched (record_unpublishable). The name and enzyme numbers taken from the entry '
         '(the name of the first of the recommended name and the submitted names; enzyme numbers from all of '
         'them) carry the pointers they came from and the constant interpretation '
         "external_annotation_not_target_experiment, so no later step can take the entry's annotation for a "
         'measurement made on the target. What the form does not copy it points at: six native sections '
         '(proteinDescription, genes, comments, references, keywords, extraAttributes) are listed with a '
         'state and a pointer only.\n'
         '\n'
         '(3) The page says what it covers, in words that never share a meaning. operation is record, search '
         'or unknown; effective_request is the canonical request (a lookup by accession, or a search by '
         'query with an optional size of 1 to 500 and an optional cursor) or null; request_verification is '
         "caller_supplied or unknown, because the reader takes the request on the caller's word and cannot "
         'prove the transport used it. selection_extent (one_record, one_selected_page, not_established) '
         'follows from the operation, so a page is never the whole query by default. next_state is '
         'not_applicable for one record; for a search it is unknown when no headers were observed, absent '
         'when they were and carry no next link, invalid when the link is malformed or names another query '
         'or size, present otherwise: a missing header, a broken link and the end of the results are three '
         'states, and a broken link is never read as the end. The total, the release and its date are field '
         'triples pointing into the headers, absent when no headers were observed. whole_query_complete is '
         'true, false or null. It is null for one record and when no request is known; false when the '
         'request carried a cursor or a next page is present; and otherwise true or false only when the '
         'whole body was read, next_state is absent, headers were observed, the total is present and none of '
         "the page's own issues is more than a qualification: true when the total equals the records the "
         'body held, false when the total is greater; null in every other case. Issues of single records are '
         'not looked at here, so a page with a record left out can still be the whole query. '
         'native_record_count (the records the body held, null when the body could not be read) and '
         'publishable_record_count (the records kept) are separate numbers. A body read with no request and '
         "no headers still reads: its operation is taken from the body's shape, and the page says unknown, "
         'unverified and null where it does not know.\n'
         '\n'
         '(4) What was wrong is a list of issues, each with a code from a closed list, the ordinal of its '
         'record or null for the page, a pointer, the group of fields it concerns and an effect: '
         'page_unusable (nothing of the page is used), record_unpublishable (the record is left out of the '
         'records; its issue stays and the other records keep their native ordinals), field_partial (the '
         'record is kept, one field is not usable) and qualification (the value is kept and used with a note '
         "that a limit applies, as when a feature's ends are not exact or no request was known). The page's "
         'projection_state is not chosen: invalid if any issue is page_unusable, partial if any is '
         'record_unpublishable or field_partial, complete otherwise, so a qualification never lowers a page. '
         "Every issue is listed once at the top; the page's own list holds those with ordinal null and each "
         "kept record's list those with its ordinal, which can only be field_partial or qualification, since "
         "a record with a worse fault is not kept; an issue about a record points inside that record's place "
         'in the bytes. The reader records a fault and goes on; it does not stop at the first one.\n'
         '\n'
         '(5) One table of definitions gives two roots, from separate copies of it: PARSED_PAGE_SCHEMA (a '
         'version word, the sha256 of the retained bytes, the page, the records, the issues) and '
         'PUBLICATION_SCHEMA (a version word, the references of the source and of the retained native '
         'artifact, the same sha256, the same page, bound records, the issues). A bound record is the parsed '
         "record unchanged plus an anchor (the source, the stored record's reference, the ordinal, the "
         'pointer, the primary accession) and the reference of its sequence or null; so a page, record and '
         'issue mean the same before and after binding, and a change to a definition reaches both roots at '
         'once. The schema fixes what every part is; validate_uniprot_projection then checks what no schema '
         "can state, that the parts agree: every pointer is its parent's plus its own key; ordinals are in "
         'order and match their pointers; a value is set exactly when its state is present; the length seen, '
         "the length relation, the accession relation, each feature's binding and interval and every list of "
         'evidence pointers are recomputed from the stored source values and must equal what is stored; the '
         'issue lists are exactly the rows that belong to them; the projection state and '
         'whole_query_complete are the ones the rest of the page gives. A shape failure is one refusal, '
         'schema_invalid; each relational failure is refused by its own reason. The reader runs this check '
         'before it returns the page, and it runs again where the page is used (the flat view, the binding), '
         'so a page altered in between is refused there and is not trusted for having been valid once. A '
         'derived value therefore can never stand for something the source did not say. The check cannot '
         'authenticate the bytes, which it is not given: the sha256 is compared only where the bytes are '
         'handed in, and whether the retained response was fetched under the request the page names is '
         "checked by the caller before the reader runs. 'Reference' strings carry a declared format and "
         'namespace (source, execution_result, uniprot_sequence, uniprot_native_artifact) so a reader of the '
         'schema knows what identifier goes there; the validator used does not check the format, and the '
         'binding checks the references it is handed itself: the source reference must begin source_ and the '
         "artifact reference be artifact_ plus the page's sha256; each stored reference must be an external "
         "protein reference of that source with the record's accession, the sha256 of its sequence and its "
         'observed length; and a page read with no request known is refused, so a page read that way cannot '
         "be bound. A publication may bind only some of the page's records: the page still counts every "
         'record the reader kept, and each bound record keeps its original ordinal in its anchor.\n'
         '\n'
         'One reader, many views. A step that wants a few flat values (accession, sequence, organism, name, '
         "enzyme numbers) takes them from uniprot_source_records, which reads the parser's decisions and "
         'copies raw sections (features, comments, references, cross-references, the entry audit) from the '
         "retained bytes at the record's pointer; it never works out an accession, a sequence, a name or an "
         'enzyme number again by itself, so every view agrees with the one page.\n'
         '\n'
         'Use this form where values read from an outside source are acted on later and the source may be '
         'partly wrong or silent: whoever decides on a value, or decides whether to fetch another page, sees '
         'what kind of absence, approximation or fault it stands on, and the bytes it came from. Every '
         'property is required and extra ones are refused, so the reader has to say each part each time and '
         'a user can rely on every key being there.\n'
         '\n'
         "The numbers take no decision from an Episode. The size of 1 to 500 is the form's bound on a search "
         'request: the page size is still chosen within it (the default of 10 is set where a request is '
         "normalised, not here). The integer field's minimum of 0 is the shape's floor; versions, taxon "
         'identifiers and positions are read with a minimum of 1 and the check refuses a 0 there. The sha256 '
         'pattern, the unit aa and the interpretation text are constants the validator holds every page to. '
         'The four field states, the issue codes, the field groups and the ladder of effects are closed '
         "vocabularies, and the ladder is the rule by which the page's state is derived, not a threshold.\n"
         '\n'
         'What it raises and passes over. The reader raises only on what it is handed wrongly (content that '
         'is not bytes, a request that is not canonical, headers that are not a mapping); everything wrong '
         'in the body or the headers becomes an issue. A field the form has no place for is not copied and '
         'stays in the bytes, reached by pointer. The check raises a ValueError naming its reason '
         '(uniprot_projection_<reason>).',
 'shows': 'import json\n'
          'from jsonschema import Draft202012Validator\n'
          'from function_library.forms.uniprot_native_contracts import PARSED_PAGE_SCHEMA, '
          'PUBLICATION_SCHEMA\n'
          'from function_library.tools.sequence_homology_evidence_uniprot_native import '
          'parse_uniprot_native, validate_uniprot_projection\n'
          "field = Draft202012Validator({'$ref': '#/$defs/TextField', '$defs': "
          "PARSED_PAGE_SCHEMA['$defs']})\n"
          "assert field.is_valid({'state': 'absent', 'value': None, 'pointer': '/results/0/sequence/md5'})\n"
          "assert not field.is_valid({'state': 'missing', 'value': None, 'pointer': ''})\n"
          "entry = {'primaryAccession': 'P1', 'sequence': {'value': 'MKVLA', 'length': 5},\n"
          "         'features': [\n"
          "             {'type': 'Domain', 'location': {'start': {'value': 2, 'modifier': 'EXACT'}, 'end': "
          "{'value': 4, 'modifier': 'EXACT'}}},\n"
          "             {'type': 'Region', 'location': {'start': {'value': 2, 'modifier': 'OUTSIDE'}, 'end': "
          "{'value': 4, 'modifier': 'EXACT'}}}]}\n"
          "body = json.dumps({'results': [entry, {'sequence': {'value': 'MKV'}}]}).encode()\n"
          "request = {'operation': 'search', 'query': 'x', 'size': 10}\n"
          "page = parse_uniprot_native(body, request=request, response_headers={'x-total-results': '2'})\n"
          "first, second = page['records'][0]['features']['items']\n"
          "assert first['exact_interval_0based_half_open'] == [1, 4] and "
          "second['exact_interval_0based_half_open'] is None\n"
          "effects = {issue['code']: issue['effect'] for issue in page['issues']}\n"
          "assert effects['primary_accession_missing'] == 'record_unpublishable'\n"
          "assert effects['feature_location_invalid'] == 'qualification'\n"
          "assert page['page']['projection_state'] == 'partial' and page['page']['publishable_record_count'] "
          '== 1\n'
          "assert page['page']['next_state'] == 'absent' and page['page']['whole_query_complete'] is True\n"
          "unseen = parse_uniprot_native(body, request=request, response_headers=None)['page']\n"
          "assert unseen['next_state'] == 'unknown' and unseen['whole_query_complete'] is None\n"
          'assert Draft202012Validator(PARSED_PAGE_SCHEMA).is_valid(page)\n'
          'assert not Draft202012Validator(PUBLICATION_SCHEMA).is_valid(page)\n'
          "page['records'][0]['sequence']['observed_length_aa'] = 4\n"
          'assert Draft202012Validator(PARSED_PAGE_SCHEMA).is_valid(page)\n'
          'try:\n'
          '    validate_uniprot_projection(page)\n'
          'except ValueError as error:\n'
          "    assert 'observed_length_conflict' in str(error)\n"
          'else:\n'
          "    raise AssertionError('shape is not agreement')",
 'runs': 'python',
 'seen_in': (('forms/uniprot_native_contracts.py',
              '_DEFINITIONS: TextField, IntegerField and TextArrayField (the triple); SequenceData, Feature, '
              'Evidence, SourceFields (the derived values beside their sources); Page (what the page '
              'covers); Issue (the codes, groups and effects); ParsedPage, BoundRecord and Publication, the '
              'two roots built from deep copies of the one table'),
             ('tools/sequence_homology_evidence_uniprot_native.py',
              '_Reader.field and _Reader.state set each triple; _sequence, _features, _evidence and '
              "_source_fields work out the derived values; _next_page and _whole_query_complete the page's "
              'words (the only place that returns true); _projection_state the ladder; parse_uniprot_native '
              'builds the page and checks it before returning; validate_uniprot_projection is the check of '
              'shape and then agreement; uniprot_source_records is the flat view'),
             ('tools/sequence_and_context_sources_uniprot_native.py',
              'the same reader and check; it adds parse_uniprot_snapshot, which checks that the retained '
              'response was fetched under the request it is parsed with (operands, a 2xx status, GET, '
              'headers a mapping) before reading, and uniprot_page_metadata, which takes the cursor, total '
              'and release from the page'),
             ('tools/sequence_homology_evidence_tools.py',
              '_uniprot_page: the same check of the request a response was fetched under, made by the caller '
              'before the reader runs; _import_uniprot reads the flat view and binds the publication'),
             ('acquisition/evolutionary_history_evidence_acquisition.py',
              'parse_uniprot reads with no request and no headers, so the page says unknown and unverified; '
              'uniprot_pagination takes the next cursor and the total from the page'),
             ('records/uniprot_publication.py',
              'bind_uniprot_publication checks the parsed page again, ties each stored record to its row and '
              'validates the result against PUBLICATION_SCHEMA')),
 'leads_to': (('records/lessons/bvbrc_data_publication/publish_bvbrc_data/from_captured_or_fetched_bytes_to_kept_records_custody_one_whole_grading_the_selection_published_and_a_repeat_changes_nothing.py',
               'the path from retained bytes to kept records, of which binding this page to the references '
               'stored from it is one of four ways'),
              ('forms/lessons/bvbrc_data_schema/schema/one_description_gives_the_schema_a_model_fills_and_the_validator_cut_to_what_is_asked.py',
               'the form of what is selected from this page and sent on, built on the same single-table '
               'idea'),
              ('acquisition/lessons/evolutionary_history_evidence_acquisition/uniprot_pagination/the_next_page_is_taken_from_the_headers_of_the_page_that_was_kept_and_checked_against_the_question.py',
               "where the page's next_state and cursor decide whether another page is fetched"),
              ('forms/lessons/bvbrc_data_schema/schema/a_fetched_value_carries_its_absence_its_exactness_and_its_unit_beside_it.py',
               'the same idea built for tables of rows with units, counts and how exact each is'),
              ('forms/lessons/sequence_homology_evidence_blast_utility_contracts/validate_blast_utility_record/a_record_is_closed_in_shape_first_then_checked_for_how_its_own_parts_agree.py',
               'shape first and agreement second, in a record of another kind'),
              ('forms/lessons/uniprot_return_contracts/uniprot_selected_return_schema/a_parent_asks_by_selection_and_gets_back_one_checked_reply_for_each_request.py',
               'what goes up to a parent from such a page: a selection of exact facts, one reply for each '
               'request, each with its place and a status worked out again'))}
