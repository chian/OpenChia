LESSON = {'topic': "A function reaches a search's function sheet from the database's own feature records, which need "
          'no supply, or from a supplied payload whose every scope is declared and which passes closed '
          'gates; a supplied record is marked where it fails, a supplied census or dependency is qualified '
          'and never computed with, and supply never decides whether the evidence exists',
 'use_when': "widening evidence that a source already carries (functions written in a database's records of "
             'the parts of a sequence) with facts that someone supplies (a function of the whole sequence or '
             'of a sample, a relation of dependence between hits, an enumeration of the population '
             'searched), where each fact must stay tied to the record and the address that gave it, a later '
             'calculation will weigh and correct by what was supplied, several suppliers may speak of one '
             'search, and one bad supplier or one bad search must not remove evidence or sink the others',
 'files': ('task.py',),
 'says': "The point. A search's function sheet takes its functions from two places, and each may claim only "
         "what it can state. The database's own records of the parts of a sequence give literal, "
         "feature-scoped assignments: a function written in a feature's record is attached to that feature "
         'and never read as a function of the whole sequence that holds it. Everything else (a function of '
         'the whole sequence, a function of a sample, a relation of dependence between targets, an '
         'enumeration of the population searched) exists only when it is supplied, in a payload where every '
         'scope is written in declared fields: no file name, title, accession spelling or native report '
         'supplies a scope. Supplied records pass a closed form, gates that each refuse one named thing, and '
         'checks against their sources, and every refusal is an issue at the address the supplier wrote. '
         "Supply only adds: every search gets its function sheet from the database's own feature records "
         'even when every supplied record for it was rejected, and a supplied census or dependency is '
         'qualified against the search and never used to compute anything here.\n'
         '\n'
         'When to use it. Where evidence the source already carries is to be widened by supplied facts, and '
         'a later calculation weighs functions and corrects by a population or by hits that are not '
         "independent. The obvious other designs go wrong there: reading a feature's function as the "
         "sequence's attributes it to hits that fall outside the feature; taking a scope from names or "
         'report text guesses it; letting the first of two suppliers win picks by order; making the sheet '
         'depend on supply lets one bad supplier remove evidence the database itself states. Where no '
         'correction by population or dependence is wanted, nothing is supplied and the sheet is made from '
         "the database's records alone.\n"
         '\n'
         'The path. (1) extract_blast_vdb_feature_function_assignments reads each metadata row of the '
         "search's sheet that is about a feature and lists functions. The feature bindings with the row's "
         'feature identifier that agree with it on dataset and member must all name one address, and the row '
         "must carry its raw feature; otherwise nothing is made from that row, 'assignment_entity_conflict' "
         'names the row and the bindings it matched, and no other address is tried. Each listed function '
         "becomes one record: its key is a digest of the address, the metadata key and the function's place "
         'in the list (the same function of the same feature in the same record always has the same key); '
         "its scope is 'feature'; its scope origin is 'native_feature_record' when the row was read by the "
         "database's parser and 'supplied_explicit_scope' when the row was supplied; its sources are the "
         "function's, the row's, the linkage and every matching feature binding, each once.\n"
         '(2) A supplied payload is validated once, where it is received, by '
         "validate_native_blast_vdb_function_metadata_payload. A descriptor of another kind is 'unsupported' "
         'and nothing is read. A payload that is not plain finite JSON raises ValueError before any check. '
         'Otherwise the document catalog must be of the function kind and carry the same descriptor; the '
         'payload must match the one closed wire schema, which native_blast_vdb_function_metadata_schema '
         'hands out as a detached copy (every object closed except the free native_record of a dependency or '
         'a census; integers tested as exact integers, so true is not a count); and a second walk over the '
         'same shapes holds what a schema cannot say: an assignment names exactly the slots of its scope (a '
         'whole sequence its member, a feature its member and feature, a sample its sample key), an address '
         'names a feature exactly when its scope is feature, and a target identity is the full member '
         'sequence exactly when its scope is a whole sequence, and then has no coding description '
         "('entity_slots_invalid'). The walk finds a shape by being the same object as the schema's "
         'constant, so each rule holds wherever the shape is nested, in the wire form and in the lowered '
         'form. The shared lowering then turns every address into the captured source it names. A search '
         'unit that names a declared document whose bytes were not supplied or do not match, or whose search '
         'has not exactly one primary report, is dropped with an issue and the others are kept; an address '
         'that names an undeclared document, or a JSON pointer that is not in its document, makes the whole '
         "payload 'invalid'. Last, the sources are qualified, in two sizes of refusal. Two documents that "
         'give one source reference two identities, or one artifact two digests or sizes, make the source '
         "itself ambiguous: the payload is 'invalid' and no lowered form is kept "
         "('document_source_identity_conflict'). A census whose provenance anywhere inside it (entities, "
         'proofs, bindings, dependency records) is a primary report of the catalog (by artifact, source '
         'reference, or digest and size), or whose annotation snapshot states a digest other than the '
         "'content_sha256' at the pointer of its JSON source, is marked 'relation_conflict' at the address "
         "of that provenance or snapshot source inside the census, and the payload stays 'valid'; only a "
         "digest the pointed record states is compared, not the source document's own hash. The envelope "
         "keeps the payload as supplied, its lowered form, the map back to the supplier's addresses and "
         'every issue, and the caller keeps every envelope, rejected ones too.\n'
         '(3) populate_native_blast_vdb_function_sheets takes the base sheet set (the one '
         'populate_native_blast_database_sheets makes without a native convergence binding; the set that '
         'carries one has another schema and is refused), the prepared inputs holding the envelopes and the '
         'catalog of captured files, reads no path and parses no bytes again. For each search unit of each '
         "valid envelope, gates in order: the lowered unit's closed shape and field relations again; every "
         "document its provenances use must be in the envelope (else 'vdb_function_input_records_conflict') "
         'and in the catalog under the same artifact with the same source reference, digest and size (absent '
         'from the catalog is unresolved, different is a conflict: '
         "'vdb_function_artifact_catalog_conflict'); exactly one base search with its key (none "
         "'vdb_function_base_search_unavailable', several 'vdb_function_base_search_ambiguous'); exactly one "
         'primary report of the catalog for it, with the output key the supplier named, and that the report '
         "the base sheet retained; the base sheet's own search key equal to the unit's "
         "('vdb_function_base_sheet_invalid'). A unit that fails is left out whole with one issue at its "
         'original address, and the others go on. Of a unit that passes, a record is used only when no '
         'issue, unresolved or conflict, sits at its own original address or below it. Dependency and census '
         'keys are identities within one search: when two records, in one envelope or in two, have one key '
         'for one search, every one of them is refused with an issue at each address, so that no source wins '
         'by coming first. Assignments of the same content are one record with the sources of both; '
         'assignments of one key with different content stay apart, are marked conflicting in the sheet, and '
         'none of them gives an observation that can be used (where they name one target, none is made).\n'
         '(4) Every distinct base search that passes the same base checks (it is one row of the sheet set, '
         'it has exactly one primary report of the catalog and that is the report its sheet retained, its '
         'sheet carries its own search key) then gets one sheet: populate_blast_vdb_function_sheet is called '
         'with the usable records of all the units that passed for it, or with three empty lists when none '
         "did, and the result is checked by validate_blast_vdb_function_sheet. The module's comment gives "
         'the reason: native feature metadata needs no supplied assignment payload, so every retained search '
         'is populated even when all supplied units for it were rejected, and no rejected label enters the '
         'sheet.\n'
         '\n'
         "What a supplied assignment may claim. It cannot bring a function that the search's records do not "
         'state: every assignment, extracted or supplied, must name by its metadata key exactly one metadata '
         'row of the sheet, that row must be about the same target (the feature, the member or the sample), '
         "the function at its ordinal must be that row's, the row must have a linkage source and must not be "
         'one the base sheet flagged (unverified native extraction, entity conflict, sequence identity '
         "conflict), and an origin of 'native_feature_record' must be a feature assignment matching a row "
         'the parser read, from the same source. What supply adds is the scope. In a translated search a '
         'whole-sequence assignment must name as its witness a CDS feature that spans the whole member '
         'sequence, and a witness named anywhere else is a conflict. A sample assignment is kept as a '
         "record, its link carries 'sample_assignment_not_query_function', and no observation is made from "
         'it: a function of a sample is not a function of the query.\n'
         '\n'
         'A supplied census or dependency is qualified, never computed with. Each gets a link result, '
         "'available', 'unavailable' or 'incompatible', with a reason (the first contradiction, else the "
         'first issue) and every issue; no target group or weight is computed in the reader, and the '
         'calculator told which census to use corrects by it only when that link result is available. A '
         'census must state a unit fitting its scope (member instances for whole sequences, feature '
         'instances for features), a total equal to the number of distinct targets it lists, and be complete '
         "and fully paginated ('census_unit_mismatch', 'census_count_conflict', 'census_partial'). Its scope "
         "must be 'searched_population' and its datasets exactly the search's, with the same identifier, "
         'selected input, snapshot and filtered-read and mode settings; a value stated on neither side or on '
         "one only is not a contradiction but a missing input, which makes the census 'unavailable' and not "
         "'incompatible'. Its functions must be in the namespace of its annotation snapshot, and each "
         "binding of an assignment to a census entity must carry that snapshot's digest and name an "
         'assignment and an entity at the same address; and every available observation of a function in the '
         "census's namespace needs such a binding. Each entity's membership is proved by its sequence text: "
         'digest, length and molecule of the target (for a feature also of the parent sequence; for a whole '
         'sequence the target and parent identities must be the same) and, for a coding feature, a text that '
         'translates in the stated code and codon start to the stored translation (a start codon read as M '
         'is allowed); two proofs of one entity and one normalization that give different sequences are a '
         'count conflict. A census or its enumeration whose source is the report of this search gets '
         "'census_membership_unverified' with 'report_used_as_census', which makes it 'unavailable'; an "
         'identity proof whose sequence or linkage source is that report gets the same issue with '
         "'identity_proof_conflict', which makes it 'incompatible': a search cannot be its own census. The "
         'comment gives the limit: a literal source relation is not an authentication of outside bytes, it '
         'can only reject this use. Every target the search observed with an eligible alignment must appear '
         'in the census exactly once with the same identities, and with the same sample origins where both '
         'state them, since a target with no known function still belongs to the partition; and every '
         "function observed on a target must be among that census entity's functions ('census_zero_conflict' "
         "when no census entity has it, 'census_function_missing' otherwise). A dependency names at least "
         'two distinct targets and a relation (same original molecule, same library, same study, declared '
         'dependent); fewer, or one named twice, is a conflict; a target not in the sheet (for a dependency '
         "inside a census, not among the census's entities), or a record with no source or no native record, "
         "leaves it unresolved. An unresolved dependency inside a census does not change the census's "
         'status: the comment says such edges qualify the dependence model, not the enumeration, and they '
         'stay in the saved issues for the calculator.\n'
         '\n'
         'What a failure costs. A failure belongs to one unit, one record or one search. If making or '
         "checking a search's sheet raises, that search gets no sheet and an issue "
         "('vdb_function_input_records_conflict' when a record key is duplicated or a record's fields are "
         "invalid, 'vdb_function_base_sheet_invalid' otherwise) at the address of every unit that passed for "
         "it, or, when none did, on the descriptor of the job's query input, at '/vdb'; nothing is retried "
         'with fewer records, and the other searches are untouched. The base-search checks are made for '
         'searches with no supply as well. Input from the caller that is not shaped as expected (wrong '
         'schemas, a malformed envelope or catalog entry) raises '
         "ValueError('blast_vdb_function_sheet_schema_invalid') and stops the call: that is the caller "
         'handing over a malformed record, not a supplier being wrong. The issues of every envelope of the '
         'function kind, valid or not, are copied into the result.\n'
         '\n'
         "Why it is built so, from the modules' own statements: the form of the wire and the relations "
         'within a record are fixed where the payload is read; whether a record is scientifically compatible '
         "with its search belongs to the function sheet's links; proving where the files came from belongs "
         'to the caller that acquired them.\n'
         '\n'
         'The copies. The three function-inputs modules and the three function-metadata modules (sequence '
         'homology, evolutionary history, gene context evidence) are each the same code line for line and '
         "differ only in import lines: a function-inputs module imports its own kind's base calculator, and "
         "a function-metadata module imports its own kind's function-inputs and database-metadata modules, "
         'whose registry names it. Nothing here differs in what it does, so there is no variation to teach: '
         'a designer copies one.\n'
         '\n'
         'Fixed values: none that takes a decision from an Episode. The closed value sets (scopes, scope '
         'origins, relations, census scopes and units, codon starts 1 to 3, mode values 0 to 2) and the '
         '512-character limit of a token of the shared forms are the form of the record and the issue words '
         'its vocabulary; which reasons count as contradictions and which as absences is a fixed '
         'classification inside checking code, which decides what a record can be used for and not what an '
         'Episode should do.',
 'shows': 'from function_library.readers.sequence_homology_evidence_native_blast_vdb_function_metadata '
          'import native_blast_vdb_function_metadata_schema\n'
          'schema = native_blast_vdb_function_metadata_schema()\n'
          "unit = schema['properties']['searches']['items']\n"
          "print(sorted(unit['properties']))  # one search: its key and the three lists a supplier may give\n"
          "assignment = unit['properties']['supplied_assignments']['items']\n"
          "print(assignment['properties']['assignment_scope']['enum'], assignment['additionalProperties'])  "
          '# the declared scopes; no field may be added\n'
          "schema['properties'].clear()\n"
          "print(sorted(native_blast_vdb_function_metadata_schema()['properties']))  # each caller gets a "
          'detached copy\n',
 'runs': 'python',
 'seen_in': (('readers/sequence_homology_evidence_native_blast_vdb_function_metadata.py',
              '_SCHEMA and its shapes (_ASSIGNMENT, _DEPENDENCY, _CENSUS, _TARGET_IDENTITY) are the closed '
              'wire form; _record_relationships the second walk; _qualify_catalog_sources the two sizes of '
              'refusal; populate_native_blast_vdb_function_sheets the gates (_unit_source_error, '
              '_report_matches), the record filter (_usable_records), the key collisions and the one sheet '
              'for every base search'),
             ('readers/evolutionary_history_evidence_native_blast_vdb_function_metadata.py',
              "the copy for evolutionary history evidence: the same code; it imports that kind's "
              'function-inputs and database-metadata modules'),
             ('readers/gene_context_evidence_native_blast_vdb_function_metadata.py',
              "the copy for gene context evidence: the same code; it imports that kind's function-inputs and "
              'database-metadata modules'),
             ('readers/sequence_homology_evidence_blast_vdb_function_inputs.py',
              'extract_blast_vdb_feature_function_assignments (_extract) makes the literal feature-scoped '
              'records; _assignment_issues is what holds a supplied assignment to a metadata row and its '
              'ordinal; _census_issues and _dependency_issues qualify what was supplied; _link turns issues '
              'into a status and leaves unresolved dependencies of a census out of it'),
             ('readers/evolutionary_history_evidence_blast_vdb_function_inputs.py',
              "the copy for evolutionary history evidence: the same code; it imports that kind's base "
              'calculator'),
             ('readers/gene_context_evidence_blast_vdb_function_inputs.py',
              "the copy for gene context evidence: the same code; it imports that kind's base calculator"),
             ('readers/sequence_homology_evidence_native_blast_database_metadata.py',
              'prepare_native_blast_database_inputs makes the envelopes; _lower_payload lowers every address '
              'and drops an unresolved search unit with an issue; _original_pointer maps a lowered address '
              "back to the supplier's; _input_issue_descriptor owns an issue when no supplied unit spoke for "
              'a search; the registry row of the function kind names the validator and populator'),
             ('readers/blast_vdb_inputs.py',
              'bind_blast_vdb_metadata makes the metadata rows and feature bindings the extraction reads, '
              'and records whether a row was read by the parser or supplied'),
             ('calculations/sequence_homology_evidence_blast_vdb_function_calculators.py',
              'the reader of the sheet: a census is used for a correction only when its link result is '
              'available, and unavailable dependencies are handed to the grouping model')),
 'leads_to': (('readers/lessons/sequence_homology_evidence_blast_vdb_function_inputs/populate_blast_vdb_function_sheet/a_hit_is_attributed_to_a_function_only_by_measuring_the_original_alignment_against_the_target_and_keeping_each_failed_relation_as_a_named_reason.py',
               'What the function sheet does with the records that reach it: each alignment measured against '
               'the target the function is attached to, with each failed relation kept as a named reason.'),
              ('readers/lessons/sequence_homology_evidence_native_blast_database_metadata/prepare_native_blast_database_inputs/supplied_facts_about_a_search_enter_through_a_table_of_kinds_and_a_closed_shape_are_lowered_to_captured_bytes_and_each_keeps_a_status.py',
               'The shared table of kinds, closed shape and lowering of addresses to captured bytes that the '
               'function kind is one row of.'),
              ('calculations/lessons/sequence_homology_evidence_blast_vdb_function_calculators/calculate_blast_vdb_function_components/a_weighing_of_hits_says_what_it_rests_on_shared_sources_count_once_unknown_relations_are_assumed_or_withheld_and_a_census_corrects_only_when_shown_to_fit.py',
               'How a census or dependency qualified here is used: hits of one source counted once, unknown '
               'relations weighed as separate or withheld, and a census correcting only when its link result '
               'is available.'),
              ('readers/lessons/sequence_homology_evidence_native_blast_standard_database_metadata/qualify_standard_blast_sequence_metadata/a_function_recorded_for_a_feature_is_not_carried_as_the_function_of_the_whole_reference_and_scope_is_read_only_from_declared_fields.py',
               'The same rule in the reader of one prepared database: a function a record gives for a '
               'feature is emptied from the row of the whole reference a search matched, with scope read '
               'only from declared fields.'))}
