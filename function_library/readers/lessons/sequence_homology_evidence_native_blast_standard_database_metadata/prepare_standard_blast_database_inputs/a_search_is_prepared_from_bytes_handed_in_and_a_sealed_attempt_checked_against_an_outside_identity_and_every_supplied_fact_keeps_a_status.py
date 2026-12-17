LESSON = {'topic': 'The inputs of one search of a prepared database are prepared from bytes that are handed in, never '
          'read from a path, with the sealed attempt checked against an identity that comes from outside it, '
          'and every supplied fact is kept with a status',
 'use_when': 'preparing, for a later calculation, what one run of an outside search program left behind (its '
             'job, its sealed record, its captured files) together with facts someone supplied about them, '
             'where the preparation must give the same record again from saved bytes, must read no file and '
             'call no network, and a fact that cannot be proven must stay visible with its status instead of '
             'being dropped or assumed',
 'files': ('task.py',),
 'says': 'prepare_standard_blast_database_inputs(job=, bundle=, attempt_identity=, artifact_catalog=, '
         'contents=, metadata_payloads=, subject_snapshots=, subject_contents=) returns one prepared record: '
         'the invocation (program, query kind, the request compiled from the job, the options with the '
         'requested hit and HSP limits read out of them as integers, the query operands, and whether the '
         'producer completed: it started, exited with zero and the sealed record lists no failure); the '
         'query records; the parsed profile sheets; one result for each supplied metadata payload; one row '
         'for each full-sequence proof (see the lesson on proofs); every captured and every received file '
         'kept whole; a list of source relations and a list of issues.\n'
         '\n'
         'What is particular to this reader is that it reads nothing. The caller hands it the bytes: '
         'contents maps an artifact reference to the bytes of that file and subject_contents maps a '
         "sequence's artifact reference to its bytes. The paths in the catalog are audit data and mean "
         'neither opening nor running. The module says it does no acquisition, file access, execution, '
         'scoring or Episode work. The sealed record is checked against the job and against an attempt '
         'identity that is passed in separately: the identity comes from the authenticated request and is '
         'never recovered from what the sealed record says of its own ownership, so a record that vouched '
         'for itself would not pass. The reader that prepares the other kinds of database search takes its '
         'bytes from the paths of an authenticated catalog instead; this one is given its bytes.\n'
         '\n'
         'Two kinds of failure, kept apart. The custody contract refuses loudly with '
         "ValueError('native_blast_standard_database_<code>') before anything is interpreted: a job or "
         'sealed record that is not valid against the job and the identity; a catalog whose fields are not '
         "the closed set, whose entries are not the sealed record's artifacts (a catalog row may add only a "
         'path, an artifact reference and a source reference to what the sealed record says of its '
         'artifact), or in which one artifact reference has two identities; bytes handed in for a reference '
         'the catalog does not hold; subject bytes that no snapshot names; a metadata descriptor of the '
         'wrong shape. What is only supplied or only captured may be missing or wrong without breaking that '
         "contract, and it is kept with a status: each metadata payload is 'valid', 'invalid' or "
         "'unsupported' (a pair of consumer and schema that this form does not list; nothing else of it is "
         "read) with coded issues; each captured or received file is 'available', 'unavailable' (its bytes "
         "were not handed in) or 'incompatible' (its size or sha256 differs from the catalog); and every "
         "issue of a metadata payload is also written as a source relation with the status 'incompatible' "
         "when its code names a conflict or an invalid thing and 'unavailable' otherwise. So a later step "
         'can tell what was found wrong from what could not be looked at, and nothing not looked at is '
         'reported as fine.\n'
         '\n'
         'A payload is held to its descriptor: the same (input, consumer, schema) twice, one input given two '
         'identities, a descriptor that is not the one the job declared, a selected-results input that was '
         'not received or that the job says is not a metadata input, and a payload that differs from the '
         "decoded bytes it was given as, each make that payload 'invalid' and the others go on. Documents a "
         'payload points to are resolved only through the capture (an input, an output file of the job, a '
         'database manifest, a metadata manifest, a sidecar, or a received source) and each must have the '
         'digest and size the job or the sealed record declares; one that does not is an issue on that '
         'payload and the payload goes on without it.\n'
         '\n'
         "Database custody is one relation for each database of the job: 'available' when the captured "
         "manifest equals the manifest in the job and every file check of the sealed record is 'verified', "
         "'incompatible' when it is not, 'unavailable' when the manifest bytes are not there or cannot be "
         'read. Derivation of the binding between a search and its database reads this relation (see the '
         'lesson on the binding).\n'
         '\n'
         'Every captured and received file is kept whole in the record as hexadecimal bytes, with its '
         'decoded JSON where it is a JSON file (a report that is not valid JSON stays bytes for its own '
         'parser). The module keeps the exact source bytes apart from the normalized symbols of any '
         'sequence. This is what lets the validators of the saved record (see the lesson on the saved '
         'record) check it again without reading anything.\n'
         '\n'
         "The query. Each record of a sequence query's file, or the master of each saved profile that has a "
         'sequence, becomes a query record with its text, molecule, length, sha256, the selected interval '
         "and a binding status. A '-query_loc' option is stored as a half-open interval (start minus one, "
         "end). The status is 'available' only when exactly one supplied relation names the record and "
         'exactly one supplied snapshot of the full sequence of the subject it names agrees with the bytes '
         "in symbols, molecule, length and sha256 (for a profile, also the relation's own sha256). With no "
         "relation, or with no snapshot received for the subject it names, the record is 'unavailable'; it "
         "is still made an operand, with no subject, and an issue ('explicit_subject_identity_unavailable') "
         'says the tie was not proven. With two relations, two snapshots for one subject, or a snapshot that '
         "disagrees, the record is 'incompatible' and is still made an operand, with no subject, and an "
         "issue ('query_identity_conflict') says so. Where the master of a profile is not complete or its "
         'columns do not map one to one onto master positions, where an interval ends past the full length, '
         "or where a symbol is outside the alphabet of its molecule, the record is 'incompatible' and makes "
         "no operand ('query_identity_conflict'); a profile master with no sequence makes no record and an "
         "issue ('pssm_master_unavailable'). A relation that names a record not in the query file, a "
         "relation of another input, a relation whose kind is not the job's query kind, and every relation "
         'listed as an effective alignment master (the job of this form takes a sequence or a profile query, '
         "never an alignment) are reported as unresolved ('query_record_address_unresolved'). Snapshots are "
         'checked before use (ASCII, upper case, the stated length and sha256, the alphabet of the stated '
         'molecule); one that fails is dropped with an issue. The reader of the other kinds of database '
         'search ties its query the same way; its lesson is named under leads_to.\n'
         '\n'
         'When this shape is right: the inputs of a later calculation come from a run someone else made and '
         'some facts about it were supplied. The supplied fact is kept whole, the captured bytes are the '
         'only evidence, and the outcome is recorded for each.\n'
         '\n'
         'Fixed values: a sha256 is 64 lowercase hexadecimal characters; the alphabets are the letter sets '
         'of protein, DNA and RNA; the closed sets of keys are the form of the record. No decision of an '
         'Episode turns on them.',
 'seen_in': (('readers/*_evidence_native_blast_standard_database_metadata.py',
              'prepare_standard_blast_database_inputs is the function; _Supplied checks the handed-in bytes '
              'and the catalog, _prepare_metadata holds each payload to its descriptor, _prepare_queries '
              'makes the query records and operands. The three copies are the same code and differ only in '
              "which kind's calculation, record, reader and contract modules they import"),
             ('forms/*_evidence_native_blast_standard_database_contracts.py',
              'validate_standard_blast_database_job, validate_standard_blast_database_bundle, '
              'validate_standard_blast_database_options and standard_blast_database_program_spec are called '
              'first and decide what is refused'),
             ('readers/*_evidence_native_blast_database_metadata.py',
              'validate_native_blast_database_metadata_payload checks each payload and '
              'metadata_schema_registry lists the pairs of consumer and schema (this form uses four of '
              'them)'),
             ('readers/blast_pssm_inputs.py',
              'read_blast_pssm parses a profile query into the sheet that is kept'),
             ('readers/blast_pssm_master_inputs.py',
              'extract_blast_pssm_master_metadata gives the master sequence of a profile and whether it is '
              'complete'),
             ('readers/*_evidence_native_blast_database_population_metadata.py',
              '_retain_preparation_records adds the original metadata bytes, the sealed record and the '
              "captured manifests to a population payload's result at the end of preparation")),
 'leads_to': (('readers/lessons/sequence_homology_evidence_native_blast_standard_database_metadata/derive_standard_blast_database_search_binding/a_supplied_identity_or_tie_binds_only_when_bytes_read_again_agree_or_code_derives_the_same_tie_and_is_kept_as_a_row_with_its_status.py',
               'How each tie made in this preparation is proven: a query record to its subject, a hit to its '
               'full sequence by a proof row, and the search to its one database derived from the custody '
               'relation.'),
              ('readers/lessons/sequence_homology_evidence_native_blast_standard_database_metadata/validate_standard_blast_database_prepared_inputs/a_saved_record_is_accepted_only_when_every_row_in_it_is_shown_to_come_from_the_originals_it_also_holds_with_nothing_read_and_nothing_rebuilt.py',
               'How the prepared record is checked later from the bytes and originals it holds, with nothing '
               'read from outside and the preparation never run again.'),
              ('forms/lessons/native_blast_masking_contracts/validate_original_bundle/the_sealed_record_of_an_attempt_is_accepted_only_against_the_plan_held_outside_it_and_every_absence_carries_its_failure.py',
               'What the sealed record of the attempt must say of itself and how it is held to the plan and '
               'identity kept outside it, which refuses the preparation before anything supplied is read.'),
              ('readers/lessons/sequence_homology_evidence_native_blast_database_metadata/prepare_native_blast_database_inputs/supplied_facts_about_a_search_enter_through_a_table_of_kinds_and_a_closed_shape_are_lowered_to_captured_bytes_and_each_keeps_a_status.py',
               'The reader of every other kind of database search, which takes its bytes from an '
               "authenticated catalog's paths, takes more kinds of payload and lets the program and stage "
               'choose each sheet.'))}
