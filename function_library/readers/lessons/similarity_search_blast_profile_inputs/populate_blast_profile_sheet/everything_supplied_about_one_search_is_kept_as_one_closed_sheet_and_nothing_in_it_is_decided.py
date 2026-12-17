LESSON = {'topic': 'Everything supplied about one search is kept as one closed sheet, checked part by part and key by '
          'key: what is absent stays absent, disagreements stay in the sheet for a later step, and nothing '
          'is decided in it; the plain sheet of a search against profile models, and the variation for a '
          'search that repeats in rounds',
 'use_when': 'keeping what is known about one run of an outside search program (its parsed report, where the '
             'report came from, the query, the database or models it ran against, and facts supplied by '
             'other sources) as one saved record that later code calculates from without opening any file '
             'again, where facts come from several sources that may leave gaps or disagree, and where a '
             'search that repeats in rounds (checkpoints, included members, convergence) must keep each '
             "round's facts apart so that the later calculation can say which round a fact is about",
 'files': ('task.py',),
 'says': 'The point. A sheet-filling function takes the parts that other code has already gathered about a '
         'search and returns them as one closed record, or raises ValueError. It copies and checks; it never '
         'fills a gap, never chooses between two sources, never joins one part to another and never '
         "calculates. Both sheets say so in their own words: the profile sheet 'does not establish "
         "scientific joins or calculate a score' and keeps conflicts 'for the separate calculator'; the "
         "iteration sheet 'does not decode membership/convergence formats, qualify scientific relations, "
         "select a round, or calculate evidence' and preserves conflicting associations 'for calculation'. "
         'The sheet is a faithful copy of what was supplied; judging what the parts mean together is the '
         "next step's, which reads the saved sheet.\n"
         '\n'
         'How both sheets are built.\n'
         '1. The whole value is copied first, and only finite JSON passes (text, booleans, integers, finite '
         'floats, lists, dictionaries with text keys, None); a tuple, a set, a NaN or an infinity is '
         "refused. The sheet that comes back shares nothing with the caller's objects, so it cannot change "
         "after it was checked, and it can be saved and read back as it is. The profile sheet's check says "
         'it is written to check a saved sheet as well as newly supplied inputs.\n'
         '2. Every form the sheet defines is closed: a dictionary must have exactly its expected keys, none '
         'missing and none extra, and types are exact (a boolean is not an integer, a number is not text). '
         "What is closed is also small: closed word lists for programs, roles, stages ('sequence_database', "
         "'domain_database' or None), database preparations ('sequence_database', 'rps', 'delta', "
         "'unknown'), query axes, and in the profile sheet the four relations between models "
         "('identical_model', 'same_family', 'same_superfamily', 'overlapping_training_set'), each carrying "
         'the provenance of whoever said so.\n'
         '3. A value that is not known is None and stays None: the query binding, a stage, a biological '
         "round, a database identity, a model's number of columns, its two bit thresholds. The profile "
         'module gives the reason: a missing query binding, model length, threshold, stage or database is '
         'not a measured zero, and a threshold is an optional measurement of the same model in the same '
         'release, never a default. A value that is given must make sense: a length or a round at least 1, '
         'an ordinal at least 0, a selected interval of two integers, the first below the second and the '
         "second not past the operand's length, a digest of 64 lowercase hexadecimal characters, a pointer "
         "that is empty or starts with '/'.\n"
         "4. What the program wrote is kept as it wrote it. The search's normalized report needs only the "
         "few keys that say what it is (schema 'blast_normalized_result', format 'json2' or 'tabular', "
         'query, search and native objects, a list of hits, a list of issues); its contents are not touched, '
         "and the program's own numbers in it are the measured cells. The profile sheet also keeps the "
         "search's 'program_context', 'reporting' and 'native' as objects without looking inside them; the "
         "iteration sheet, which checks the whole collection, closes each search's program context and "
         "reporting fields. A model's 'native_record' is open on purpose and keeps every field the model "
         "came with, unknown fields included; 'target_context' is kept as an object. The profile module adds "
         'that a model representative is not a biological reference sequence nor a population of training '
         'sequences, and the sheet treats it as neither.\n'
         '5. What is refused: a malformed part and a repeated key. The first violation raises and the rest '
         'are not listed. What is NOT refused is a disagreement of the science or a reference that does not '
         "resolve: neither sheet checks that a binding's model key is among the model records, that a "
         'function or relation names a model that is there, that a key in a list names a search of the '
         "collection, or that a checkpoint names a retained matrix. Those are the calculator's to qualify "
         'from the saved sheet. The archive sheet (readers/blast_vdb_inputs.py) is the sibling that does '
         'check the references between its parts.\n'
         "6. A part that another module owns is checked by that module's check, not by a second copy of its "
         'rules: the iteration sheet runs the profile-matrix sheet check of the matrix reader on every '
         "retained matrix sheet and re-raises a failure as 'blast_iteration_input_fields_invalid' with the "
         "sheet's position and the inner code, and checks population associations with the "
         'population-context check of the tools folder; the rows of sequence and profile metadata it holds '
         'are checked only as lists of objects, since, as its docstring says, their inner syntax belongs to '
         'the module that delivers them. The model records of a search are checked field by field in the '
         'profile sheet.\n'
         '\n'
         'The variation: the iteration sheet (populate_blast_iteration_sheet in '
         'readers/*_evidence_blast_iteration_inputs.py). The profile sheet holds one search, its one report '
         'source, its one search binding, its query binding and the model parts of that search. The '
         'iteration sheet holds a whole invocation of an iterated profile search: the collection of every '
         'search it wrote and ten lists of supplied facts, most keyed by search and the matrix sheets and '
         'checkpoint bindings by matrix (report sources, query bindings, search bindings, retained '
         'profile-matrix sheets, checkpoint bindings, sequence metadata, profile metadata, comparison pairs, '
         'inclusion records, convergence records). What was adjusted, and what each adjustment is for:\n'
         '- It accepts only an iterated search: program psiblast (query a sequence, an alignment or a '
         'matrix) or deltablast (query a sequence), mode a database search, reference sequences; anything '
         "else is 'blast_iteration_program_or_mode_unsupported'.\n"
         '- Rounds are kept apart and none is chosen: a search binding and a checkpoint binding carry a '
         'biological round (at least 1, or None); a checkpoint says whether its matrix is the input, the '
         'state after a search or the output; a comparison pair names an earlier and a later search and '
         'whether identity rests on a full-sequence digest or a profile model identifier; an inclusion '
         'record says whether the query was included, excluded or unknown and whether its member list is '
         'complete. Comparison keys are unique, and record keys are unique across inclusion and convergence '
         'records together.\n'
         '- Every inclusion and convergence record carries its evidence: either a supplied source record (no '
         'extractor) or the output of a named extractor (module, function, version), with the original '
         'record kept whole beside its source and pointer. The one convergence fact the program states '
         "itself, the line 'Search has CONVERGED!', reaches the sheet only as the extractor's record "
         "('native_converged' true, origin 'native_extractor_output'); the metadata reader refuses a "
         "supplied payload that claims that origin or names an extractor ('extractor_not_registered'), so "
         "only the extractor's own output carries it. A report without the line gives no record, never a "
         'record saying false.\n'
         "- The sheet has three forms, named by its schema word: plain ('blast_iteration_sheet', one "
         "optional target context for the invocation), per search ('blast_iteration_sheet_target_context', "
         "given 'target_contexts', and then the single one must be empty), and population "
         "('blast_iteration_sheet_population', given 'database_population_associations', which are attached "
         'to the one sequence-metadata row of each search key). The population form is the one place the '
         'sheet checks a reference: a search key given twice or matching no row or several rows is refused, '
         "and a report source may carry an extra 'source_ref' only when its search has such a row and none "
         'of its bindings is at the domain stage.\n'
         '- Most of its errors carry the JSON pointer of the failing part as their second argument '
         '(ValueError(code, path)); the records module that checks a collection against this sheet reads '
         "that pointer to say where, and says '/collection' for an error without one. A few carry only a "
         "code: an unsupported program, a repeated key, a value that is not finite JSON. The profile sheet's "
         'errors carry only a code.\n'
         "- A report source's archive member ordinal and member digest must be both given or both absent "
         'here; the profile sheet does not pair them.\n'
         'A designer wants the iteration form when the search carries something from round to round (a '
         'matrix rebuilt each round, checkpoints, membership, convergence) and the later calculation must '
         'say which round or membership a fact is about. A single search against one database or one library '
         'of models needs only the plain per-search sheet: the profile sheet for models, the '
         'sequence-database sheet for sequences.\n'
         '\n'
         'What the caller does before the sheet, which is why the sheet can be strict. The metadata reader '
         'of each kind of evidence picks the sheet by program and stage: rpsblast and rpstblastn give a '
         'profile sheet for every search; deltablast gives one only for a search whose bound stage is '
         "'domain_database'; psiblast and deltablast give one iteration sheet for the whole invocation. A "
         "stage supplied and a stage derived from the captured job are both kept in the iteration sheet's "
         "bindings when they disagree, with a 'supplied_derived_stage_conflict' issue, while a per-search "
         "sheet gets that search's single binding or, when there are several, an empty one (stage None), so "
         'no stage is guessed. A stage is derived from the captured job only for psiblast, rpsblast and '
         "rpstblastn, and only when the report's program and version, the database it names, that database's "
         "manifest and the job's one database all agree; deltablast gets none, so its domain search reaches "
         "a profile sheet only when that stage was supplied, which is what the profile module's first line "
         "means by 'explicitly bound DELTA domain searches'. A deltablast search left with an empty binding "
         'gets no per-search sheet and is still in the iteration sheet; an rpsblast or rpstblastn search so '
         'left still gets its profile sheet, with stage None. Keys are made unique by where they came from: '
         "a model key becomes 'profile-' and a hash of the payload's key, the model's database and "
         'identifier and the old key; a key that names no model of its payload becomes '
         "'unresolved-profile-...' so the gap shows in the sheet; a record or comparison key of the "
         "iteration payloads becomes 'metadata-' and a hash of the payload's key, the row's pointer and the "
         'old key. Model records that disagree under one key are dropped with the profile bindings that name '
         'them (function bindings and relations that name them stay), and recorded as an issue; equal '
         'repeats of a model or a profile binding from several payloads are kept once. So a repeated key '
         'reaching the sheet is a mistake of the caller, and the sheet refuses it; the disagreement of '
         'sources is reported where it was found, as data, and the sheet keeps what was handed to it. '
         'Unresolved addresses in the supplied payloads are recorded as issues and the rows stay, and rows '
         'about a search not in the collection are kept, so the calculator can say exactly what they were '
         'about. The same iteration check, called with every list empty, is how the records module checks '
         'that a collection is acceptable before it reads anything.\n'
         '\n'
         'The copies for each kind of evidence. The three iteration modules (sequence homology, gene '
         'context, evolutionary history) are the same code except one import line: each imports its own '
         "kind's copy of the profile-matrix calculators, which are themselves byte for byte the same and "
         'take their sheet check from the one matrix reader all three share. The three profile modules are '
         'the same code; the similarity search copy (this one, which the sequence homology metadata reader '
         'binds) only adds to its docstring that a profile calculator qualifies the joins and calculates '
         "numbers from the saved sheet. Each kind's metadata reader and records module bind their own kind's "
         "copy, and each kind's records module names itself as the extractor in the convergence records it "
         "makes, because an Episode's bindings are its own: when one is tuned, nothing bound elsewhere "
         "changes with it. No schema word names a kind, so a sheet made by one copy passes another copy's "
         "check unchanged; to make the sheet for another kind, copy the module and bind it from that kind's "
         'reader.\n'
         '\n'
         "Fixed numbers: none that decide anything. 'At least 1', 'at least 0', 'start below end', the "
         "64-character digest and the closed word lists are what the record's form means; no threshold, "
         'round or default is given a value here.',
 'shows': 'from function_library.readers.similarity_search_blast_profile_inputs import '
          'populate_blast_profile_sheet\n'
          'from function_library.readers.sequence_homology_evidence_blast_iteration_inputs import '
          'populate_blast_iteration_sheet\n'
          "key = {'artifact_key': 'report-1', 'member_ordinal': None, 'report_index': 0, 'search_pointer': "
          "'/BlastOutput2/0/report/results/search'}\n"
          "search = {'search_key': key, 'program_context': {}, 'stage': None, 'iteration': None,\n"
          "          'normalized': {'schema': 'blast_normalized_result', 'format': 'json2', 'query': {}, "
          "'search': {}, 'native': {}, 'hits': [], 'issues': []},\n"
          "          'row_map': [], 'operand_binding': None, 'reporting': {}, 'native': {}, 'issues': []}\n"
          "source = {'artifact_key': 'report-1', 'artifact_ref': 'reports/report-1.json', 'member_ordinal': "
          "None, 'member_sha256': None}\n"
          "binding = {'search_key': key, 'stage': 'domain_database', 'biological_round': None, "
          "'database_identity': None, 'input_pssm_key': None, 'provenance': None}\n"
          "model = {'profile_key': 'm1', 'database_identity': {'namespace': 'db', 'value': 'domains', "
          "'version': None, 'release': None, 'scope': None, 'preparation_type': 'rps', 'source': "
          "{'source_ref': 'meta', 'pointer': '/db'}},\n"
          "         'model_identifier': {'namespace': 'models', 'value': 'model-1', 'version': None}, "
          "'pssm_key': None, 'num_columns': None,\n"
          "         'master_sequence_ref': None, 'specific_bits_threshold': None, "
          "'reporting_bits_threshold': 25.5,\n"
          "         'source': {'source_ref': 'meta', 'pointer': '/models/0'}, 'native_record': {'anything': "
          '[1, 2]}}\n'
          '# a hit bound to a model nobody supplied: kept, for the calculator to find\n'
          "hit = {'search_key': key, 'hit_ordinal': 0, 'description_ordinal': 0, 'profile_key': "
          "'unresolved-profile-x',\n"
          "       'native_description': {'id': None, 'accession': None, 'title': None, 'taxid': None}, "
          "'provenance': {'source_ref': 'meta', 'pointer': '/bindings/0'}}\n"
          'args = dict(report_source=source, search_binding=binding, query_binding=None, '
          'function_bindings=[], model_relations=[])\n'
          'sheet = populate_blast_profile_sheet(search, profile_records=[model], profile_bindings=[hit], '
          '**args)\n'
          "print(sheet['query_binding'], sheet['profile_records'][0]['num_columns'], "
          "sheet['profile_bindings'][0]['profile_key'])\n"
          "model['num_columns'] = 7\n"
          "print(sheet['profile_records'][0]['num_columns'])\n"
          'for records, hits in (([dict(model, num_columns=0)], []), ([dict(model, extra=1)], []), ([model], '
          '[hit, hit])):\n'
          '    try:\n'
          '        populate_blast_profile_sheet(search, profile_records=records, profile_bindings=hits, '
          '**args)\n'
          '    except ValueError as error:\n'
          '        print(error.args)\n'
          "invocation = {'execution_program': 'psiblast', 'scientific_mode': 'database', 'resource_kind': "
          "'local', 'query_kind': 'sequence',\n"
          "              'reference_kind': 'sequence', 'request': {}, 'effective_options': {}, 'operands': "
          '[],\n'
          "              'completion': {'native_returncode': 0, 'producer_complete': True}}\n"
          "collection = {'schema': 'blast_report_collection', 'invocation': invocation, 'artifacts': [], "
          "'searches': [], 'issues': []}\n"
          "lists = {name: [] for name in ('report_sources', 'query_bindings', 'search_bindings', "
          "'pssm_sheets', 'checkpoint_bindings',\n"
          "         'sequence_metadata', 'profile_metadata', 'comparison_pairs', 'inclusion_records', "
          "'convergence_records')}\n"
          "round_two = dict(binding, stage='sequence_database', biological_round=2)\n"
          'print(populate_blast_iteration_sheet(collection, **dict(lists, '
          "search_bindings=[round_two]))['search_bindings'][0]['biological_round'])\n"
          'for wrong_collection, wrong_lists in ((collection, dict(lists, search_bindings=[dict(round_two, '
          'biological_round=0)])),\n'
          "        (dict(collection, invocation=dict(invocation, execution_program='blastp')), lists)):\n"
          '    try:\n'
          '        populate_blast_iteration_sheet(wrong_collection, **wrong_lists)\n'
          '    except ValueError as error:\n'
          '        print(error.args)\n',
 'runs': 'python',
 'seen_in': (('readers/similarity_search_blast_profile_inputs.py',
              'the profile sheet, read here: _validate_sheet is the whole check; the docstring of the module '
              'and of populate_blast_profile_sheet give the reasons (no joins, no score, absent is not zero, '
              'thresholds never defaulted) and name the calculator that reads the saved sheet'),
             ('readers/gene_context_evidence_blast_profile_inputs.py',
              'the same code for gene context evidence; only the docstring line naming the calculator is '
              'absent'),
             ('readers/evolutionary_history_evidence_blast_profile_inputs.py',
              'the same code for evolutionary history evidence; only the docstring line naming the '
              'calculator is absent'),
             ('readers/sequence_homology_evidence_blast_iteration_inputs.py',
              'the variation for a search in rounds: _collection accepts only psiblast or deltablast '
              'database searches, _validate checks the ten lists and the three schema forms, '
              'populate_blast_iteration_sheet attaches population associations to their one '
              'sequence-metadata row; _evidence keeps supplied and extractor evidence apart'),
             ('readers/gene_context_evidence_blast_iteration_inputs.py',
              'the same code; the one line that differs imports the gene context copy of the profile-matrix '
              'calculators for the matrix sheet check'),
             ('readers/evolutionary_history_evidence_blast_iteration_inputs.py',
              'the same code; the one line that differs imports the evolutionary history copy of the '
              'profile-matrix calculators for the matrix sheet check'),
             ('readers/*_evidence_native_blast_database_metadata.py',
              'the caller of both sheets: populate_native_blast_database_sheets picks the sheet by program '
              'and stage, keeps both bindings on a supplied-derived conflict and hands a per-search sheet '
              "one binding or an empty one, rewrites record keys as 'metadata-' hashes; _profile_units and "
              '_namespace_profile make model keys unique and drop disagreeing records; '
              '_validate_iteration_metadata refuses supplied evidence that claims to be extractor output'),
             ('records/*_evidence_blast_native_iteration_records.py',
              '_collection calls the iteration sheet with every list empty to check a collection, and reads '
              'the pointer in the error; extract_blast_tabular7_convergence makes the one convergence record '
              "from the program's printed line"),
             ('calculations/*_evidence_blast_pssm_calculators.py',
              "each kind's copy, byte for byte the same, through which the iteration sheet reaches the "
              'matrix sheet check'),
             ('readers/blast_pssm_master_inputs.py',
              "_validate_sheet, the matrix sheet's own check, which the iteration sheet runs on every "
              'retained matrix sheet rather than repeating its rules'),
             ('tools/blast_database_population_associations.py',
              'validate_blast_database_population_context, the check the iteration sheet runs on population '
              'associations in its population form')),
 'leads_to': (('readers/lessons/sequence_homology_evidence_native_blast_database_metadata/prepare_native_blast_database_inputs/supplied_facts_about_a_search_enter_through_a_table_of_kinds_and_a_closed_shape_are_lowered_to_captured_bytes_and_each_keeps_a_status.py',
               'How the parts that fill these sheets are merged from several payloads, with model keys made '
               'unique and a disagreement dropped on both sides and named rather than chosen by order.'),
              ('records/lessons/sequence_homology_evidence_blast_native_iteration_records/extract_blast_tabular7_convergence/a_yes_line_a_program_prints_once_is_kept_as_its_exact_bytes_and_place_and_is_tied_to_its_query_only_when_the_query_file_and_the_supplied_operand_agree.py',
               'Where the one convergence record the program states itself comes from: the printed line kept '
               'as its exact bytes and place, tied to its query only when the query file and the supplied '
               'operand agree.'),
              ('readers/lessons/blast_vdb_inputs/bind_blast_vdb_metadata/read_records_reach_the_sheet_only_through_stated_links_and_a_closed_check.py',
               'The sibling sheet that does check the references between its parts, refusing the whole sheet '
               'when one does not resolve.'),
              ('calculations/lessons/sequence_homology_evidence_blast_sequence_database/populate_blast_sequence_database_sheet/what_is_kept_of_a_search_lets_it_be_checked_again_the_rows_are_read_again_from_the_kept_bytes_and_a_saved_binding_is_checked_from_its_own_parts.py',
               'The per-search sheet of a sequence-database search, which keeps the native search whole so '
               'its rows are read again from the kept bytes.'))}
