LESSON = {'topic': 'What is kept of a search is what lets it be checked again: the sheet keeps the whole native '
          'search in a closed form whose version follows what was supplied, its rows are read again from the '
          'kept bytes and addressed only by their native position, and a saved binding is checked from its '
          "own parts without reading the program's output again",
 'use_when': "a record of an outside program's output is saved so that numbers can be worked out from it "
             'later, by other code and possibly with another model, without running the program or fetching '
             'anything again; a later reader must be able to point at the exact place of the output each '
             'number came from; and a saved record that was altered, or does not belong with what it is '
             'handed with, must be refused',
 'files': ('task.py',),
 'says': 'The point: a saved record is useful later only if it holds what is needed to check it. The sheet '
         "of one database search keeps the program's own output (the native report and search, a JSON "
         'document or the text of a table) beside the rows normalized from it and the map from each row back '
         'to its native position. Whoever reads the sheet later reads the rows again from those native bytes '
         'and refuses the saved rows if they differ; and a row is given an address in the output only from '
         'the native position it was read from.\n'
         '\n'
         'The sheet (populate_blast_sequence_database_sheet). It puts one search, as the collector returned '
         'it, and every relation someone else established about it (which report the bytes came from, which '
         'stage of which database search this is, what the query is, metadata rows about the references, and '
         "the bindings that tie a hit's description and a hit's whole sequence to those rows) into one dict; "
         "it opens no file, fetches no record, runs no program and vouches for nothing: the module's "
         'docstring leaves it to acquisition to authenticate the artifact reference, the sequence digests '
         'and each provenance record against captured data. The dict is a deep copy of finite JSON (a NaN, a '
         "set or a key that is not text raises 'blast_sequence_database_finite_json_required'), and every "
         'part has exactly its fields, each checked for its kind (text not blank, ordinals from 0, lengths '
         'from 1, a 64-character lowercase digest, a JSON pointer, zero-based half-open intervals inside the '
         "length). A defect of the caller's arguments raises ValueError with a code; nothing is repaired. "
         'The same link listed twice is refused, and so is a binding or metadata record that disagrees with '
         'the other places that name it. Problems of the native search itself are not refused here: they '
         "stay in the search's own issues and are carried through the calculation. A search binding whose "
         'stage is unresolved still makes a sheet.\n'
         'Its version follows what was supplied, and the version saved is the one checked. '
         "'blast_sequence_database_result_sheet' by default; '..._record_locator' when any metadata row or "
         "binding carries a record locator; '..._population' when population associations are given, which "
         'then become a field checked with validate_blast_database_population_context. The later two write '
         'the relations the second way (association_version 2). A saved sheet is checked by _validate under '
         "the version it declares; the standard-database reader's check of a saved set of sheets calls "
         '_validate directly, with the comment that the saved declared version is authoritative and is never '
         'chosen again from which fields are present.\n'
         '\n'
         'Reading the rows again (_rows, in the calculation). The native bytes are read again with the same '
         "readers the collector used. For JSON: the report is found where the search key's report index "
         'says, the native search and report found there must equal the ones kept, the query read from them '
         "must equal the saved normalized query, and each hit's descriptions and HSPs are read one by one, "
         'each keeping its native ordinal (positions are never closed up when a row could not be read). For '
         'a table: the one section the search key names is parsed again from the declared fields, delimiter '
         "and format ('tabular6' or 'tabular7'), and its native rows, line numbers, query and search facts "
         'must equal the saved ones. The result must equal the saved normalized hits and the saved row map '
         "exactly; when it does not, the issue is 'row_map_or_normalized_rows_conflict', no row is addressed "
         "at all and the calculation stops, the whole input staying in the sheet. The code's comment: never "
         'assign a plausible source pointer to a row that did not come from that original native ordinal. '
         'When they match, each hit, HSP and description gets a source locator: the artifact reference, the '
         'report index, the JSON pointer of the row (<search pointer>/hits/<hit>/hsps/<hsp> or '
         "/description/<description>), the archive member's ordinal and digest, and for a table the data-row "
         'ordinals and line numbers (a description of a table hit is tied to the rows whose parsed '
         "descriptions contain it; one with none gets 'description_row_membership_unavailable' and no "
         "locator). Every later issue names its row by a row key made of the search key and the row's "
         'ordinals. A hit whose HSP list could not be read as a list, or of which fewer HSPs were read than '
         'the report holds, is marked incomplete (for a table, every hit is marked when reading it again '
         'reports a wrong column count, missing or conflicting fields, or a missing subject identifier); '
         'that mark is what keeps its coverage from being called complete. The native ordinals are returned '
         'beside the rows, so a hit that could not be read at all still has its entry.\n'
         'The archive calculation (calculate_blast_vdb_components) imports this same _rows, so its rows are '
         'read again and addressed the same way. It also reads again each bound metadata row that was parsed '
         'from kept text (readers/blast_vdb_inputs._recheck_metadata parses the kept input text again and '
         'requires the same record); a row that fails is dropped with '
         "'metadata_native_extraction_unverified', and a row supplied explicitly is taken as given.\n"
         '\n'
         'The variation: checking a saved result without reading it again. The binding of an iterative '
         "search's kept files (bind_native_blast_database_convergence) returns a result that holds the job, "
         "the sealed record, the chosen files' identities and, when it read them, the extraction with the "
         'report and query bytes in base64 and every marker the extractor found. '
         'validate_native_blast_database_convergence_binding checks such a saved result by working out again '
         "every claim it makes from the other parts it carries, and never reads the program's output a "
         "second time: the module's docstring says it does not import the extractor, lex the native output, "
         'parse the sequence file, fill a sheet or work out a score. What it works out again: the closed '
         'shape (every field required, none other; a boolean is not an integer; a float is finite); the '
         "sealed record qualified again against the job; each file's state and issues, as its capture, "
         "catalog entry and byte identities imply; the operand status, as the collection's operands imply; "
         "'invoked' exactly when the operand is unique and both files available; and, when invoked, the "
         "extraction's content address (the sha256 of its canonical bytes), the base64 that re-encodes to "
         'the same text with the digest, size and UTF-8 reading kept, each marker inside the report bytes in '
         'order without overlap with its exact text, its line number (the line feeds before it, plus one) '
         "and its record key (the sha256 of the attempt, the file, its digest and the span), each marker's "
         'issue codes as they stood when it was written, a record exactly for each marker not cut off (none '
         'when a code that blocks the report stands), the status from the codes, and that the collection '
         'holds the report as the job declared it (or else that the one issue naming that conflict holds '
         'what the collection did hold). The first place that disagrees raises '
         "'native_blast_database_convergence_binding_invalid' with its pointer. The binding runs its fresh "
         'result through this same check, so a result just made and one loaded later meet one standard; the '
         'reader that carries the binding to the sheet set runs it again and adds the one comparison it '
         "cannot make, its own catalog against the binding's entry by entry. A saved identity conflict is "
         'checked as far as the byte and reference fields the result keeps; the identities are expected '
         'identities, and retaining and authenticating the bytes themselves is left to the step that runs '
         'the program and the step that publishes its files. It is a check of structure and identity: a '
         'wrong reading that was saved whole passes it.\n'
         'When a designer wants which. Reading again is for the code that makes numbers from the rows and '
         "has the collector's pure readers at hand: a mismatch then shows that the saved rows are not what "
         'the bytes say, and no row gets an address it did not come from. Checking from the parts is for a '
         "saved result of another module's reading, where the check must not import that reader: it refuses "
         'an altered or misplaced result and says plainly that it does not vouch for the reading.\n'
         '\n'
         'Fixed numbers: every one is a check of form (ordinals from 0, lengths from 1, 64 hexadecimal '
         'digits, identifiers of at most 512 characters without line breaks, the field sets, the two table '
         'formats). No decision of an Episode turns on them.',
 'with': ('calculate_blast_sequence_database_components',),
 'shows': 'import copy, json\n'
          'from function_library.tools.blast_report_collection import parse_blast_report_collection\n'
          'from function_library.calculations.sequence_homology_evidence_blast_sequence_database import (\n'
          '    populate_blast_sequence_database_sheet, calculate_blast_sequence_database_components)\n'
          '\n'
          'HIT = {"num": 1, "len": 20, "description": [{"id": "gnl|x|1", "accession": "P1", "title": "t", '
          '"taxid": 9606}],\n'
          '       "hsps": [{"num": 1, "bit_score": 30.0, "score": 60, "evalue": 1e-5, "identity": 5, '
          '"positive": 5, "gaps": 0,\n'
          '                 "align_len": 6, "query_from": 1, "query_to": 6, "hit_from": 3, "hit_to": 8,\n'
          '                 "qseq": "MKTAYI", "hseq": "MKTAYL", "midline": "MKTAY"}]}\n'
          'report = {"program": "blastp", "version": "BLASTP 2.15.0+", "search_target": {"db": "nr"}, '
          '"params": {},\n'
          '          "results": {"search": {"query_id": "Query_1", "query_title": "q", "query_len": 8, '
          '"hits": [HIT], "stat": {}}}}\n'
          'operand = {"role": "query", "artifact_key": None, "record_ordinal": None, "native_id": "Query_1", '
          '"native_title": "q",\n'
          '           "subject_ref": None, "molecule": "protein", "length": 8, "selected_interval": [0, 8], '
          '"identity": None}\n'
          'invocation = {"execution_program": "blastp", "scientific_mode": "database", "resource_kind": '
          '"local",\n'
          '              "query_kind": "sequence", "reference_kind": "sequence", "request": {},\n'
          '              "effective_options": {"requested_hit_limit": 10, "requested_hsp_limit": None},\n'
          '              "operands": [operand], "completion": {"native_returncode": 0, "producer_complete": '
          'True}}\n'
          'collection = parse_blast_report_collection(\n'
          '    {"r": json.dumps({"BlastOutput2": [{"report": report}]}).encode()},\n'
          '    artifacts=[{"artifact_key": "r", "role": "primary_report", "format": "json2", "fields": None, '
          '"delimiter": None}],\n'
          '    invocation=invocation)\n'
          'search = collection["searches"][0]\n'
          'given = dict(\n'
          '    report_source={"artifact_key": "r", "artifact_ref": "ref-r", "member_ordinal": None, '
          '"member_sha256": None},\n'
          '    search_binding={"search_key": search["search_key"], "stage": "sequence_database", '
          '"biological_round": None,\n'
          '                    "database_identity": None, "input_pssm_key": None, "provenance": '
          '{"source_ref": "s", "pointer": ""}},\n'
          '    query_binding={"operand": operand, "axis_kind": "sequence", "full_length": 8, '
          '"coordinate_unit": "aa",\n'
          '                   "sequence_sha256": None, "pssm_key": None, "master_mapping_ref": None},\n'
          '    reference_metadata=[], description_bindings=[], sequence_identity_bindings=[])\n'
          '\n'
          'sheet = populate_blast_sequence_database_sheet(search, **given)\n'
          'assert sheet["schema"] == "blast_sequence_database_result_sheet"     # nothing beyond the plain '
          'relations was supplied\n'
          'assert sheet["search"]["native"]["search"]["query_len"] == 8          # the native search is kept '
          'whole\n'
          '\n'
          'done = calculate_blast_sequence_database_components(sheet)\n'
          'locator = done["components"]["row_keys"]["hits"][0]["hsps"][0]["source_locator"]\n'
          'assert locator["pointer"] == "/BlastOutput2/0/report/results/search/hits/0/hsps/0"\n'
          '\n'
          'edited = copy.deepcopy(search)\n'
          'edited["normalized"]["hits"][0]["length"] = 99          # the saved rows no longer say what the '
          'native bytes say\n'
          'refused = '
          'calculate_blast_sequence_database_components(populate_blast_sequence_database_sheet(edited, '
          '**given))\n'
          'assert "blast_sequence_database_row_map_or_normalized_rows_conflict" in [issue["code"] for issue '
          'in refused["issues"]]\n'
          'assert refused["components"]["row_keys"]["hits"] == [] and '
          'refused["components"]["database_sheet"] is None\n'
          '\n'
          'try:\n'
          '    populate_blast_sequence_database_sheet(search, **{**given, "target_context": {"x": '
          'float("nan")}})\n'
          'except ValueError as error:\n'
          '    assert str(error) == "blast_sequence_database_finite_json_required"\n'
          'else:\n'
          '    raise AssertionError("a defect of the caller\'s arguments is refused, not repaired")\n',
 'runs': 'python',
 'seen_in': (('calculations/sequence_homology_evidence_blast_sequence_database.py',
              'populate_blast_sequence_database_sheet and _validate make and check the sheet; _rows, '
              '_table_reconstruction and _locator read the rows again and give each its address'),
             ('calculations/gene_context_evidence_blast_sequence_database.py',
              'the same sheet and the same reading again, for gene context evidence'),
             ('calculations/evolutionary_history_evidence_blast_sequence_database.py',
              'the same sheet and the same reading again, for evolutionary history evidence'),
             ('calculations/sequence_homology_evidence_blast_vdb_calculators.py',
              'imports _rows from the sequence-database copy of its kind; _metadata drops a metadata row '
              'that does not read again the same'),
             ('calculations/gene_context_evidence_blast_vdb_calculators.py',
              "the same, with the gene context sequence-database copy's _rows"),
             ('calculations/evolutionary_history_evidence_blast_vdb_calculators.py',
              "the same, with the evolutionary history sequence-database copy's _rows"),
             ('calculations/sequence_homology_evidence_native_blast_database_convergence.py',
              'validate_native_blast_database_convergence_binding with _saved_input, _saved_bytes and '
              "_saved_extraction: every claim worked out again from the result's own parts; "
              'bind_native_blast_database_convergence ends by running it'),
             ('calculations/gene_context_evidence_native_blast_database_convergence.py',
              'the same check; the extractor module name its record shape fixes is the gene context one'),
             ('calculations/evolutionary_history_evidence_native_blast_database_convergence.py',
              'the same check; the extractor module name its record shape fixes is the evolutionary history '
              'one'),
             ('tools/blast_report_collection.py',
              'parse_blast_report_collection makes the search that is kept whole, with the row map; _query, '
              '_hsp, _sections and _tabular_search are the readers used again'),
             ('grading/blast_grading_inputs.py',
              '_description and _tab_descriptions read the descriptions of one hit, again'),
             ('readers/blast_vdb_inputs.py',
              "_recheck_metadata parses a bound metadata row's kept input text again and requires the same "
              'record'),
             ('readers/sequence_homology_evidence_native_blast_standard_database_metadata.py',
              'the check of a saved set of sheets calls _validate under the version each sheet declares'),
             ('readers/sequence_homology_evidence_native_blast_database_metadata.py',
              'populate_native_blast_database_sheets checks a supplied convergence binding again, then '
              "compares its own catalog with the binding's entry by entry")),
 'leads_to': (('calculations/lessons/sequence_homology_evidence_blast_sequence_database/calculate_blast_sequence_database_components/a_saved_database_search_is_worked_out_again_from_its_sheet_alone_in_stages_and_a_stage_that_cannot_go_on_leaves_a_coded_issue_and_a_status_never_a_guess.py',
               'the whole path these steps belong to, and the status word each failure leaves'),
              ('readers/lessons/sequence_homology_evidence_native_blast_standard_database_metadata/validate_standard_blast_database_sheet_set/a_saved_set_of_sheets_is_held_to_its_saved_inputs_and_to_the_relations_beside_it_and_the_version_it_declares_is_the_one_checked.py',
               'how a saved set of these sheets is held to the record it was prepared from, each sheet '
               'checked under the version it declares'),
              ('grading/lessons/sequence_homology_evidence_blast_database_grader/build_database_sheet/one_database_search_graded_into_a_sheet_each_reference_once_and_what_the_list_cannot_show.py',
               'what the grader does with the explicit description and sequence bindings the sheet carries, '
               'and how it counts each reference sequence once'),
              ('records/lessons/sequence_homology_evidence_blast_native_iteration_records/extract_blast_tabular7_convergence/a_yes_line_a_program_prints_once_is_kept_as_its_exact_bytes_and_place_and_is_tied_to_its_query_only_when_the_query_file_and_the_supplied_operand_agree.py',
               'the reading whose saved result the binding check works out again from its own parts without '
               'repeating it'))}
