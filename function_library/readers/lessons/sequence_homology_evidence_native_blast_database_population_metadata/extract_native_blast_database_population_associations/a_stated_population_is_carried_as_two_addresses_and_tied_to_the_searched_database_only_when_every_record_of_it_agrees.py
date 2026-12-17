LESSON = {'topic': 'A statement that a searched database stands for a named population is carried as the addresses of '
          'two source records, tied to the database only when every independent record of that database '
          'agrees, with each failure named as missing or as conflicting, and a saved tie checked by building '
          'it again from the records kept whole',
 'use_when': 'an Episode may use a count over a population (how common each function is among what a '
             'database holds) only when sources it was given say the database it searched is that '
             'population; or any design where a stated relation between a result and an outside fact must '
             'travel through reading, keeping, joining, judging and saving with nothing inferred on the way '
             'and every missing or contradicting fact still visible at the end',
 'files': ('task.py',),
 'with': ('native_blast_database_sequence_population_metadata_schema',
          'validate_native_blast_database_population_associations'),
 'says': 'The point. The tie between a searched database and a named population (its database, release, '
         'scope, count unit, total and the count for each function) is never taken from a name or a path, '
         'and never stated by the form itself: the supplied metadata only says WHERE two records are (an '
         'assertion that the database is that population, and the census of the population), code keeps '
         'those records whole with the identity of their bytes, joins them to the one database the search is '
         "shown to have run against, and names everything that is missing or that contradicts. The module's "
         'docstring gives the reason: it preserves source assertions rather than deriving equality from a '
         'database path or name. What the tie buys at the end: when its status is available, the grader '
         'accepts the literal operand the search was run with as a name of the database whose census it '
         'holds; when statements were given and the status is not available, their reasons go into the '
         'reasons that keep the database profile from being used to adjust, and the comment there says '
         'unresolved statements cannot be bypassed by the older exact-name route. An empty list grants no '
         "new equivalence, and the grader's own exact-identity check of the profile still decides as "
         'before.\n'
         '\n'
         'The form (native_blast_database_sequence_population_metadata_schema). It takes the closed located '
         'form of supplied sequence metadata and adds two things: every search must carry '
         'database_population_associations (the list may be empty, the key may not be missing), each entry '
         'exactly association_key, database_key, assertion_source and census_source, the last two each '
         'exactly {source_ref, pointer}; and it re-tags source, a field the database profile of a search '
         "already requires, so that it is read as the key of the declared document the profile's figures "
         'came from. Closed means every field is required and no other allowed, so a misspelt or extra field '
         'refuses the payload whole. The two slots are tagged (population_association, population_source) '
         "for the metadata reader's lowering, which resolves each address against the declared documents and "
         'records an issue for each it cannot use: undeclared, not JSON, or not decodable is a conflict '
         '(source_record_invalid); absent, or nothing at the pointer, is only missing '
         '(source_record_unavailable); one source reference held under two different identities '
         '(source_address_conflict), or a report used as its own population source, is a conflict. Nothing '
         'is guessed at lowering: an address that does not resolve stays the supplied token (the code: never '
         'a new source) and is reported. Use this shape whenever a form must carry a relation to a fact the '
         'Episode cannot check on its own: the form holds the address and code compares.\n'
         '\n'
         'Keeping the records whole, once. When a payload is validated, _retain_document_records keeps, from '
         'the documents a statement names, of format json, whose bytes match their declared length and '
         "sha256 and that decode, the whole document at pointer '' and the value at each pointer asked for; "
         'a document that does not match or decode, or a pointer that leads nowhere, leaves no record (and '
         'the lowering has already named it). At preparation _retain_preparation_records adds the metadata '
         'payload itself, the captured bundle of the original job, whose size is the captured size (the '
         'code: never reconstructed by serialization), and the decoded database manifests. A record is '
         'exactly {source_ref, artifact_ref, sha256, size_bytes, pointer, value}, and duplicates are removed '
         'by a canonical text of the record (sorted keys, no spaces, no NaN), so two records are one when '
         'their content is.\n'
         '\n'
         'The selected database (_selected), or None. It is built only when all of these say the same: the '
         "request holds exactly one job kind; exactly one retained bundle has that kind's version and the "
         'request as its requested job; the database named is listed once in the job as a target prepared as '
         'a sequence database; its custody relation is available (for the standard-database job, one of kind '
         'database); the bundle captured it once, as a manifest artifact of the expected role and key, with '
         'the same native paths and the same digest and size as the manifest file the job declared; every '
         'captured check is verified with observed digest equal to expected, over the same files (path, '
         "digest, size) as the job's manifest; one retained record of the manifest has the same value, "
         'digest and size; and the realized and the requested command lines each hold exactly one -db, both '
         'with the operand equal to the native paths joined by a space. It is returned with pointers to '
         'where it was found (invocation_source, manifest_source). None is reported as '
         'selected_database_unavailable on every statement that names the database and is never replaced by '
         'a guess; one gap leaves no statement about that database available, rather than partly believed.\n'
         '\n'
         'The join (extract_native_blast_database_population_associations). It reads no file and decodes '
         'nothing: it first checks the records handed in exactly as the saved check does (below), then for '
         'each declared statement of the search joins the assertion record, the census record and the '
         'selected database, and gives one association for each statement and one issue for each reason. The '
         "search's statements are found from the original payload through the retained bundle's output "
         'manifest (without a bundle, through the lowered search key), so a search whose other fields could '
         'not be lowered still keeps its statements and reasons, and the standard-database reader keeps them '
         "even when the search's own report is unavailable. Where the metadata file is held under several "
         'source references, one association is kept for each, in order, duplicates staying. A valid '
         'population payload whose own record is not among the records handed in is refused by the record '
         'check at the start (blast_database_population_saved_relation_conflict) rather than given '
         'associations with no source; _declarations holds a second refusal for the same case '
         '(blast_database_population_source_record_unavailable). The associations go through the tools '
         "module's closed context check, which refuses a malformed row.\n"
         '\n'
         'Missing or conflicting (_row_details; its docstring: source qualification only, these codes carry '
         'no numerical confidence). Each reason is a pair (reason, is_conflict); conflicts become '
         'native_blast_metadata_relation_conflict issues, the rest '
         'native_blast_metadata_relation_unresolved, each with detail blast_database_population_<reason>, '
         "the statement's address and the search. Missing: selected_database_unavailable; "
         'source_record_unavailable (assertion or census record absent, or no database profile beside a '
         'census); population_release_unavailable and population_scope_unavailable. Conflicting: '
         'source_record_invalid (the assertion has other than exactly schema, relation, '
         'native_database_operand, database_manifest_sha256, population_identity and census_artifact, or is '
         'not blast_database_population_assertion with relation same_population); native_operand_conflict; '
         'manifest_identity_conflict; population_identity_conflict (other fields than the selected identity '
         'without its source, or a value differs); census_record_conflict (the census the assertion names by '
         'digest, size and pointer is not the one held, or the profile without its source is not the census '
         'value, or its source is not the census source). The comparison to copy is release and scope: if '
         'either side does not know it (None), the reason is a missing fact and neither equality nor '
         "conflict, because, in the code's words, an unknown required value establishes neither equality nor "
         'a contradiction; a selected database whose own release or scope is None is reported so whatever '
         'the assertion says. Every statement is checked and all its reasons kept, so a valid statement does '
         'not hide an unresolved one. The qualification in the tools module later checks the joined '
         "associations again on its own terms (adding checks against the search's report and the grader's "
         'database identity) and gives each, and the search, one status by the same split: available with no '
         'reason, unavailable when every reason is a missing fact, incompatible when any conflicts; an empty '
         "list is association_missing, so unavailable. The two statuses keep 'could not be found' apart from "
         "'the records disagree'.\n"
         '\n'
         'The saved check, by building again (validate_native_blast_database_population_associations; the '
         'module docstring: saved validation compares frozen records and original declarations without '
         're-running extraction, native parsing or grading). It returns the associations or raises '
         'blast_database_population_saved_relation_conflict at the first difference. (1) The records handed '
         'in equal, as a set, those every population metadata result retained, and no other metadata may '
         "carry such records. Inside the saved envelope each record's value must be what its pointer gives "
         "in the whole-document record of the same identity, and those must agree; a valid payload's own "
         'record must equal the payload; an available JSON document a statement names may not be missing '
         'from it unless an issue records that it could not be decoded (the code: a saved envelope cannot '
         'erase an available original JSON document); and each resolved document must equal its declaration '
         'and, for what comes from the original job (input, output, database manifest, metadata manifest, '
         'sidecar), be the very artifact, digest and size the retained bundle captured; with no retained '
         "bundle the selection stays unavailable, never accepted on the document's say. (2) The database "
         'profile is the one profile the valid sequence metadata gave the search, or None when there is none '
         "or they differ, and for a standard-database job None unless the search's own report is still "
         'available. (3) The list is a closed context. (4) There are as many associations as declarations, '
         'and each, in order, has the original metadata source, keys, selected database (rebuilt by the same '
         '_selected), sources (by the same _provenance) and records (by the same _record). An edited record, '
         'or an association dropped, added or reordered, refuses the whole list. The issues are not checked '
         'here: they are kept elsewhere. Use a check of this kind where the relation can be built again by '
         'code that makes no judgment, so the saved copy can be required to be identical; it needs the '
         'source records kept whole with their identity, which is why they are taken once from authenticated '
         'bytes. In this library the standard-database reader calls it when it validates a saved set of '
         'sheets against their saved inputs; separately, when it validates the saved prepared inputs '
         'themselves, it holds the bundle record to the bundle and each other record to the value at its '
         'pointer in the authenticated bytes carried with those inputs. The native-database reader calls the '
         'retention and the join, not this check. The grader later rechecks its own saved relation by '
         'qualifying the saved context again and requiring the same result.\n'
         '\n'
         'Three copies. The sequence homology, gene context and evolutionary history modules are the same '
         'code; each takes the located form, the JSON decoder and the search-status check from its own '
         "chain's readers, which differ only in module names. Nothing is adjusted for any kind of evidence: "
         'there is no variation to choose between.\n'
         '\n'
         'Whose decision: none. The code states what the sources assert and what disagrees, and carries no '
         "confidence. Its fixed values are shapes of data and names the job's own form already uses: a "
         'digest of 64 lowercase hex digits, a size that is a whole number of at least 0, JSON pointers '
         'empty or beginning with a slash, the flag -db, the roles target and database_manifest, the '
         'preparation type sequence_database.',
 'shows': 'from '
          'function_library.readers.sequence_homology_evidence_native_blast_database_population_metadata '
          'import extract_native_blast_database_population_associations, '
          'validate_native_blast_database_population_associations\n'
          "key = {'artifact_key': 'r.json', 'member_ordinal': None, 'report_index': 0, 'search_pointer': "
          "'/BlastOutput2/0/report/results/search'}\n"
          "prepared = {'metadata': [], 'invocation': {'request': {'native_blast_database': {'databases': "
          "[]}}}, 'source_relations': []}\n"
          "result = extract_native_blast_database_population_associations(search={'search_key': key}, "
          'prepared_inputs=prepared, source_records=[], database_profile=None)\n'
          "assert result == {'schema': 'native_blast_database_population_associations', 'associations': [], "
          "'issues': []}\n"
          "assert validate_native_blast_database_population_associations([], search={'search_key': key}, "
          'prepared_inputs=prepared, source_records=[], database_profile=None) == []\n'
          'try:\n'
          "    validate_native_blast_database_population_associations([], search={'search_key': key}, "
          "prepared_inputs=prepared, source_records=[], database_profile={'x': 1})\n"
          'except ValueError as error:\n'
          "    assert str(error) == 'blast_database_population_saved_relation_conflict'\n"
          'else:\n'
          "    raise AssertionError('a profile the metadata never gave must be refused')",
 'runs': 'python',
 'seen_in': (('readers/sequence_homology_evidence_native_blast_database_population_metadata.py',
              'the form, the keeping of records, the selected database, the join, the reasons and the saved '
              'check; the plainest copy, its imports bound to the sequence homology readers'),
             ('readers/gene_context_evidence_native_blast_database_population_metadata.py',
              'the same code line for line; only its four imports name the gene context readers (located '
              'form, decoder, search status)'),
             ('readers/evolutionary_history_evidence_native_blast_database_population_metadata.py',
              'the same code line for line; only its four imports name the evolutionary history readers'),
             ('readers/*_evidence_native_blast_database_metadata.py',
              'registers the form, lowers the two tagged addresses into issues, keeps the records when a '
              'payload is validated and again at preparation, merges the one database profile of a search, '
              'calls the join, and, for an iterated search, drops the statements from a stage that is not '
              'the sequence database (its comment: such a stage never acquires sequence-population semantics '
              'merely because metadata names the same report)'),
             ('readers/*_evidence_native_blast_standard_database_metadata.py',
              "keeps the same records for the standard-database job, calls the join even when the search's "
              'report is unavailable, calls the saved check when it validates a saved set of sheets, and '
              'holds each record to the bytes carried with the saved prepared inputs when it validates '
              'those'),
             ('tools/blast_database_population_associations.py',
              'the closed context every association list must satisfy, and the qualification that turns the '
              'reasons into one status'),
             ('calculations/*_evidence_blast_sequence_database.py',
              'the sheet of a search keeps database_population_associations as its own field and checks them '
              'with the same closed context check'),
             ('readers/*_evidence_blast_iteration_inputs.py',
              'the sheet of an iterated search keeps the associations of each search the same way'),
             ('grading/*_evidence_blast_database_grader.py',
              'qualifies the context; an available relation lets the literal operand stand for the database, '
              'an unresolved one adds its reasons to those that keep the profile from adjusting; the saved '
              'relation is rechecked by qualifying again')),
 'leads_to': (('tools/lessons/blast_database_population_associations/qualify_blast_database_population_context/does_the_database_stand_for_the_population.py',
               'How the joined associations are checked again against the search, the selected database and '
               'the census, and given one status each: available, unavailable when only facts are missing, '
               'incompatible when any conflict.'),
              ('readers/lessons/sequence_homology_evidence_native_blast_database_metadata/prepare_native_blast_database_inputs/supplied_facts_about_a_search_enter_through_a_table_of_kinds_and_a_closed_shape_are_lowered_to_captured_bytes_and_each_keeps_a_status.py',
               'How the two tagged addresses are lowered to the captured bytes they name, the step before '
               'this join, and the table of kinds in which this form is the population variant of the '
               'sequence kind.'),
              ('readers/lessons/sequence_homology_evidence_native_blast_standard_database_metadata/validate_standard_blast_database_prepared_inputs/a_saved_record_is_accepted_only_when_every_row_in_it_is_shown_to_come_from_the_originals_it_also_holds_with_nothing_read_and_nothing_rebuilt.py',
               'The other route, for the saved prepared inputs of one prepared database: each saved row held '
               'to the originals the record carries, with nothing read and nothing rebuilt, the population '
               "payload's retained source records among them."),
              ('grading/lessons/sequence_homology_evidence_blast_database_grader/calculate_database_probabilities/function_weights_summed_over_sequences_from_a_kept_sheet_not_the_value_of_a_claim.py',
               'What the tie is for: function weights corrected for how common each function is in the '
               "searched database's census, and the check that a population sheet's kept relation still "
               'equals what it gives recalculated.'))}
