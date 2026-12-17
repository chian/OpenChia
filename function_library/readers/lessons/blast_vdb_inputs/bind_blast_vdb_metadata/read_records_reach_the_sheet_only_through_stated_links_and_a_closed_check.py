LESSON = {'topic': 'Read records reach the saved sheet of a search only through links that were stated and a closed '
          'check: a join that fails is a named status of that one binding, and a sheet whose parts or '
          'references do not hold is refused whole',
 'use_when': 'joining records read from outside files to the datasets, samples, members and features a '
             'search is about, and then keeping the search with everything joined to it as one saved record '
             'that later code computes from, where an identifier written differently in two places must not '
             'be assumed to name one thing, where a record that cannot be joined is reported and not dropped '
             'or guessed, and where every reference between the parts of the saved record must resolve',
 'files': ('task.py',),
 'says': 'The point. Two steps stand between the readers and the saved sheet, and neither computes, chooses '
         'or infers anything (the module says no acquisition, resource selection, confidence calculation or '
         'inferred alias happens in it). bind_blast_vdb_metadata joins each parsed record to the thing it is '
         'stated to be about, only through the bindings the caller stated, and returns for every binding a '
         'status with its named issues, so one binding that fails leaves the others standing. '
         'populate_blast_vdb_sheet then copies the search and every supplied part into one sheet and keeps '
         'it only when every part has exactly its fields and every reference between parts resolves; the '
         "first violation refuses the whole sheet with ValueError('blast_vdb_<code>').\n"
         '\n'
         'The join. A binding names a parsed record, the metadata key the joined row is to be kept under, '
         'the entity it is for (a dataset, a sample, a member, a feature or the master of a profile), '
         'optionally a parent binding and a member binding by index, and the identifier links it relies on. '
         'Identifiers compare whole, as namespace, value and version, and no alias is inferred. A stated '
         "link is either 'literal' (source and target the same identifier) or 'sra_general_tag' (one value "
         "is the other with a leading 'gnl|SRA|' and the versions are equal; the namespaces are not "
         "compared). A link counts only when its source is one of the record's identifiers and, for the "
         "general tag, its target is too; otherwise 'metadata_alias_unavailable'. So a valid link never adds "
         'an identifier the record does not already hold: links are checked, and only one that does not hold '
         "changes the outcome. Where a printed 'gnl|SRA|' identifier and the entry asked for are two "
         'spellings of one member, they were made one earlier, by the reader against the request, which adds '
         'the entry as the caller wrote it to the identifiers of the row that names it. Before any binding, '
         'every parsed result is read again with its own reader and compared record by record; a record that '
         'does not come out the same (altered after it was read, or of a format with no reader here) is '
         "'metadata_native_extraction_unverified', unless it was supplied explicitly. Then, kind by kind: a "
         "dataset record must name the dataset's identifier or one of its runs; a sample must be in the "
         "dataset's sample links by key and identifier, with a bound dataset parent of the same dataset, and "
         "its biosample, where the link names one, among the record's identifiers; a member must be the "
         "member binding it points to, with its identifier among the record's own identifiers; a feature "
         'must have a bound member parent of the same dataset and member and the feature identifier the '
         "entity names, and its joined row records the parent's metadata key as the key of its member "
         "sequence; a profile master needs a mapping on the record with the query's key. Parents are bound "
         'first, whatever order the bindings came in; a record whose own parent record did not bind under '
         'the stated parent fails the parent relation, so a failure runs down to its children.\n'
         '\n'
         "How the join fails, in two kinds kept apart. What cannot be stated at all is the caller's fault "
         'and raises: an unknown parsed record, parent, dataset or member index, a repeated binding or '
         'metadata key, a record key out of its place, a loop of parents; the datasets, member bindings, '
         'query and entities given to it are checked with the same closed-shape checks the sheet uses, so a '
         'malformed one is refused here already. What is joined wrongly is returned on the binding: '
         "'available' (no issue; its row is kept), 'incompatible' (the join conflicts with the record: not "
         're-read the same, another kind of entity, a wrong parent relation, a sample link that contradicts) '
         "or 'unavailable' (a join that is missing: an alias, a dataset selection, a sample link, an "
         'unlinked member, a master mapping). An incompatible or unavailable binding adds no row; every '
         'parsed record that no available binding used is listed as unresolved. The member bindings passed '
         "in are not changed, and no join promotes a member's catalogue membership to a reported origin.\n"
         '\n'
         'Between the two steps, the caller (_vdb_units of the metadata reader) adds the joined rows to the '
         "unit's metadata, takes off each dataset record any metadata key that did not bind, with "
         "'vdb_metadata_relation_unresolved' at the place that named it, and clears a feature binding's "
         "translation key that did not bind, with 'vdb_translation_metadata_unresolved'. Only then is the "
         'sheet made. So the sheet can demand that every reference resolves: whatever failed to join has '
         'already been reported and taken out.\n'
         '\n'
         'The closed sheet. It is copied as plain JSON and every part is checked for exactly its fields and '
         'kinds: closed word lists where a field is a vocabulary (dataset types, member kinds, the units and '
         'scopes of a population count, taxon scopes), digests of 64 lowercase hexadecimal characters, '
         'intervals with start below end and not past a declared length, pointers in JSON-pointer form, and '
         'fields required together or not at all (an entity names exactly what its kind needs; a read '
         'identity belongs only to a read member, a reference identity only to a reference or whole-genome '
         'member; a sequence only to a member or profile master row, a feature only to a feature row). Then '
         'the references: dataset, metadata and population keys are each unique and no binding repeats; '
         'every dataset key a member binding, a metadata entity or a population names is a dataset of the '
         "sheet; every metadata key a dataset, a feature binding's translation or a feature's member "
         "sequence names is a row of the sheet; a feature binding's member index points at a member binding "
         'that exists. The search itself must be blastn_vdb or tblastn_vdb run in database mode against '
         "read, reference or mixed archives ('blast_vdb_mode_required' otherwise). A refused sheet costs its "
         "caller that one search: _vdb_units reports 'vdb_consumer_relationship_invalid' and leaves that "
         'unit out, and the other searches go on.\n'
         '\n'
         'When to use which. Report per binding where many independent statements are joined and one failing '
         'should not take the others with it; refuse whole where the record is to be trusted piece by piece '
         'later. The calculators run the same sheet check first (calculate_blast_vdb_components) and then '
         'read fields directly, so a sheet edited after it was made is refused there too. Sibling sheets of '
         'a search against profile models and of an iterated search are closed in the same way but leave '
         'references between their parts to the calculator; this sheet checks them, and its caller has made '
         'the joins, and reported and taken out what failed, before it.\n'
         '\n'
         "Fixed values. The two link kinds, the 'gnl|SRA|' prefix, the word lists, the digest form and the "
         'two accepted programs are the vocabulary of the record and its formats; no decision of an Episode '
         'turns on them.',
 'shows': 'from function_library.readers.blast_vdb_inputs import bind_blast_vdb_metadata, '
          'parse_ncbi_sra_runinfo, populate_blast_vdb_sheet\n'
          '\n'
          'parsed = parse_ncbi_sra_runinfo(b"Run,Sample,BioSample,TaxID\\nSRR1,SRS1,SAMN1,9606\\n", '
          'source_ref="runinfo.csv", source_version="v1")\n'
          'run = {"namespace": "NCBI.SRA.Run", "value": "SRR1", "version": None}\n'
          'prov = {"source_ref": "context", "pointer": "/d"}\n'
          'key = {"artifact_key": "a", "member_ordinal": None, "report_index": 0, "search_pointer": ""}\n'
          'dataset = {"dataset_key": "d1", "identifier": run, "dataset_type": "sra", "selected_input": '
          '{"kind": "accession", "value": "SRR1"},\n'
          '           "snapshot": {"release": None, "snapshot_id": None, "manifest_sha256": None},\n'
          '           "search_context": {"search_key": key, "sra_mode": None, "include_filtered_reads": '
          'None, "subject_genetic_code": None,\n'
          '                              "input_pssm_key": None, "source": prov, "query_extent": {"mode": '
          '"unknown", "interval": None, "source": None}},\n'
          '           "run_identifiers": [run], "sample_links": [], "assembly_links": [], "metadata_keys": '
          '["m1", "m2"], "source": prov}\n'
          'entity = {"kind": "dataset", "dataset_key": "d1", "member_identifier": None, "sample_key": None, '
          '"feature_identifier": None, "pssm_key": None}\n'
          'good = {"binding_key": "b1", "record_key": parsed["records"][0]["record_key"], "metadata_key": '
          '"m1", "entity": entity,\n'
          '        "parent_metadata_key": None, "member_binding_index": None, "identifier_links": [], '
          '"source": prov}\n'
          "# The second record is the run's sample; stating it as a dataset conflicts with the record.\n"
          'wrong = dict(good, binding_key="b2", metadata_key="m2", '
          'record_key=parsed["records"][1]["record_key"])\n'
          'bound = bind_blast_vdb_metadata([parsed], dataset_records=[dataset], member_bindings=[], '
          'query_binding=None, bindings=[good, wrong])\n'
          'assert [r["status"] for r in bound["binding_results"]] == ["available", "incompatible"]\n'
          'assert len(bound["reference_metadata"]) == 1 and bound["unresolved_record_keys"] == '
          '[parsed["records"][1]["record_key"]]\n'
          '\n'
          'search = {"search_key": key, "stage": None, "iteration": None, "row_map": [], "operand_binding": '
          'None, "native": {}, "issues": [],\n'
          '          "program_context": {"execution_program": "blastn_vdb", "reported_program": "blastn", '
          '"scientific_mode": "database",\n'
          '                              "query_kind": "nucleotide", "reference_kind": "vdb_read", '
          '"native_version": None, "geometry_program": None},\n'
          '          "normalized": {"schema": "blast_normalized_result", "mode": None, "resource": None, '
          '"format": None,\n'
          '                         "query": {"id": None, "title": None, "length": None}, "hits": [], '
          '"native": {}, "issues": [],\n'
          '                         "search": {"program": None, "version": None, "database": None, '
          '"parameters": None, "statistics": None,\n'
          '                                    "request": None, "hit_array_present": None, '
          '"reported_hit_count": None}},\n'
          '          "reporting": {"native_hit_array_present": True, "native_hit_count": 0, '
          '"requested_hit_limit": None,\n'
          '                        "requested_hsp_limit": None, "native_returncode": 0, "producer_complete": '
          'True}}\n'
          'parts = dict(report_source={"artifact_key": "a", "artifact_ref": "r", "member_ordinal": None, '
          '"member_sha256": None},\n'
          '             query_binding=None, member_bindings=[], sequence_identity_bindings=[], '
          'feature_bindings=[],\n'
          '             reference_metadata=bound["reference_metadata"])\n'
          '# The dataset still names m2, which did not bind: the sheet refuses the whole.\n'
          'try:\n'
          '    populate_blast_vdb_sheet(search, dataset_records=[dataset], **parts)\n'
          'except ValueError as error:\n'
          '    assert str(error) == "blast_vdb_unknown_metadata_key"\n'
          'else:\n'
          '    raise AssertionError("an unbound key was kept")\n'
          '# The caller takes the unbound key off the dataset record (and reports it); then the sheet is '
          'kept.\n'
          'sheet = populate_blast_vdb_sheet(search, dataset_records=[dict(dataset, metadata_keys=["m1"])], '
          '**parts)\n'
          'assert sheet["schema"] == "blast_vdb_search_sheet" and '
          'sheet["reference_metadata"][0]["metadata_key"] == "m1"\n',
 'runs': 'python',
 'seen_in': (('readers/blast_vdb_inputs.py',
              'bind_blast_vdb_metadata: the stated links (_sra_equal for the general tag), the re-reading of '
              'each parsed result (_reparse), the kind-by-kind relations inside process, and the three '
              'statuses'),
             ('readers/blast_vdb_inputs.py',
              'populate_blast_vdb_sheet and _validate_sheet: the closed parts (_dataset, _member, _entity, '
              '_metadata, _population and the rest, the same checks the join applies to its inputs) and then '
              'the references between parts'),
             ('readers/sequence_homology_evidence_native_blast_database_metadata.py',
              '_vdb_units: bind, add the joined rows, take off unbound metadata and translation keys with an '
              "issue at the place that named them, populate; a refused sheet leaves that search's unit out "
              '(the gene context and evolutionary history copies hold the same code)'),
             ('calculations/sequence_homology_evidence_blast_vdb_calculators.py',
              'calculate_blast_vdb_components runs the same sheet check before anything is computed, and '
              '_metadata re-checks each joined row from its own text (the other two evidence-kind copies '
              'hold the same code)'),
             ('readers/sequence_homology_evidence_blast_vdb_function_inputs.py',
              'the function sheet checks the base sheet with the same check and reuses its shape checks (the '
              'other two evidence-kind copies hold the same code)')),
 'leads_to': (('readers/lessons/blast_vdb_inputs/populate_blast_vdb_sheet/from_the_programs_files_to_a_sheet_that_can_be_checked_again_from_what_it_holds.py',
               "The whole path these two steps belong to, from the program's files to a saved sheet, and how "
               'a saved row is read again from its own text later.'),
              ('readers/lessons/blast_vdb_inputs/read_blast_vdb_sequence_table/each_fetched_file_has_its_own_reader_that_keeps_what_is_written_and_names_what_it_does_not_support.py',
               'The readers whose records are joined here, and how each keeps the whole native text that '
               'lets a record be read again.'),
              ('readers/lessons/similarity_search_blast_profile_inputs/populate_blast_profile_sheet/everything_supplied_about_one_search_is_kept_as_one_closed_sheet_and_nothing_in_it_is_decided.py',
               'The other way to close a sheet: sibling sheets of a search against profile models keep '
               'conflicts and leave the references between their parts to the calculator instead of refusing '
               'the sheet.'),
              ('calculations/lessons/sequence_homology_evidence_blast_vdb_calculators/calculate_blast_vdb_components/a_hit_is_tied_to_a_member_a_sample_a_feature_a_sequence_or_an_organism_only_through_a_stated_link_and_a_tie_that_would_need_a_guess_is_reported_unavailable.py',
               'The same rule of stated links where the calculator ties a hit to a member, a sample, a '
               'feature or an organism, and reports as unavailable a tie that would need a guess.'),
              ('readers/lessons/sequence_homology_evidence_native_blast_vdb_function_metadata/populate_native_blast_vdb_function_sheets/a_function_reaches_a_searchs_function_sheet_from_the_databases_own_feature_records_or_from_a_supply_whose_scope_is_declared_and_supply_never_decides_whether_the_evidence_exists.py',
               'Where the joined feature rows are read for their functions, and why a function written for a '
               'feature is never read as the function of the whole sequence.'))}
