LESSON = {'topic': 'A parent asks for exact facts by a selection, a list of requests, and gets back one reply for '
          'each request, in order, each repeating its request, carrying its place and holding a status the '
          "check works out again; the selection is held either by the parent's form or in the answer itself, "
          'and the answer may come whole or a page at a time',
 'use_when': 'letting a parent ask for a few chosen facts or numbers out of something large (a retained '
             'record, a sheet of computed values) instead of being handed the whole; making what comes back '
             'provably the answer to what was asked, with what is missing said and not hidden; deciding '
             "whether the request travels in the parent's form or in the answer, and whether the answer is "
             'paged',
 'files': ('messages/msg_to_child.py', 'messages/final_to_parent.py'),
 'with': ('requested_uniprot_selection',
          'validate_uniprot_return_selection',
          'validate_uniprot_selected_values'),
 'says': 'The point. A parent that needs a few exact facts out of something large writes a selection: a list '
         'of requests, each of a closed kind. What comes back is admitted only after code has tied it to '
         'that selection: one reply for each request, in the order of the requests; each reply repeats the '
         "request it answers; each value carries the place it was read from; and each reply's status (all "
         'there, partly there, not there) is worked out again from what the reply holds rather than taken on '
         "its word. The receiver's next decision is then made from the facts it asked for, and from a status "
         'it can trust, and from nothing it did not ask for. Two pieces of the library are built this way '
         '(the UniProt return contract and the fluorescence result page); they are the same design with two '
         'adjustments, taught below.\n'
         '\n'
         'What both do.\n'
         '1. The selection is checked before anything is answered. It must be plain data; every request is '
         'of one closed kind (for UniProt: integer, token, text window, EC assignment, feature locations, '
         'evidence rows, cross references, sequence window, and three kinds of page field; for fluorescence: '
         'five kinds of cell, population, fraction, intensity, control and native comparison, each with the '
         'keys its kind needs and the rest null); nothing may be asked twice (requests are compared as '
         'canonical JSON); an offset is at least 0, a limit at least 1, and an interval is not empty. '
         "Offsets, limits, window sizes and ordinals are the parent's own choice; the code fixes only these "
         'floors. Neither check looks at the source: whether the thing asked for exists is for the reply to '
         'say (the one exception is the fluorescence selector, validate_fluorescence_selector: given the job '
         'in native_result mode, it requires every request to be among the cells the job declares). A '
         'UniProt selection is a list of pages; each names its publication (the page assigned, or one '
         'received publication by its source id and sha256), the page fields it wants, and the records it '
         'wants (by ordinal, all native records, or by primary accession), each with its list of field '
         'requests.\n'
         "2. Each reply is tied to its request. UniProt: a record's replies are as many as the fields asked, "
         'reply i has request_index i and repeats the request as the identical JSON (the same holds for page '
         "fields). Fluorescence: the requests of the page's rows must be exactly the selection's requests "
         'from offset to offset plus limit, in the same order. The answer thus carries the question it '
         'answers, and a reply moved, dropped or answered for a different question is refused.\n'
         '3. Each value carries its place. UniProt computes the one pointer each value must carry from the '
         "request (the record's pointer, which is empty for a single record and /results/<n> on a search "
         'page, plus the fixed place of a named field such as /organism/taxonId, or the pointer the request '
         'named) and refuses any other. Fluorescence requires every operand of a row to be a reference into '
         'one of three places (sheet, parameters, components), a pointer with only the escapes ~0 and ~1; '
         'this check fixes the form of the reference, not which place it names, so that every number can be '
         'traced to what it was worked out from.\n'
         "4. The status is recomputed. UniProt, for each reply: 'unavailable' needs no value and at least "
         "one failure; otherwise there is a value, and the status must be 'partial' if the reply carries a "
         'failure or anything inside the value is not there (a native state absent, null or invalid, a '
         "representation unavailable, a member indeterminate or unavailable), and 'available' otherwise; the "
         'repeated request is not looked into. Each failure names its page, record and field index, and they '
         "must be exactly the cell it sits in. Fluorescence, for the page: 'unavailable' if there are rows "
         "and every one is unavailable, 'partial' if there is any issue or any row not 'present', otherwise "
         "'calculated'; each row's issues must be among the page's issues, which are kept once at the top. A "
         "reply that says 'available' or 'calculated' while something asked for is missing is refused.\n"
         '5. What the check establishes is the relations inside the answer, not that the data is true. The '
         'UniProt module says the reader that builds the value must separately authenticate the source '
         'bytes, the publications and the custody of receipts; the fluorescence module says its checks do '
         'not decode source data, calculate cells or grant access to files.\n'
         '\n'
         'Adjustment 1: where the selection is held while the answer is made.\n'
         "- Held by the parent's form (UniProt). uniprot_selected_return_schema(selection) builds the schema "
         'of one whole top-level field of the form: the general answer schema with every reference to a '
         'definition written out in place, the bound on the length of returned text set to the largest limit '
         'the selection asks anywhere (0 when it asks for no text), and the selection itself attached under '
         "'x-uniprot-selection'. Two selections give schemas that differ only in that bound and in the "
         'selection attached: that the answer holds exactly what was asked is made sure by the relations of '
         'points 2 to 4, not by the schema alone. When the form is compiled, requested_uniprot_selection '
         "finds the one field whose 'x-source' is 'uniprot_selected_returns' (a second is refused, "
         'uniprot_selection_duplicate), validates its selection, rebuilds the schema and requires the field '
         'to be identical to it as sorted-key JSON (otherwise uniprot_original_schema_conflict): a '
         'hand-edited field, with a looser bound or one more key, is refused. A field that passes is then '
         "trusted: when the report is admitted, the form's own 'x-uniprot-selection' is passed unchanged to "
         'validate_uniprot_selected_values, which validates the selection again, checks the value against '
         'the schema that selection builds and then the relations. The selection the answer is checked '
         'against is read from the form, never from the answer, so whoever answers cannot change the '
         'question. The selection check adds relations its schema cannot say: all pages use one way of '
         'naming their publication, a token request has an array ordinal exactly when it asks for a '
         'secondary accession, and each named text field has one anchored pattern of the places it can come '
         'from, which its pointer must match whole; an EC request must point at an EC number of a name '
         "group; 'native_text' may point anywhere except the sequence value, so a sequence is asked for only "
         'as a window, which carries the full length and digest. The table of definitions both schemas come '
         "from is internal data and never shown to a model (the module's own comment). A designer wants this "
         "where the answer's schema depends on the question, so that no one registered schema exists to "
         'compare a field with, and where the receiver must be sure the answer is to its own question.\n'
         '- Repeated in the answer (fluorescence). The form binds a field to one registered schema, the same '
         'for every question (an array of pages, each of projection_schema, registered once by '
         'fluorescence_fact_sources and compared with the field by equality when the form is compiled), and '
         'each page that comes back carries the selection that asked for it; '
         'validate_fluorescence_projection checks the page against that selection. Nothing in the library '
         "compares the page's selection with the one that was sent, which is held in the selector of the "
         "attempt's plan and result (validate_fluorescence_selector); a design that needs that tie has to "
         "compare the two itself. A designer wants this where the answer's shape is the same for every "
         'question, so one schema can be registered once beside the code that makes the facts, and the page '
         'must stand on its own as an answer to a stated question.\n'
         '\n'
         'Adjustment 2: whole, or a page at a time.\n'
         "- UniProt answers every request; there is no paging of the requests (the source's own pages are "
         'named by publication in the selection and accounted for in the reply; see the lesson on the page '
         'reply).\n'
         '- Fluorescence answers a window of the requests: offset and limit are in the selection, and the '
         'page says total_selected_rows (the number of requests), returned_row_count (the rows it holds) and '
         'has_more (true exactly when the page stops before the end). The status can be worked out again '
         'only when the page covers the whole selection (offset 0 and the limit reaching the end); then the '
         "page's issues must also be exactly the rows' issues without repeats. A page that is part of the "
         "selection leaves the rest unseen, so the check says only that 'calculated' needs no issues and "
         "every row present, and 'unavailable' needs a non-empty selection and every row unavailable. A "
         'designer wants paging where the requests may be too many to hand back at once and the receiver '
         'must read, from the page alone, whether it holds everything and how much is left.\n'
         '\n'
         'A difference that follows from what is kept beside a reply: a fluorescence row of state '
         "'qualified' makes a whole page 'partial' and bars 'calculated' on any page; in UniProt the issues "
         'that qualify a record or a page sit on the record and the page, outside the field replies, and a '
         "field's status turns only on what was asked being there ('without promoting qualifications', in "
         "the code's own words).\n"
         '\n'
         'When the other design is right: when the receiver needs the whole source rather than facts from '
         'it, the UniProt selection asks for a grant (grant_source, grant_sequence_artifact) and receives a '
         'reference with its digest, never as a side effect of a field; the fluorescence page grants '
         'nothing.\n'
         '\n'
         'Fixed numbers: none that take a decision from an Episode. The offsets, limits, windows, intervals '
         "and ordinals are the parent's; the floors 0 and 1 and the minimum of 1 for a version or a taxon id "
         "are the contract's; the closed vocabularies (request kinds, metrics, states, failure and issue "
         'codes) are the contract of each source.',
 'shows': 'import copy\n'
          'from function_library.forms import uniprot_return_contracts as u\n'
          'from function_library.forms import fluorescence_result_contracts as f\n'
          '# Held by the form: the field must be exactly what its own selection builds, and nothing is asked '
          'twice.\n'
          "ask = {'kind': 'integer', 'field': 'taxon_id'}\n"
          "record = {'record': {'mode': 'ordinal', 'ordinal': 0}, 'grant_sequence_artifact': False, "
          "'fields': [ask]}\n"
          "selection = {'version': 'uniprot_return_selection', 'pages': [{'publication': {'mode': "
          "'assigned_page'},\n"
          "    'page_fields': [], 'grant_source': False, 'records': [record]}]}\n"
          "form = {'type': 'object', 'properties': {'facts': u.uniprot_selected_return_schema(selection)}}\n"
          'assert u.requested_uniprot_selection(form) == selection\n'
          'edited = copy.deepcopy(form)\n'
          "edited['properties']['facts']['properties']['failures']['maxItems'] = 0\n"
          'twice = copy.deepcopy(selection)\n'
          "twice['pages'][0]['records'][0]['fields'] = [ask, ask]\n"
          'for wrong in (lambda: u.requested_uniprot_selection(edited), lambda: '
          'u.validate_uniprot_return_selection(twice)):\n'
          '    try:\n'
          '        wrong()\n'
          '    except u.UniProtReturnValidationError as error:\n'
          '        print(error.code, error.field)\n'
          '# The reply repeats its request, carries its place, and its status is worked out again.\n'
          "h = 'a' * 64\n"
          "status = {'operation': 'record', 'selection_extent': 'one_record', 'response_body_state': "
          "'complete_json',\n"
          "    'parser_projection_state': 'complete', 'outer_acquisition_status': 'completed', "
          "'native_record_count': 1,\n"
          "    'parser_eligible_record_count': 1, 'bound_record_count': 1, 'requested_record_count': 1,\n"
          "    'returned_bound_record_count': 1, 'pagination_metadata_available': False, 'next_state': "
          "'not_applicable',\n"
          "    'whole_query_complete': True, 'request_verification': 'caller_supplied', "
          "'unselected_issue_count': 0,\n"
          "    'record_selection_count': 1, 'indeterminate_record_count': 0}\n"
          "taxon = {'native_state': 'present', 'value': 562, 'pointer': '/organism/taxonId', 'origin': "
          "'native', 'unit': 'taxon_id'}\n"
          "reply = {'request_index': 0, 'request': ask, 'status': 'available', 'value': taxon, 'failures': "
          '[]}\n'
          "bound = {'record_selection_index': 0, 'requested_record_ordinal': 0, 'state': 'bound',\n"
          "    'witness': {'record_id': 'reference_1', 'record_ordinal': 0, 'record_pointer': '', "
          "'accession_relation': 'primary',\n"
          "               'sequence_artifact_id': None},\n"
          "    'fields': [reply], 'issues': [], 'sequence_grant_status': 'not_requested', 'sequence_grant': "
          "None, 'failures': []}\n"
          "page = {'page_selection_index': 0, 'witness': {'source_id': 'source_1', 'native_artifact_id': "
          "'artifact_1',\n"
          "    'content_sha256': h, 'publication_sha256': h}, 'status': status, 'page_fields': [], "
          "'records': [bound],\n"
          "    'issues': [], 'source_grant_status': 'not_requested', 'source_grant': None, 'failures': []}\n"
          "value = {'version': 'uniprot_selected_returns', 'pages': [page], 'failures': []}\n"
          'assert u.validate_uniprot_selected_values(value, selection=selection) is None\n'
          "for change in ({'status': 'partial'}, {'request': {'kind': 'integer', 'field': "
          "'entry_version'}},\n"
          "               {'value': dict(taxon, pointer='/organism/other')}):\n"
          '    wrong = copy.deepcopy(value)\n'
          "    wrong['pages'][0]['records'][0]['fields'][0].update(change)\n"
          '    try:\n'
          '        u.validate_uniprot_selected_values(wrong, selection=selection)\n'
          '    except u.UniProtReturnValidationError as error:\n'
          '        print(error.code, error.field)\n'
          '# Repeated in the answer, a page at a time: the rows are the requests from offset to offset + '
          'limit.\n'
          'def request(gate):\n'
          "    return {'kind': 'population', 'gate_key': gate, 'domain_key': None, 'channel_key': None, "
          "'control_key': None,\n"
          "            'native_report_key': None, 'denominator': 'none', 'metric': 'retained_event_count'}\n"
          "def row(gate, state='present'):\n"
          "    return {'request': request(gate), 'value': 10, 'state': state, 'unit': 'events',\n"
          "            'population': {'sample_key': 's', 'gate_key': gate, 'domain_key': None, "
          "'channel_key': None,\n"
          "                           'denominator': 'none', 'extent': 'complete'}, 'operands': "
          "['sheet:/gates/0'], 'issues': []}\n"
          "first = {'schema': f.core.VIEW_SCHEMA, 'selection': {'requests': [request('a'), request('b')], "
          "'offset': 0, 'limit': 1},\n"
          "         'rows': [row('a')], 'total_selected_rows': 2, 'returned_row_count': 1, 'has_more': "
          'True,\n'
          "         'status': 'calculated', 'issues': []}\n"
          'assert f.validate_fluorescence_projection(first) == first\n'
          "whole = dict(first, selection=dict(first['selection'], limit=2), rows=[row('a'), row('b', "
          "'qualified')],\n"
          '             returned_row_count=2, has_more=False)\n'
          "assert f.validate_fluorescence_projection(dict(whole, status='partial'))['status'] == 'partial'\n"
          "for wrong in (dict(first, rows=[row('b')]), dict(first, has_more=False), whole):\n"
          '    try:\n'
          '        f.validate_fluorescence_projection(wrong)\n'
          '    except ValueError as error:\n'
          '        print(error)\n',
 'runs': 'python',
 'seen_in': (('forms/uniprot_return_contracts.py',
              "the form-held variant, all four steps: validate_uniprot_return_selection (the selection's "
              'relations, the anchored pointer patterns in _TEXT_POINTERS and _EC_POINTER), '
              'uniprot_selected_return_schema (_expand writes out the definitions, _text_limit sets the text '
              'bound), requested_uniprot_selection (the field compared with what its selection rebuilds), '
              'validate_uniprot_selected_values with _field (echo and place), _reply_status and _incomplete '
              '(the status worked out again, qualifications not promoted; a feature with no sequence id of '
              'its own is not incomplete for that, since it describes the entry sequence) and '
              '_failure_indices (each failure anchored to its cell)'),
             ('forms/fluorescence_result_contracts.py',
              'the answer-held, paged variant: validate_selection_shape (unique requests of the five kinds, '
              'offset and limit floors), validate_fluorescence_projection (rows equal to the window of '
              'requests, the counts and has_more, operands as references into three places, the status '
              'worked out again only for a whole page), and projection_schema, the one schema registered for '
              'every question'),
             ('forms/fluorescence_event_contracts.py',
              '_cell_request, _cell and _issues: what each request, row and issue of a page must pass, with '
              'the units of each kind of cell'),
             ('readers/fluorescence_return_views.py',
              'fluorescence_fact_sources registers the page schema once; validate_fluorescence_fact_values '
              "runs validate_fluorescence_projection on each page a form's field asks for"),
             ('forms/evolutionary_history_evidence_communication.py',
              'both variants at the boundary: a UniProt field goes through requested_uniprot_selection when '
              "the form is compiled and validate_uniprot_selected_values, with the form's own "
              'x-uniprot-selection, when the report is admitted; a fluorescence field is compared with its '
              'registered schema and its pages checked by validate_fluorescence_fact_values'),
             ('forms/gene_context_evidence_communication.py',
              'the same two UniProt calls, a field that is not a whole top-level one refused first, and the '
              "refusal's path rewritten into the form's path"),
             ('forms/sequence_homology_evidence_communication.py', 'the same two UniProt calls'),
             ('forms/uniprot_native_contracts.py',
              'the retained page and record the UniProt pointers point into')),
 'leads_to': (('readers/lessons/fluorescence_return_views/fluorescence_fact_sources/a_kind_of_recorded_fact_is_registered_once_beside_the_code_that_makes_it_and_a_parent_binds_a_field_to_it_with_exactly_that_schema.py',
               'the registered-schema path the fluorescence variant binds its field by'),
              ('forms/lessons/protein_conservation_result_contracts/conservation_fact_sources/a_kind_of_recorded_fact_is_registered_by_its_source_and_the_ways_sources_register_differ.py',
               'the other recorded kinds, whose schema is fixed by their source and not built from a '
               'request'),
              ('forms/lessons/uniprot_return_contracts/validate_uniprot_selected_values/every_thing_asked_for_comes_back_where_it_lies_or_is_accounted_for_at_every_level.py',
               'around the field replies: every page and record asked for accounted for, completeness of the '
               'query, and grants'),
              ('forms/lessons/bvbrc_data_schema/schema/one_description_gives_the_schema_a_model_fills_and_the_validator_cut_to_what_is_asked.py',
               'the one table of definitions the selection and the answer schema are both read from'),
              ('forms/lessons/sequence_homology_evidence_communication/validate_form/a_report_is_admitted_by_a_closed_grammar_and_refused_with_a_code_and_the_place.py',
               "how a refusal keeps its code and exact path, and how the form's boundary rewrites the path"),
              ('forms/lessons/protein_conservation_result_contracts/validate_conservation_arguments/one_request_with_modes_each_closed_over_its_own_fields.py',
               'the fluorescence selector that holds the selection a page answers: one record carried whole '
               'from request to plan to result, and checked against the cells the job declares'),
              ('forms/lessons/native_fluorescence_contracts/validate_fluorescence_job/a_bundle_of_declarations_is_checked_as_a_linked_graph_before_any_data_is_read.py',
               'the definitions handed back beside a selected page, linked to its requests'))}
