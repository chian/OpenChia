LESSON = {'topic': 'A form that crosses between steps is closed and is checked on a plain finite copy; what its many '
          'copies adjust: optional parts, how strict the copy is, exact numbers, what comes back, the '
          'refusal, and checking a schema once by its content',
 'use_when': 'writing the form of anything one Episode hands another, a model fills, a program is given or a '
             'file keeps, and the check that admits it: where a missing, misspelt or surplus field, a flag '
             'standing in for a count, a float where a count belongs, NaN, or a container JSON cannot keep '
             'must be refused at the door rather than found later; deciding whether the check returns a '
             'normalised copy, exactly what it was given, or nothing; caching the check of a schema that is '
             'built again and again',
 'files': ('task.py',
           'messages/read_from_parent.py',
           'messages/read_from_child.py',
           'messages/final_to_parent.py'),
 'says': 'The point: a form that crosses between steps or Episodes is a closed object. It names every field, '
         'requires every one, allows no other, and a value that may be absent is written as null, never left '
         "out, so a record cannot be half filled without it showing and 'nothing here' is said, not implied "
         'by silence. It is checked on a plain finite JSON copy (str, int, bool, None, finite float, list, '
         'dict with string keys), the copy is what goes on, and anything else is refused whole with a stable '
         'code the caller can hand back, never repaired. Its shape is the contract; what the values mean '
         '(this key names a row there, these counts add up, this reference exists) is checked after it by '
         "the part that owns that relationship, as the data-service module's docstring says and as every "
         'validator of this family does after its shape check.\n'
         '\n'
         'How it is built, the same in every copy. One builder makes every object: obj (execution, '
         'evidence-axis and native fluorescence contracts), _object (BLAST and MinHash contracts), or the '
         'same thing written out as a literal (the data-service shapes): properties, required = all of them, '
         'additionalProperties false. Beside it a list builder (array, rows) and, in the axis contracts, '
         'texts (distinct texts, each with a non-space character); nullable(schema) is anyOf the schema or '
         'null, or a type list with null. Records are built from small shared pieces (TEXT, SHA, COUNT, '
         'FILE_SCHEMA) so one record has one shape wherever it appears. The builders differ in nothing that '
         'changes what they make.\n'
         '\n'
         'What was adjusted, and when a designer wants it.\n'
         '1. An optional or open part, made on purpose. A part put into properties after obj built the '
         "object stays out of required: the axis entry's valid_range and scoring_rubric, the fluorescence "
         "domain's scaling; the record may omit it, and when it carries it the part is itself closed (the "
         'hand check of the domain adds scaling to its key set only when present, in '
         "fluorescence_event_contracts' _domain). The native fluorescence job instead rebuilds its required "
         "list after adding preparations and report_inputs, so those stay required. The execution contracts' "
         "obj takes an optional required list in place of all the fields (none of that file's forms passes "
         'one); their launch_instructions is put into properties after the build and so is optional, and is '
         'checked only when present. Their assignment, scope, parameters, constraints and service request '
         'are plain open objects, with the comment that the actual service replaces the request envelope '
         'with its closed request schema before execution is commissioned. A slot for something not built '
         'yet is stated as a list that must be empty (native_reports, maxItems 0) and a non-empty one is '
         'refused by name (fluorescence_native_report_import_unimplemented). In the data-service shapes '
         'every object but one is fully required: DataQuery, the request a model writes, requires only '
         'version, collection, mode and filters, while EffectiveQuery, the request as kept, requires every '
         'field. Want this where what a model asks may leave settings to defaults but the record of what was '
         'done must say each one.\n'
         '2. How strict the copy is. A strict copy tests the exact type and refuses a tuple, a set, bytes, a '
         'subclass of dict or list, a non-string key, NaN or infinity: _finite_copy (data service; also '
         'refuses a cycle or a structure deep enough to overflow, as bvbrc_non_json_value), finite_json_copy '
         '(BLAST; a cycle there raises RecursionError), _finite_json (MinHash; a walk that checks and copies '
         'nothing, the copy being taken after it; cycle and overflow refused with its code). The '
         'fluorescence hand checks refuse a tuple or another mapping the same way, by type(value) is list or '
         'dict. A normalising copy turns any mapping into a dict and a tuple into a list and sorts the keys: '
         'checked in the execution contracts (plain, then canonical JSON and back) and _detach in the axis '
         'contracts; NaN is refused, a cycle raises RecursionError. plain in the communication modules only '
         'rebuilds the containers and changes no value (keys stay in their order); it checks nothing, and '
         'finiteness is checked there separately before a report is admitted. What it hands back is a fresh '
         'tree of containers, so a later change to what the caller holds does not reach what was checked and '
         'kept. Either way what is validated is what JSON keeps, so a value cannot pass as one thing and be '
         'hashed or saved as another: the BLAST digest is made from the copy, and the BLAST driver takes a '
         'plan and a manifest through the same copy when it reads them back from disk. Choose the strict '
         "copy where the type a value arrived in is itself a fact to keep (a data service's native records, "
         'a selector kept with its raw types, a job a program will be run from); the normalising one where '
         'only the content matters and a caller may fairly hold it as tuples or read-only mappings.\n'
         '3. Exact numbers. The default Draft 2020-12 checker refuses a bool as integer or number but '
         "accepts 2.0 as an integer: in checked, the axis contracts and the BLAST _schema, {'n': 2.0} passes "
         'an integer field and comes back as 2.0. The data-service module redefines the type checker '
         '(integer is type int, number is int or float, boolean is bool), and its docstring says native '
         'integers must never be integral floats or booleans. The hand checks of MinHash and fluorescence '
         'use type(value) is int, and finite(value) in the fluorescence event contracts is true only for an '
         'int or a finite float, never for True or False, because Python counts a bool as an int. Where an '
         'integer is a count or an index that must be exact, redefine the checker or check the type by hand; '
         'where a value may be any real number, use finite and add a range where it is a fraction. The axis '
         'contracts add their own bool and finiteness checks on range bounds and scores, which matters when '
         'validate_scoring_rubric is called on a value that was not copied first.\n'
         '4. Schema applied, or schema stated and checked by hand. The data-service, execution, axis and '
         'BLAST contracts apply the schema with jsonschema. The MinHash selector and the native fluorescence '
         'job state a schema (minhash_result_selector_schema, JOB_SCHEMA) that no validator applies; the '
         'validator checks the same rules in Python, exact key sets (_fields; closed(value, '
         "JOB_SCHEMA['properties']), so the schema's property list is the key set) and exact types. The "
         'fluorescence event contracts have only the hand checks. A stated schema is the shape as a model or '
         'a harness reads it; where code alone builds the value, the hand checks do the refusing.\n'
         '5. What comes back. The data-service validate, finite_json_copy, checked and the axis validators '
         'return the checked copy, so the caller cannot change the validated value through what it holds. '
         'validate_minhash_result_selector returns a deep copy of exactly what it was given: no key added, '
         'no list sorted, deduplicated or coalesced, no type converted, as its docstring says (retain all '
         'original list occurrences and raw types); a duplicate record stays a duplicate and an integer sent '
         'as a float is refused, never repaired. It checks no source, so a well-formed selector may still '
         "name evidence that does not exist: authenticating that is the host's. The native fluorescence "
         'validators return a deep copy after writing the value as JSON (which refuses NaN); the '
         'fluorescence event validators return nothing and only refuse. Keep exactly what was given where '
         'repeats and raw types are themselves evidence that is checked later.\n'
         "6. The refusal. The data service raises 'bvbrc_schema_invalid:<form name>:<path of the first "
         "failing place>' (and bvbrc_unknown_schema); the BLAST _schema "
         "'native_blast_schema:<path>:<keyword>'; checked one code the caller chooses however the value was "
         'wrong (a value JSON cannot hold carries its error as the cause; a schema failure carries no '
         'detail, since the schema is applied by is_valid); the axis contracts one code for the shape and '
         'one for each relationship, while a value that is not finite JSON is refused before that by the '
         "copy's own ValueError, not by an axis code (the native fluorescence validators' last JSON writing "
         "likewise raises the JSON library's own error); MinHash one code; the fluorescence contracts a code "
         'from a closed set, one per kind of record; the communication modules a ReportBoundaryError with a '
         'code and the field. A short form needs one code; a long one is easier to put right when the code '
         'names the place.\n'
         '7. The schema itself, checked once per content. check_tool_schema asks the JSON Schema library '
         'whether an input schema is a valid Draft 2020-12 schema and nothing else. The schema is first '
         'written as canonical text and that text is the key of the memory: the same content shares one '
         'check however its keys were ordered, and a changed nested value is a new key. Only success is '
         'remembered, so a bad schema raises its own SchemaError every time. Key by content, not by the '
         'object, because a dict can be edited in place and an identity key would go on vouching for a '
         'changed schema. Cache only a pure fact about content: the catalog, the resource an entry belongs '
         'to, its route, its instructions and the actual arguments are checked by their consumers on every '
         "use, and the catalog builder checks an entry's name, description, resource and instructions itself "
         'beside the call. validate_closed_schema in the communication modules caches the verdict on a '
         'parent-chosen form by its content too, success only, but its key is the JSON text with the keys in '
         'the order given, not sorted, so the same form written in another key order is checked again; only '
         'exact finite JSON content is cached, and anything else, or anything whose cached check fails, is '
         'compiled afresh so its error is its own. The data-service module keeps one compiled validator per '
         'form name.\n'
         '\n'
         'Fixed numbers. The caches (512 schemas in check_tool_schema, 128 forms in validate_closed_schema, '
         'one validator per name of the finite table of data-service shapes) only save work: an evicted '
         'entry is checked again. The data-service page limit of 25000 rows (DataQuery, EffectiveQuery, '
         'PageSelector) bounds how large one request may be, not which rows or offset an Episode asks for. A '
         'text of at least one character (no control characters in native fluorescence), a digest of 64 hex '
         'characters, a count from 0, line numbers from 1 and byte and record ordinals from 0, a page size '
         'of at least 1, distinct texts in a list, the MinHash source pattern of 24 to 64 hex characters: '
         'facts of the form. None takes a decision from an Episode that knows its situation. In the axis '
         'contracts `format: reference` is a label: the validator is built without a format checker, and a '
         'good reference is checked by the function handed to the judgment validator (resolve_witness, in '
         'the sequence homology copy).',
 'shows': 'from function_library.forms.bvbrc_data_schema import validate\n'
          'from function_library.forms.evolutionary_history_evidence_execution_contracts import obj, '
          'checked\n'
          'from function_library.forms.fluorescence_event_contracts import finite\n'
          "page = {'offset': 0, 'limit': 10}\n"
          "kept = validate('PageSelector', page)\n"
          'print(kept == page, kept is page)\n'
          "for bad in ({'offset': 0}, {'offset': 0, 'limit': 10, 'x': 1}, {'offset': 0, 'limit': 10.0},\n"
          "            {'offset': False, 'limit': 10}, {'offset': 0, 'limit': float('nan')}, {'offset': 0, "
          "'limit': (10,)}):\n"
          '    try:\n'
          "        validate('PageSelector', bad)\n"
          '    except ValueError as error:\n'
          '        print(error)\n'
          "form = obj({'offset': {'type': 'integer', 'minimum': 0}, 'limit': {'type': 'integer', 'minimum': "
          '1}})\n'
          "print(form['required'], form['additionalProperties'])\n"
          "print(checked({'offset': 0, 'limit': 10.0}, form, 'page_invalid'))\n"
          "print(finite(3), finite(True), finite(float('inf')))\n",
 'runs': 'python',
 'seen_in': (('forms/bvbrc_data_schema.py',
              'the strictest member: closed literal shapes (DataQuery the one partly required), '
              '_finite_copy, the redefined type checker, a refusal naming form and place, one compiled '
              'validator per name; validate is called both on what a part receives and on what it returns'),
             ('forms/bvbrc_minhash_contracts.py',
              '_object and _finite_json; validate_minhash_result_selector checks by hand, refuses rather '
              'than repairs, and returns exactly what it was given; the empty object {} is a selector of its '
              'own, the one that chooses nothing; _selector is shared with '
              'validate_minhash_publication_inputs, which refuses the empty selector'),
             ('forms/evolutionary_history_evidence_execution_contracts.py',
              'obj with an optional required list, open assignment and scope objects, and checked: a '
              'normalised copy and one caller-chosen code'),
             ('forms/*_evidence_execution_contracts.py',
              'the same code; only where plain is imported from differs'),
             ('forms/native_protein_structure_contracts.py',
              "builds its closed forms with the execution contracts' obj"),
             ('records/local_file_capture_results.py',
              "builds the form of a captured local file with the execution contracts' obj, and makes a "
              'closed object nullable by adding null to its type'),
             ('forms/experimental_activity_evidence_evidence_axis_contracts.py',
              'obj, rows, texts; valid_range and scoring_rubric added after the build and so optional; '
              '_detach; extra bool and finiteness checks on numbers'),
             ('forms/sequence_homology_evidence_evidence_axis_contracts.py',
              'the same builders; there they also build the judgment form'),
             ('forms/fluorescence_event_contracts.py',
              "finite, used on a gate's bound, a native report's value and every result cell; hand checks "
              'with exact key sets; validators that return nothing'),
             ('forms/native_fluorescence_contracts.py',
              'obj, array, nullable; JOB_SCHEMA stated and its property lists used as the key sets of the '
              'hand checks; scaling added after the build; native_reports kept empty and refused by name, '
              "while parameters' native_comparison_requests, built first as a list that must be empty, is "
              'then replaced by a list of distinct texts; report_inputs an anyOf of closed objects tied to '
              'their kind by a constant'),
             ('jobs/fluorescence_execution_common.py',
              'closed(value, keys) and canonical, the exact key-set check and the JSON writing the native '
              'fluorescence validators use'),
             ('forms/native_blast_contracts.py',
              '_object, finite_json_copy (strict, copied by a JSON round trip), native_blast_digest made '
              'from that copy, and _schema naming path and keyword'),
             ('tools/native_blast_driver.py',
              'takes every plan and manifest through finite_json_copy, also when read back from disk'),
             ('acquisition/native_blast_acquisition.py',
              'the plan, bundle and capture checks take their inputs through finite_json_copy'),
             ('readers/blast_pairwise_result_views.py',
              'the reader of a report takes the selector it is given through finite_json_copy'),
             ('forms/sequence_homology_evidence_communication.py',
              'plain, which only rebuilds containers; _finite checked separately; validate_closed_schema '
              'caching the verdict on a form by its content'),
             ('forms/*_evidence_communication.py', 'the same plain and the same schema cache'),
             ('records/structural_homology_evidence_domain.py',
              'the same plain, imported by the structural execution contracts'),
             ('model_exchange/sequence_homology_evidence_action_transport.py',
              'imports plain from the sequence homology copy'),
             ('literature/evolutionary_history_evidence_literature_*_storage.py',
              "the storage of each kind of experiment's cells imports plain from the evolutionary history "
              'copy'),
             ('forms/tool_schema_validation.py',
              "check_tool_schema: a schema's own validity checked once per canonical content, only success "
              'remembered'),
             ('tools/tool_catalog.py',
              "calls check_tool_schema for each entry's input schema and checks the entry's other fields "
              'itself, beside it'),
             ('readers/bvbrc_data_readers.py',
              'validates the prepared query before reading and the result it returns; the relationships '
              'between query and response are checked here, after the shape'),
             ('readers/bvbrc_data_feature_sequences.py',
              'validates the page it is given and the sheet it returns; the join of features to sequences is '
              'checked here'),
             ('readers/bvbrc_data_molecular.py',
              'validates the page and supplied metadata records it is given and the molecular sheet it '
              'returns'),
             ('records/bvbrc_data_publication.py',
              'validates the inputs it is given and the grading it keeps'),
             ('acquisition/api_bvbrc.py', 'validates the prepared query again just before sending'),
             ('calculations/bvbrc_data_calculators.py',
              'each calculator returns its components through validate, so a saved number is always in its '
              'closed form')),
 'leads_to': (('forms/lessons/bvbrc_data_schema/schema/the_shapes_of_a_fetched_result_layered_from_request_to_what_a_receiver_is_handed.py',
               'the shapes the data-service check runs against and how they build on each other'),
              ('forms/lessons/protein_conservation_result_contracts/conservation_fact_sources/a_kind_of_recorded_fact_is_registered_by_its_source_and_the_ways_sources_register_differ.py',
               'how a closed form a child reports in is registered by the source that makes it, and why a '
               "parent's field asking for it must carry exactly that schema"),
              ('forms/lessons/sequence_homology_evidence_communication/validate_form/a_report_is_admitted_by_a_closed_grammar_and_refused_with_a_code_and_the_place.py',
               "the grammar of a form a parent chooses for a child's report: closed, and every string says "
               'what it is'),
              ('forms/lessons/bvbrc_minhash_contracts/minhash_result_selector_schema/a_model_fills_a_closed_selector_and_code_fills_the_rest.py',
               'a stated schema whose conditions tie each field to the choice made'),
              ('forms/lessons/evolutionary_history_evidence_execution_contracts/canonical/one_canonical_text_names_a_value_binds_a_record_to_what_it_came_from_and_equality_is_exact_about_types.py',
               'the digest made from the plain copy, the BLAST digest among them'),
              ('forms/lessons/native_hmmer_contracts/validate_native_hmmer_job/a_job_for_an_outside_program_is_closed_on_every_side_and_its_files_follow_a_table_by_program_and_mode.py',
               'a job validator whose first step is the strict copy'),
              ('forms/lessons/native_fluorescence_contracts/validate_fluorescence_job/a_bundle_of_declarations_is_checked_as_a_linked_graph_before_any_data_is_read.py',
               'what a validator checks after the shape: keys that must exist elsewhere, no loops, the same '
               'file twice'),
              ('forms/lessons/evolutionary_history_evidence_protein_structure_contracts/NumberCell/a_value_carries_whether_it_is_there_why_not_its_unit_and_where_it_came_from.py',
               'what is checked once a selector kept exactly as given is accepted'),
              ('forms/lessons/fluorescence_event_contracts/validate_event_input_request/one_module_holds_the_check_of_every_record_a_family_of_forms_passes_and_each_form_adds_only_its_own.py',
               'a refusal of a malformed form kept apart from a report of bad data'),
              ('forms/lessons/forms_boundary_validation/parse_json_value/a_model_answer_becomes_data_only_if_it_means_one_thing_and_is_otherwise_refused_with_its_kind_of_fault.py',
               'how a failed check of an answer against a schema is reported back'))}
