LESSON = {'topic': "Facts someone supplies about a search's captured files enter through one table of kinds and a "
          'closed shape, every address in them is lowered to the captured bytes it names, each fact is kept '
          'whole with a status and a coded issue, and where sources disagree both sides are dropped and '
          'named; the two readers differ in where the bytes come from, which kinds they take and which '
          'sheets a search gets',
 'use_when': 'preparing the inputs of a later calculation from what a run of an outside program left behind '
             '(its job, its sealed record, its captured reports and inputs) together with facts someone else '
             'supplied about them (which sequence a hit is, which record of which file a fact was read from, '
             'which database was searched), where every supplied fact must be proven from saved bytes, a '
             'fact that cannot be proven must stay visible rather than be dropped or assumed, several '
             'sources may say different things about the same result, and no source may win because it came '
             'first',
 'files': ('task.py',),
 'says': 'The point. A supplied fact is never taken on its word and never thrown away. It is accepted only '
         'through a closed shape; every address in it (a document, a pointer into a JSON document, a report, '
         'a record of a file) is replaced by the captured bytes it names; it is checked against those bytes; '
         "and it is kept whole beside one of three statuses: 'available' (proven), 'unavailable' (it could "
         "not be looked at: the bytes are missing, the address names nothing yet) or 'incompatible' (it was "
         'looked at and found wrong), each with a coded issue at the place the supplier wrote it. So a later '
         'step can tell a thing found wrong from a thing that could not be looked at, and a thing never '
         'looked at is not reported as fine. The module states its rules: the closed schemas describe '
         'supplied data and not grading rules, validation is pure, preparation reads only authenticated '
         'bytes, population never calculates a score, and raw payloads, source identities and unresolved '
         'relations stay inspectable.\n'
         '\n'
         "Two kinds of failure are kept apart. What the run's own record must be (a valid job, a sealed "
         'record whose request equals the request compiled from the job, a catalog of captured files that '
         'agrees with the sealed record, a collection of searches whose invocation is the prepared one, a '
         'search whose report is in the catalog) refuses loudly with ValueError before anything is '
         'interpreted. What is only supplied never raises: it gets a status and an issue and the other facts '
         'go on.\n'
         '\n'
         'The path, in the reader of every kind of database search (prepare_native_blast_database_inputs, '
         'then populate_native_blast_database_sheets):\n'
         '(1) A table of kinds. metadata_schema_registry() is one row for each kind of payload: the pair '
         '(consumer, schema id), the function that validates it and the function that populates a sheet from '
         'it (query identity, sequence database, profile, iteration and archive, then the located-record and '
         "population variants of the sequence kind, which reuse the sequence row's functions, and the "
         'function kind of an archive search, whose validator and populator live in their own module). The '
         'payload names its kind and the table decides what is done; a pair not in the table gets '
         "'unsupported' with the issue 'metadata_tuple_unregistered', and nothing else of it is read. A new "
         'kind is added by adding a row.\n'
         '(2) A closed shape. validate_native_blast_database_metadata_payload reads no file and calls no '
         'network. The payload must match its schema exactly (every field named, none added, tokens '
         'non-empty single-line text, digests 64 lowercase hexadecimal characters, pointers of JSON-pointer '
         'form, intervals two integers); some kinds add consistency rules on top. The first failure makes '
         "the payload 'invalid' with the pointer of the field. Duplicate keys and non-finite numbers are "
         'refused when a JSON document is decoded.\n'
         '(3) Lowering. Every address is replaced by what it names. An address that is wrong in itself (an '
         'undeclared document key, a JSON pointer that does not resolve, an interval whose start is not '
         "below its end, an entity whose slots do not fit its kind) makes the payload 'invalid'. An address "
         'whose source is only not there (bytes missing or not of the declared digest and size, no primary '
         'report of that output in the catalog, no profile file) leaves that one unit out of the normalized '
         "form with an issue, and the payload stays 'valid' with the rest. A pointer into a file that still "
         'has to be parsed (profile text, alignment, run table, entry table, XML) is kept as pending and is '
         "qualified after the parse exists, against that saved parse only: it comes out 'unavailable' when "
         "there is no parse, the bytes are missing or the pointer is not in the parse, and 'incompatible' "
         'when the parse is of other bytes or two parses of the file differ (the one-database reader, which '
         "parses only the query's profile, calls every such failure 'unavailable'); a unit whose pointer "
         'does not come out available is left out. A database identity the job did not select is a '
         "'relation_conflict', and a database key that names no selected database a 'relation_unresolved'; "
         "the unit is kept either way. A map from every normalized pointer back to the payload's own pointer "
         'is kept, so an issue found later is reported where the supplier wrote it, not at its position '
         'after units were left out.\n'
         '(4) Captured bytes, read once. Preparation reads each captured file through a per-call cache, only '
         "at a path of the authenticated catalog, and every read must have the catalog's size and sha256; a "
         'file that does not is unresolved, not used. A payload is held to its descriptor: the same (input, '
         'consumer, schema) twice, one input with two identities, bytes that are not JSON, or a payload that '
         "differs from the decoded bytes it was handed in as, each make that payload 'invalid' and the "
         'others go on. A document a payload points to is resolved only through the capture (a selected '
         'input, output or database manifest, metadata manifest or sidecar, or a received source) and must '
         'have the digest and size the job declares. Every issue of a payload is also written as a source '
         "relation, 'incompatible' when its code names a conflict or an invalid thing and 'unavailable' "
         "otherwise. The custody of each database becomes one relation too: 'available' only when the "
         "captured manifest and native paths equal the job's and every file check is verified with the "
         'observed digest equal to the expected one. Order is chosen in the code for a stated reason: '
         'profile files are parsed first, because that parse depends on no alignment choice and its sheets '
         'can then qualify a separately supplied master of an alignment. A master is taken from the payloads '
         'only when exactly one is given and none was selected; more than one is an '
         "'effective_master_conflict' and none is chosen, and one that differs from the selected master is "
         "the same conflict while the selected one stays; a master that names the query's own alignment file "
         'is circular and excluded.\n'
         '(5) Merge, where a disagreement drops both sides. What several payloads say about one search is '
         "joined: reference rows are appended and each description binding's index is moved by the rows "
         'before it; identical bindings are kept once. Two different database populations for the search '
         "give none ('database_population_conflict'). One sequence record claimed with two different "
         'digests, molecules or lengths loses its bindings on both sides '
         "('full_sequence_source_identity_conflict'); in the kinds that locate a record inside a file, "
         'claims that were not proven count toward the conflict too. The reader of every kind makes this '
         'check only when a payload of a kind that locates a record speaks of the search; the one-database '
         "reader makes it always. A payload's local profile keys are replaced by a hash of its own input "
         'key, the model, the database identity and the local key, so two payloads that reused a key cannot '
         "meet by accident; a key repeated inside one unit is refused ('profile_local_key_conflict'), and a "
         'key whose records differ, or an association given twice with different contents, is removed on '
         "both sides ('profile_source_association_conflict'). A dataset, metadata or population key that "
         'appears in two archive units leaves both units out, each with a conflict issue '
         "('vdb_local_key_conflict'); the code's comment says input order cannot choose a dataset. A unit of "
         'a valid payload whose search address matches no search of the collection is an issue '
         "('collection_search_address_unresolved').\n"
         '\n'
         'The variation, the reader of a search of one prepared database (the standard-database module). It '
         'is the same path with three adjustments.\n'
         '- Its bytes are handed in by the caller and no path is opened; the sealed record is checked '
         'against an identity given from outside it; every captured and received file is saved whole in the '
         'prepared record. Its own lesson, under leads_to, teaches this. A designer wants it where the '
         'preparation must give the same record again from saved bytes and its record must be checkable '
         'later with nothing read.\n'
         '- It takes only four rows of the same table (query identity and the sequence kind with its located '
         'and population variants). It refuses to start if the table does not hold them '
         "('metadata_registry_contract_conflict'), and any other pair is 'unsupported'. Profiles, iterations "
         'and archives are not its kinds: its job has one database and one stage.\n'
         '- Every search gets its sheet. populate_standard_blast_database_sheets makes one sequence-database '
         'sheet for every search of the collection, each with its binding result and its qualified metadata. '
         'A search that could not be tied gets a binding whose stage, database identity, profile key and '
         'provenance are all null, and a search with no metadata gets empty lists and a null target; the '
         'reasons are in the issue list beside. The validator of its saved set requires as many sheets, '
         'bindings and metadata results as searches, each for the same search key, so no search can vanish. '
         'The reader of every kind checks each sheet in the populator that makes it, and instead lets the '
         'program and the stage choose the sheet: rpsblast and rpstblastn make a profile sheet and the '
         'archive programs an archive sheet for every search, but psiblast and deltablast make a '
         "sequence-database sheet only for a search whose stage is 'sequence_database' and deltablast a "
         "profile sheet only for one whose stage is 'domain_database'; a search with no stage, or with two "
         "bindings left, gets no stage-specific sheet, and the code's comment says a domain or unqualified "
         'stage never acquires sequence-population meaning merely because metadata names the same report. '
         'Its facts still reach the one iteration sheet of the run.\n'
         'When to choose which: one sheet per search, with a placeholder where the tie is missing, where '
         'later steps must see every search and tell the tied from the untied, and the kind of sheet does '
         'not depend on the tie (one database, one stage). Sheets chosen by stage where the kind of sheet '
         'depends on what the search was, so that making a sheet on a guess would put facts under the wrong '
         'meaning; the untied search is then left without that sheet and the issue says why.\n'
         '\n'
         'The copies made for the three kinds of evidence (sequence homology, gene context, evolutionary '
         'history) are the same code in each module; they differ only in import lines, each importing the '
         'sheet, record and contract modules of its own kind.\n'
         '\n'
         'Fixed values: the 512 characters of a token, the digest and JSON-pointer forms, the three '
         'statuses, the issue codes and the rule that exactly one candidate may be chosen are the form of '
         'the record; which sheet a program makes is how the programs are defined. No decision of an Episode '
         'turns on them.',
 'shows': 'from function_library.readers.sequence_homology_evidence_native_blast_database_metadata import (\n'
          '    metadata_schema_registry, validate_native_blast_database_metadata_payload)\n'
          'for row in metadata_schema_registry():\n'
          "    print(row['consumer'], row['schema_id'], row['validator_function'], "
          "row['populator_function'])\n"
          "descriptor = dict(consumer='sequence_database', schema_id='a_kind_nobody_listed', "
          "input_key='supplied',\n"
          "                  artifact_ref='supplied-ref', sha256='0' * 64)\n"
          "result = validate_native_blast_database_metadata_payload({'schema': 'a_kind_nobody_listed'},\n"
          '    descriptor=descriptor, document_catalog={}, job={})\n'
          "print(result['status'], result['normalized'], [issue['detail_code'] for issue in "
          "result['issues']])\n"
          "assert result['status'] == 'unsupported' and result['normalized'] is None\n",
 'runs': 'python',
 'with': ('metadata_schema_registry',
          'validate_native_blast_database_metadata_payload',
          'populate_native_blast_database_sheets'),
 'seen_in': (('readers/sequence_homology_evidence_native_blast_database_metadata.py',
              'the reader of every kind of database search: metadata_schema_registry is the table; _SCHEMAS '
              'and the schema constants are the closed shapes; '
              'validate_native_blast_database_metadata_payload and _lower_payload accept and lower a '
              'payload; _Catalog reads each captured file once, checked by size and sha256; '
              'prepare_native_blast_database_inputs holds each payload to its descriptor and writes the '
              'relations; _sequence_units, _profile_units and _vdb_units merge and drop both sides of a '
              'disagreement; populate_native_blast_database_sheets lets program and stage choose each sheet'),
             ('readers/gene_context_evidence_native_blast_database_metadata.py',
              'the same code; only the imports differ (the profile, iteration, sequence-database, record and '
              'population modules of the gene context kind)'),
             ('readers/evolutionary_history_evidence_native_blast_database_metadata.py',
              'the same code; only the imports differ (the modules of the evolutionary history kind)'),
             ('readers/sequence_homology_evidence_native_blast_standard_database_metadata.py',
              'the variation: _TUPLES takes four rows of the same table and '
              'prepare_standard_blast_database_inputs refuses to start without them; _Supplied takes '
              'handed-in bytes instead of paths; _prepare_metadata holds each payload to its descriptor as '
              'the other reader does; qualify_standard_blast_sequence_metadata merges the rows of one search '
              'and drops a disagreement on both sides; populate_standard_blast_database_sheets makes one '
              'sheet for every search with an all-null binding where nothing could be tied'),
             ('readers/gene_context_evidence_native_blast_standard_database_metadata.py',
              'the same code as the sequence homology variation; only the imports differ'),
             ('readers/evolutionary_history_evidence_native_blast_standard_database_metadata.py',
              'the same code as the sequence homology variation; only the imports differ'),
             ('readers/*_evidence_native_blast_vdb_function_metadata.py',
              "the module of the table's function row, with its own validator and populator, to which the "
              'payload check hands over'),
             ('readers/*_evidence_native_blast_database_population_metadata.py',
              '_retain_preparation_records adds the original metadata bytes, the sealed record and the '
              "captured manifests to a population payload's result at the end of preparation"),
             ('forms/native_blast_database_contracts.py',
              'validate_native_blast_database_job and requested_job_from_native_blast_database are called '
              "first; the sealed record's request must equal the compiled request"),
             ('calculations/*_evidence_blast_sequence_database.py',
              'populate_blast_sequence_database_sheet makes the sequence-database sheet from what was '
              'merged'),
             ('readers/blast_vdb_inputs.py',
              'populate_blast_vdb_sheet makes the archive sheet and checks every cross reference of the '
              'merged units')),
 'leads_to': (('readers/lessons/sequence_homology_evidence_native_blast_standard_database_metadata/derive_standard_blast_database_search_binding/a_supplied_identity_or_tie_binds_only_when_bytes_read_again_agree_or_code_derives_the_same_tie_and_is_kept_as_a_row_with_its_status.py',
               'How each tie this path relies on is proven: a query record to its subject, a hit to its full '
               'sequence by a proof, a search to its database and stage, and a report to its query.'),
              ('readers/lessons/sequence_homology_evidence_native_blast_standard_database_metadata/prepare_standard_blast_database_inputs/a_search_is_prepared_from_bytes_handed_in_and_a_sealed_attempt_checked_against_an_outside_identity_and_every_supplied_fact_keeps_a_status.py',
               "The variation's own preparation, for a search of one prepared database: bytes handed in "
               'rather than read from paths, the sealed attempt checked against an identity from outside it, '
               'and every file kept whole.'),
              ('readers/lessons/sequence_homology_evidence_native_blast_database_population_metadata/extract_native_blast_database_population_associations/a_stated_population_is_carried_as_two_addresses_and_tied_to_the_searched_database_only_when_every_record_of_it_agrees.py',
               'One kind of this table followed through: a statement that the searched database stands for a '
               'population, carried as two addresses and tied to the database only when every record of it '
               'agrees.'),
              ('calculations/lessons/sequence_homology_evidence_blast_sequence_database/populate_blast_sequence_database_sheet/what_is_kept_of_a_search_lets_it_be_checked_again_the_rows_are_read_again_from_the_kept_bytes_and_a_saved_binding_is_checked_from_its_own_parts.py',
               'The sheet the merged facts of a sequence-database search go into, which keeps the native '
               'search whole so its rows are read again from the kept bytes and addressed only by native '
               'position.'))}
