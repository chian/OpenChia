LESSON = {'topic': "The forms of one outside program's run checked as a chain: the request as one exact variant, the "
          'facts supplied with it closed and then bound to that request, each result bound to both; every '
          'claim a result makes of itself is worked out again from its parts and every shortfall is a coded '
          'failure',
 'use_when': 'writing the forms for an outside program that is run on what a caller supplies (a request, '
             'facts about the inputs that came from elsewhere, and one or more kinds of result), when a '
             'later step must be able to trust that a result belongs to its request and says truly what it '
             'holds and what it lacks, without reading the files again',
 'files': ('task.py',),
 'with': ('build_vdb_utility_schemas',
          'validate_vdb_utility_operation',
          'validate_vdb_member_relationships',
          'validate_vdb_context_relationships',
          'validate_vdb_sequence_extraction',
          'validate_vdb_database_inspection'),
 'says': 'A run of an outside program is kept as three linked forms, and each is checked against the one '
         'before it: the request, the context of facts supplied with it, and the result. A result is '
         'accepted only when its request is valid, its context belongs to that request, and everything the '
         'result says of itself (that it is complete, which selectors went unmatched, which rows came '
         "unasked, how long a sequence is) is worked out again by the validator from the result's own parts. "
         'Every way the run fell short must be stated as a coded failure; nothing is inferred from a name, '
         'nothing is settled, sorted, renumbered or mended. The module is pure: it reads no file, and what '
         'can only be shown from the original bytes is left to the step that holds them. Here the program is '
         'the one that reads sequences, statistics and paths out of a VDB database (blast_vdb_cmd); the '
         'shape fits any program run on supplied inputs.\n'
         '\n'
         '1. The request (validate_vdb_utility_operation). The form is a list of seven exact variants, one '
         'for each way the program can be asked: entries given one by one, entries given as a batch file, '
         'all native sequences, all references, info, paths, paths_all. Each variant allows only its own '
         'parameters: asking for all references fixes include_filtered_reads to false; the three that only '
         'report fix the selection to null and include_filtered_reads to false; each fixes its output '
         'format. Write the form so when the choices of a request are not independent: a list of exact '
         'variants refuses a combination no variant allows, where one loose form with every option would '
         'accept it. After the shape come the relations a schema cannot say: the database inputs are '
         'numbered 0, 1, 2 ... in the order given; a list file is named exactly when the inputs come from '
         'one, and then each input states its place in it, also 0, 1, 2 ...; each input is bound to an '
         'absolute path, its value is one token (no whitespace, no control character), and an input given as '
         'a path is that bound path; selectors are numbered 0, 1, 2 ..., each one token, never the word all '
         'in any case and never with a comma; the files the request refers to (the database list, the entry '
         "batch) are each a different occurrence and each among the request's inputs. Order and repeats are "
         'kept: a selector given twice stays twice, and the extraction later matches a row to every selector '
         'equal to it, so what the result says of each selector is read by position against what was asked. '
         'The refusal comes before anything runs; no default is filled in, and no file is looked at.\n'
         '\n'
         '2. The supplied context, first alone (validate_vdb_context_relationships, and '
         'validate_vdb_member_relationships for each member). Source inputs are numbered without gaps and '
         'bound to absolute paths; every pointer to where a fact was reported is well formed (the empty text '
         'or text beginning with /, ~ only as ~0 or ~1); member binding keys are unique; every sample link '
         'and every member names a dataset some source declares (a source with no dataset key declares '
         'none); a member that names a sample finds at least one link for it, and all of them give the same '
         'sample and biosample identity, so one sample is never tied to two identities. A member carries '
         'only the identity its kind allows: a read identity only for a read, a reference identity only for '
         'a reference or a whole-genome sequence, neither for a member of kind unknown, which is kept as a '
         'kind of its own; the member and each identity say where they were reported. Nothing is inferred: '
         'no sequence identifier is read to decide what a member is, and its relationship (reported_origin, '
         'catalog_membership) is the one supplied. A pointer identifies evidence; it gives no access to the '
         'bytes and does not show the metadata true. This first step needs no request, file or database '
         'binding, and it is also called on its own: the registry binds it as the check of a saved context '
         'record (VDBUtilityContext) and of a member record (VDBMember), and the result views check a '
         'context row with it.\n'
         '\n'
         '3. The context bound to the request (validate_vdb_utility_context), each check leaning on what the '
         'one before fixed. The view agrees: the same selection kind and include_filtered_reads; one source '
         'input for each database input of the request, in the same place, with the same kind, value and '
         'bound path; a request for all references has at least one source of dataset type csra; one entry '
         "binding for each selector, in order, with the selector's value. Given a database binding, it is of "
         "kind vdb with molecule dna or unknown, has the request's key and lists every bound path; database "
         'keys and occurrence ids are not repeated; each declared dependency has its own ordinal, names a '
         'binding that is present and a position inside its paths, and names a list file and entry exactly '
         "when it came from one. Given the request's input occurrences: they are inputs, none is a database "
         "occurrence, they are the request's non-database inputs in order, the database list and entry batch "
         "are there with their roles and in text, and a dependency that points into the request's own list "
         'agrees with that entry in reference and bound path. The function says its own limits: with no '
         "database binding only the selection and the internal links are checked, and a list's bytes, a "
         "database-side occurrence's role and the content of the metadata are not checked here; the step "
         'that checks the context against the original bytes shows them (authenticate_vdb_utility_context in '
         'tools/native_blast_vdb_utility_context.py). It is called where the context is built from what was '
         "captured (qualify_vdb_utility_context), where a finished job's context is checked, and before a "
         'result is projected for a reader (with the input occurrences only when the output was parsed).\n'
         '\n'
         '4. Each result through one shared check, then its own. Both result validators first require: the '
         "request valid and its mode one this result answers; the program's outcome coherent; the context "
         'bound to the request with the database binding and input occurrences; input, output and '
         "error-stream occurrences unique and apart from the database's; the output in the format the "
         'request asked for; the error stream a text output of role stderr. Then every shortfall must carry '
         'its failure: a failed outcome native_nonzero_exit when the program started and native_start_failed '
         'when it did not; a writer not closed output_writer_not_closed; an incomplete inventory '
         'output_inventory_incomplete; each stream not complete output_completeness_unestablished or '
         'output_missing naming that stream. A record that falls short without saying so is refused '
         '(blast_utility_native_outcome_unqualified, blast_utility_capture_unqualified), so a shortfall is '
         'never left for a reader to infer from a missing file or an empty list.\n'
         '\n'
         "The extraction (validate_vdb_sequence_extraction). Each row's key is the output occurrence and the "
         "row's native ordinal, its line the ordinal plus one; ordinals only increase and gaps are allowed, "
         'because a row the program left out stays a gap. How a row met what was asked is one of four words: '
         'exact (the selectors it names are exactly those equal to its identifier or accession), explicit '
         '(it names every exact selector and may name others a supplied binding ties it to), unresolved '
         "(none named and none equal), not_applicable when everything was asked for. The record's lists of "
         'unmatched selectors and of unexpected rows must equal what the rows give; a record never lists '
         "them by its own say. The sequence is normalized again by the tool of the kind's database "
         'extraction (upper case; whitespace, or a symbol outside the DNA alphabet, gives no count); the '
         'returned count must equal the valid symbols and a reported length must equal the count, or the row '
         'carries sequence_symbol_invalid or sequence_length_conflict; a row without a count carries some '
         "failure; a row called complete has a count and no failure. A row's member is the one member of the "
         'context with its identifier, none when there is none or several, and several require '
         'supplied_binding_conflict at the association stage naming the row and its line. A partial '
         'extraction is a valid record; the claim complete_selection is accepted only when no selector is '
         'missing, no row is unexpected, the record has no failure, every row is complete, the outcome '
         'succeeded with its writer closed and inventory complete, and both streams are complete (else '
         'blast_utility_complete_selection_unestablished): completeness is a conjunction code rechecks, '
         "never a flag taken on the producer's word.\n"
         '\n'
         'The inspection (validate_vdb_database_inspection). In info mode the record holds native fields '
         'only, each a value or a reason it is missing, placed in the output. Nine field names are possible '
         'and each fixes its unit and meaning (input tokens, paths, sequences, nt), so a count is read for '
         'what it counts and none is a search denominator or a confidence; the average stays the integer the '
         'program reported and is never worked out from the others. A field name that appears twice requires '
         'a failure, database_metadata_conflict when the repeats differ in value or unit and '
         'duplicate_native_identity when they agree; the validator neither picks one nor drops the repeat. '
         'In paths and paths_all mode the record holds sections (vdb, vdb_alias, blast_db_alias) and path '
         'rows. Each section states one of three presences, not_reported (no header printed), reported_empty '
         'or reported_values, so an empty section is never taken for one that was not printed; each header '
         'and each path keeps its line number, so every entry can be found again in the printed text; header '
         'lines, path ordinals and path lines must already increase, and a listing whose order contradicts '
         'its line numbers is refused, not sorted; in paths mode only the vdb section may be reported; each '
         "path lies between its section's header and the next header printed, is not the text None, holds no "
         'NUL or line break, and equals the reference or bound path of every dependency it says it matches. '
         'The inspection may call itself complete only when both streams are complete, the writer closed and '
         "the inventory complete; unlike the extraction's complete_selection, the outcome's state is not "
         'among those conditions.\n'
         '\n'
         'How these forms join the family they extend (build_vdb_utility_schemas). They are built from deep '
         "copies of the family's existing forms, so no old form is touched: the artifact occurrence gains "
         'the role entry_batch and three native formats; the native field gains one branch for each of the '
         'nine names; the extraction and the inspection are the old forms with the request, the input, '
         'output and error-stream occurrences and the context added and their own version constant, and each '
         'extracted row gains its member and association, with the native object id and the ranges fixed to '
         'null, the length basis fixed to the returned sequence and the molecule to dna. The registry module '
         'wraps the old request, extraction and inspection forms each with its new one in an either-or, adds '
         'the nine field branches beside the old ones, takes the widened occurrence form in place of the '
         'old, and sends a record here by its version constant; the rule it states is never to widen an old '
         "nested enum. The two modules each need the other, so the validators here import the registry's "
         'checks inside their bodies, when called: copy that late import wherever two modules depend on each '
         'other.\n'
         '\n'
         'Fixed numbers. Counts and ordinals are integers from 0, line length and sequence length from 1, a '
         'digest is 64 lowercase hexadecimal characters; these are limits of the form. The conditions of '
         "complete_selection and of a complete inspection are the form's fixed definition of complete. No "
         'decision of an Episode turns on any of them.\n'
         '\n'
         'The three files of this module are one contract kept once for each kind of evidence: the same '
         "code, with only the import lines naming that kind's record, preparation, standard-database and "
         "utility contracts and its extraction tool; an Episode of a kind binds its kind's copy.",
 'shows': 'from function_library.forms.sequence_homology_evidence_blast_vdb_utility_contracts import (\n'
          '    validate_vdb_utility_operation, validate_vdb_utility_context)\n'
          'from function_library.records.sequence_homology_evidence_domain import ContractError\n'
          "P = {'source_ref': 's', 'pointer': ''}\n"
          "op = {'version': 'blast_vdb_utility_operation', 'program': 'blast_vdb_cmd', 'mode': 'info',\n"
          "      'input_occurrence_ids': [], 'database_key': 'db1', 'molecule': 'dna',\n"
          "      'parameters': {'database_selection': {'source': 'db', 'list_occurrence_id': None,\n"
          "                         'inputs': [{'ordinal': 0, 'kind': 'path', 'value': '/data/run1',\n"
          "                                     'binding_native_path': '/data/run1', 'list_entry_ordinal': "
          'None}]},\n'
          "                     'line_length': 80, 'selection': None, 'include_filtered_reads': False,\n"
          "                     'output_format': 'blast_vdb_info_text'}}\n"
          "print(validate_vdb_utility_operation(op)['mode'])\n"
          "context = {'version': 'blast_vdb_utility_context', 'selection_kind': None, "
          "'include_filtered_reads': False,\n"
          "           'source_inputs': [{'ordinal': 0, 'selected_input': {'kind': 'path', 'value': "
          "'/data/run1'},\n"
          "                              'binding_native_path': '/data/run1', 'dataset_key': 'd', "
          "'dataset_type': 'sra',\n"
          "                              'snapshot': {'release': None, 'snapshot_id': None, "
          "'manifest_sha256': None},\n"
          "                              'run_identifiers': [], 'source': P}],\n"
          "           'entry_identifier_bindings': [], 'member_bindings': [], 'sample_links': [],\n"
          "           'declared_dependencies': [], 'dependency_database_bindings': []}\n"
          "print(validate_vdb_utility_context(context, operation=op)['version'])\n"
          "context['source_inputs'][0]['binding_native_path'] = '/data/run2'\n"
          'try:\n'
          '    validate_vdb_utility_context(context, operation=op)\n'
          'except ContractError as error:\n'
          '    print(error)\n'
          "op['parameters']['selection'] = {'kind': 'all_references'}\n"
          'try:\n'
          '    validate_vdb_utility_operation(op)\n'
          'except ContractError as error:\n'
          '    print(error)\n',
 'runs': 'python',
 'seen_in': (('forms/sequence_homology_evidence_blast_vdb_utility_contracts.py',
              'the whole chain: _VARIANTS and VDB_OPERATION_SCHEMA (seven exact variants), '
              'validate_vdb_utility_operation, validate_vdb_member_relationships and '
              'validate_vdb_context_relationships (the context alone), validate_vdb_utility_context (bound '
              'to the request), _result_context (the shared check of both results and the failures every '
              'shortfall needs), validate_vdb_sequence_extraction and validate_vdb_database_inspection; '
              '_FIELD_TYPES fixes the unit and meaning of the nine inspection fields; '
              'build_vdb_utility_schemas adds the branches by deep copy'),
             ('forms/evolutionary_history_evidence_blast_vdb_utility_contracts.py',
              'the same code for the evolutionary-history kind of evidence; only the import lines differ'),
             ('forms/gene_context_evidence_blast_vdb_utility_contracts.py',
              'the same code for the gene-context kind of evidence; only the import lines differ'),
             ('forms/sequence_homology_evidence_blast_utility_contracts.py',
              'the registry: builds these branches after the preparation branches are fixed, wraps old and '
              'new in an either-or, sends records of version blast_vdb_utility_operation, '
              'blast_vdb_sequence_extraction and blast_vdb_database_inspection here, binds VDBUtilityContext '
              'and VDBMember to the two relation checks; _outcome, _occurrences, _pointer, _fields and '
              '_diagnostics are the shared checks the validators here call; _metadata_relationships asks the '
              'same of the plain database inspection, with one difference: there a repeated count that '
              'agrees needs no failure, only a clash does'),
             ('forms/sequence_homology_evidence_blast_preparation_contracts.py',
              'DATABASE_DEPENDENCY_SCHEMA, the form of a declared dependency the context carries'),
             ('tools/sequence_homology_evidence_blast_database_extraction.py',
              'normalize_blast_utility_sequence_symbols: the one normalization of a returned sequence and '
              'its count, which the extraction validator recomputes with'),
             ('tools/native_blast_vdb_utility_context.py',
              'qualify_vdb_utility_context builds the context from the captured request and checks it with '
              'validate_vdb_utility_context; authenticate_vdb_utility_context checks it against the original '
              'bytes, where what this module leaves unchecked (list bytes, database-side roles, metadata '
              'content) is shown true'),
             ('jobs/native_blast_utility_*context.py',
              'the context of a finished job is checked with validate_vdb_utility_context, with the database '
              'binding and the input occurrences'),
             ('jobs/native_blast_vdb_utility_execution.py',
              'the isolated run whose outcome and failures the shared result check reads'),
             ('readers/sequence_homology_evidence_blast_utility_result_views.py',
              'the reading back: a result is projected only after validate_vdb_utility_context (input '
              'occurrences only when the output was parsed), and a saved context row is checked with '
              'validate_vdb_context_relationships; VDB_DATABASE_FIELDS lists the nine field names a view may '
              'select')),
 'leads_to': (('forms/lessons/sequence_homology_evidence_blast_utility_contracts/blast_utility_schema_for_version/a_new_kind_of_record_joins_a_closed_family_as_new_branches_and_the_old_ones_stay_exact.py',
               'the pattern build_vdb_utility_schemas is one case of: a new kind joins a closed family '
               'beside the old forms, which stay exact'),
              ('forms/lessons/sequence_homology_evidence_blast_utility_contracts/validate_blast_utility_record/shape_first_then_the_record_checked_against_itself.py',
               'the pattern of every step here: the shape first, then the parts checked against each other '
               'and against the record they belong to'),
              ('forms/lessons/sequence_homology_evidence_blast_utility_contracts/validate_blast_utility_record/a_wrong_form_is_refused_and_a_fault_in_the_data_is_kept_as_a_coded_issue.py',
               'the pattern of the coded failures: a malformed record is refused, a fault of the program is '
               'written in'),
              ('forms/lessons/protein_conservation_result_contracts/validate_conservation_selection/a_part_says_how_it_stands_to_the_whole_and_claims_the_whole_only_on_evidence_in_the_same_record.py',
               "the pattern of the extraction's population and its complete_selection, with its other cases"),
              ('forms/lessons/evolutionary_history_evidence_protein_structure_contracts/validate_parsed_structure/what_is_read_from_a_file_keeps_its_place_in_the_file_and_a_rewrite_keeps_the_original_beside_it.py',
               "the pattern of the inspection's path listing, kept by line in its sections"),
              ('forms/lessons/native_fluorescence_contracts/validate_fluorescence_job/a_bundle_of_declarations_is_checked_as_a_linked_graph_before_any_data_is_read.py',
               'the same check of records that point at one another by key, run as a linked graph before any '
               'data is read, for a bundle of fluorescence declarations, with its adjustments for steps '
               'declared ahead and for declarations written apart'),
              ('forms/lessons/sequence_homology_evidence_blast_utility_contracts/validate_blast_utility_record/a_contract_kept_as_one_copy_for_each_kind_of_evidence_is_the_same_code_bound_to_that_kinds_own_modules.py',
               'why there are three copies of this module and which one an Episode binds'),
              ('tools/lessons/native_blast_vdb_utility_context/authenticate_vdb_utility_context/authenticate.py',
               'where what this pure contract does not check is shown true from the original bytes'),
              ('readers/lessons/sequence_homology_evidence_blast_utility_result_views/validate_blast_utility_projection/a_view_is_trusted_only_after_what_it_may_hold_and_the_references_it_hands_on_are_derived_again.py',
               'how these results are checked again when read back for a receiver; the VDB kind has its own '
               'branch, which recomputes the reason beside every empty value'))}
