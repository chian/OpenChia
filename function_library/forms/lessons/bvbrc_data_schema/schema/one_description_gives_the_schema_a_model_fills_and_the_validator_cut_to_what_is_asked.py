LESSON = {
    "topic": "Write the shapes of a family of forms once, make from that one description both the schema handed out "
    "and the check that refuses a value, and hand each form out cut to what is asked",
    "use_when": "defining the forms that cross between Episodes and code (a request a model fills, a job for an "
    "outside program with several programs or modes, a result returned to a parent), so that the schema shown to "
    "whoever fills or reads a form and the check of what comes back can never disagree; deciding how to narrow one "
    "big form to the one part, program, mode or agreed combination a caller may fill; deciding how strict a check "
    "of plain JSON should be about integers, unbounded numbers, patterns and extra keys",
    "files": ("task.py", "goal.py", "messages/msg_to_child.py", "messages/final_to_parent.py",
              "messages/read_from_child.py"),
    "says": (
        "Write every shape of a family of forms once, in one description, and make two things from it: the JSON "
        "schema handed to whoever fills or reads a form, and the check that refuses a value that does not fit. "
        "Hand each form out cut to what is asked: only the definitions that form reaches, or narrowed to the one "
        "program and mode, or to the combinations an Episode was commissioned to run. A field exists only where it "
        "means something. Then the form a model is shown and the check its answer must pass cannot disagree, "
        "and a change made in the one place reaches both.\n\n"
        "What every member of this family does. Each shape is a closed object: every property is listed and "
        "required, and no other is allowed. A value that may be absent is typed 'X or null' and written as null; a "
        "missing key is never a way of saying nothing. The exceptions are few and named: a job's environment is "
        "a map whose variable names are free (within a name rule); the HMMER job's grading_parameters may be any "
        "object; and the BV-BRC request a caller writes (DataQuery) leaves fields, sort, offset, limit and facet "
        "optional, while the effective query made from it (EffectiveQuery) has every one required, with the "
        "defaults that were filled in recorded beside it. A fixed word is an enum or a const, and each form that stands on its "
        "own (a request, a job, a sheet, a page) carries its name as a constant version or schema field, so which "
        "form a value is can be read from the value. The schema holds the "
        "shape only. What must hold between fields (that rows are the requests of the page, that a digest matches "
        "its file, that a role is not given twice) is checked by code after the schema; each member has a lesson on "
        "that check. The value is copied as plain finite JSON before it is checked, and the copy is what comes back. "
        "A schema is handed out as a detached copy, so a caller that edits it changes nothing for the next caller, "
        "with one exception, given below.\n\n"
        "Variation 1: how the one description is written.\n"
        "(a) As a table of named JSON-schema definitions, with the check being a JSON Schema validator over that same "
        "document: bvbrc_data_schema (_DEFINITIONS, schema(name) and validate(name)), "
        "protein_conservation_result_contracts, protein_phylogeny_result_contracts and uniprot_return_contracts. "
        "Shared vocabularies (fields, reasons, issue codes, statuses) are written once as enums and referred to by "
        "every shape. The BV-BRC module also states that no document, store, service or mutable registry is "
        "consulted at run time: the shapes are fixed in the file.\n"
        "(b) As ordinary typed declarations, from which the definitions are made mechanically: "
        "evolutionary_history_evidence_protein_structure_contracts declares TypedDict records with a few named "
        "aliases for what a bare type cannot say (a count of at least 0, a positive integer, a sha256, a reference "
        "of a named kind, a list of exactly two, three or six items, an alignment symbol). A Literal becomes an enum, a "
        "union an anyOf, a list an array, an alias its pattern or length bound, and a record a closed object. A few "
        "parts are set by hand after that: the limitations of two native results are constants in a set order, and "
        "two reference fields carry format 'reference' and their namespace so that a host reading the schema can "
        "tell which fields are references (conservation and phylogeny mark only their Return's source_ref so, and "
        "their modules say that only this outer reference grants a Source: the other source references inside a "
        "value are plain text of a fixed form that record what was read and grant nothing; "
        "the phylogeny context likewise carries one fixed sentence of what its result is not). Use this when the records are many, nested and shared by several "
        "modules. Other modules build on it rather than repeating it: native_protein_structure_contracts adds its "
        "own forms to these definitions and refuses a name both declare (RuntimeError "
        "protein_structure_definition_owner_conflict), so every name has one owner; protein_structure_schema_ref "
        "gives the reference to one public definition.\n"
        "(c) As a table of data for each program and mode, which a schema builder and a hand-written check both "
        "read. sequence_homology_evidence_sequence_masking_contracts keeps PARAMETERS, each (program, mode) pair "
        "mapped to its parameters with a kind and a lowest and highest value; _operation checks a record by it and "
        "sequence_masking_operation_schema writes a schema from it (bounds become minimum and maximum, text refuses "
        "NUL, every parameter is required, and one the Episode does not wish to set is null, with no default chosen "
        "for it). The command for a masking run is written by iterating that same schema's parameters "
        "(compile_native_blast_masking_job: 'not JSON insertion order or a second table'), so the table has three "
        "readers. native_hmmer_preparation_contracts keeps operand_contract and output_contract, the required and "
        "optional roles of each program and mode with the formats each role may have (alimask and hmmbuild take "
        "one alignment, hmmbuild may add a matrix; makehmmerdb takes sequences; hmmerfm-exactmatch takes queries, "
        "one FM database and one or more source FASTA files; the rest take models, and hmmfetch adds a key file in "
        "key_file mode and may take an SSI index in every mode but index). validate_native_hmmer_preparation_job "
        "reads those tables, and preparation_job_schema writes the schema from them; the validator does not run "
        "that schema. Use this when a family of programs shares one request shape and differs only in parameters, "
        "roles and formats: an option or a mode added to the table reaches the check and the schema at once.\n"
        "(d) As a schema assembled by hand that shares its vocabularies with hand-written checks: "
        "fluorescence_result_contracts builds projection_schema and context_schema with obj (a closed object), arr "
        "and nullable, and reads the identity fields and the metrics of each kind of cell request, the issue codes, the "
        "stages and the locators from fluorescence_event_contracts, which its checks also use; its own failure "
        "codes, stages and role pattern are written in the file. The shape and the check share their words but are "
        "two pieces of code, so here the closed rule is applied twice. This fits where the checks are already code "
        "and the schema is only for a reader to see the shape.\n\n"
        "Variation 2: how a form is cut to what is asked.\n"
        "- To the definitions the named form reaches. schema(name) of BV-BRC, conservation_result_schema(kind) "
        "(Value, Return, Selection, PopulationRequest, Arguments; Value when none is named) and "
        "phylogeny_result_schema(kind) (Arguments, Selection, Context, Sheet, Value, Return; Return when none is "
        "named) follow every $ref from the root and copy only those definitions: the phylogeny Selection carries "
        "two definitions, its Return 27 of the table's 38 (leaving out the arguments and the stored sheet with its "
        "trees). An unknown name is refused. The cut keeps a form small for "
        "the one who reads it, and the check of each part runs on that same cut schema. "
        "protein_structure_schema_definitions and uniprot_return_selection_schema hand out the whole table instead "
        "(the UniProt one with Selection as its root); UniProt's answer form is built from the same table, fully "
        "inlined and bounded by what the selection asked (see the lesson on uniprot_selected_return_schema).\n"
        "- To one program and mode. sequence_masking_operation_schema(program=, mode=) fixes the program and mode as "
        "constants and the allowed pairs of output format and masking style (interval with interval; fasta with "
        "soft, and hard for dustmasker only); for create_counts the output is the statistics text, the style "
        "not_applicable and parse_seqids false; for the conversion every parameter is a non-null string and the "
        "algorithm may not be blank. native_blast_masking_job_schema(program=, mode=) puts that operation inside a "
        "closed job (software, environment, one or two operands, operand bindings, the statistics binding or null, "
        "and exactly three outputs), and NATIVE_BLAST_MASKING_JOB_SCHEMA is the oneOf of the five kinds in MODES, so "
        "a segmasker job that names a dustmasker parameter fails the schema; the output formats offered follow the "
        "mode, and that the chosen output's format equals the operation's own is checked after the schema. The "
        "job adds custody and paths and leaves every parameter definition to the masking table. "
        "preparation_job_schema(program, mode) "
        "returns one schema for a pair, or an anyOf of every pair that fits when one or neither is named, so a "
        "caller who does not yet know the mode can still check against the whole family; each required role must "
        "appear (an array 'contains' for each, and a minimum count) and an optional role may. "
        "native_blast_utility_job_schema(program=, mode=) copies the schema of the family the pair belongs to "
        "(standard, preparation or VDB) and replaces only its operation by the family's operation schema "
        "(blast_utility_schema_for_version) and constants for "
        "program and mode; inputs, databases and outputs keep the family's general shape and are settled by "
        "validate_native_blast_utility_job. The full NATIVE_BLAST_UTILITY_JOB_SCHEMA, an anyOf of the three "
        "families, is what validate_native_blast_utility_job runs on every job; no module of the library calls "
        "the narrowed one. In all four, one schema with every program's options optional would accept a "
        "combination no program takes.\n"
        "- To the combinations commissioned. protein_structure_execution_schema('RequestedProteinJob', "
        "bindings=[...]) replaces the root by one alternative for each binding, and a job must satisfy exactly one: "
        "its software equal to that binding's software record whole, its operation that binding's, and, when the "
        "binding names a scientific mode, the request's mode that one. The bindings pass "
        "validate_protein_structure_bindings first (a non-empty list, no entry twice, each software valid, a mode "
        "exactly for 'compare'). Use the narrowed schema when an Episode is commissioned for particular operations "
        "on particular software and any other job must be refused by the form before anything runs; use the plain "
        "one when any combination the family allows is acceptable.\n"
        "- A field only where it means something. In preparation_job_schema, input_metadata is an empty closed "
        "object for eight of the ten programs; for makehmmerdb it may hold producer_contract and source_binding, "
        "and for hmmerfm-exactmatch producer_contract is required, so nobody can put a claim about a producer "
        "where none is read. The positional key is text only in hmmfetch's single_key mode and null in every "
        "other. In cell_request_schema of the fluorescence result, each kind of request is one alternative in "
        "which the identities that kind does not use must be null and the denominator is 'none' unless it is a "
        "fraction. A protein-structure binding has a scientific mode only for 'compare'.\n\n"
        "Variation 3: how strictly a value is read.\n"
        "- Exact types. JSON Schema's integer includes 1.0. bvbrc_data_schema, both protein-structure modules, "
        "conservation, phylogeny and UniProt redefine it: an integer is exactly an int (so 2.0 and true are refused "
        "where a count is meant) and a number an int or a finite float; conservation, phylogeny and UniProt also "
        "make an array exactly a list and an object exactly a dict, and BV-BRC makes a boolean exactly a bool. The "
        "masking and utility jobs run the plain Draft 2020-12 validator, which takes 2.0 as an integer; the masking "
        "check then tests ordinals and sizes by type itself, and the masking and HMMER checks written as code test "
        "an integer with type(value) is int. Read strictly wherever values cross between Episodes and are later "
        "compared as JSON: 1.0 in one place and 1 in another are two different texts.\n"
        "- The whole value must match a pattern. Only uniprot_return_contracts replaces the pattern check by a "
        "full match: JSON Schema's pattern searches, and Python's end anchor also matches before a final newline, "
        "so in the other members a digest followed by a newline passes the schema (where a check written as code "
        "follows, as in masking and HMMER, re.fullmatch catches it). Use the full match where a pattern stands for "
        "an identity: a digest, a source id, a token.\n"
        "- A schema named by its own text. protein_structure_execution_schema gives each document an $id that ends "
        "in the SHA-256 of its canonical text, so a schema that changes by one word has another name and two "
        "parties holding the same name hold the same text; the fact-source forms that conservation and phylogeny "
        "build from their Return schema are named the same way, and the check of a parent's form compares the "
        "field with the registered schema as sorted-key JSON. Use this when another party must be able to tell it "
        "holds exactly this schema.\n"
        "- What a refusal names. BV-BRC names the form and the JSON path (bvbrc_schema_invalid:Issue:/row_index) "
        "and UniProt names a code and the field; the protein-structure modules say invalid_schema, and conservation "
        "and phylogeny name the form (protein_phylogeny_selection_invalid). Where whoever filled the form is to "
        "correct it, the first two show how to say where.\n"
        "- A built validator may be kept. BV-BRC keeps one per form name, the protein-structure records build one "
        "per public name at import, and native_protein_structure_contracts keeps one per form name because only the "
        "fixed schema is kept and never a result for a value: only a known name whose build succeeded is kept, and "
        "a schema narrowed by bindings is rebuilt from the bindings each call brings. Conservation and phylogeny build the validator at each call.\n"
        "- The exception to the detached copy: native_blast_masking_job_schema builds a new outer object at each "
        "call but places the module's own SOFTWARE_SCHEMA and statistics binding schema inside it as they are, so "
        "editing those parts of a returned schema edits the module's. Every other member returns a deep copy or a "
        "schema built anew at each call.\n\n"
        "Fixed numbers. The patterns are the vocabulary of the forms: a sha256 is 64 lowercase hex characters, an "
        "artifact reference is 'artifact_' and 64 of them, a source, reference or observation reference is its "
        "kind, an underscore and 24 to 64 of them, an alignment symbol one of the 20 standard letters or B, Z, X. "
        "The bounds in the masking table (the largest signed 32-bit and 64-bit integers, percents from 0 to 100, a "
        "counting unit from 1 to 16) and BV-BRC's bound of 25000 on the limit of one request are bounds on what a request "
        "may state, and every value inside them is open to the Episode. One or two operands, each at ordinal 0, and "
        "three outputs in a masking job; engine 3.4 and the FM byte widths (1, 2, 4, 8 and 4) in an HMMER job; the "
        "four environment names the runner keeps for itself (TMPDIR, TMP, TEMP, XDG_CACHE_HOME); the "
        "phylogeny form's model LG, 1000 bootstrap replicates and one tree format; and the conservation context's "
        "strict threshold of 0.8 and display to two decimals are the shape of the one program "
        "or analysis the form describes. No decision of an Episode turns on any of them."
    ),
    "shows": (
        "from function_library.forms.bvbrc_data_schema import schema, validate\n"
        "document = schema('Sort')\n"
        "print(document['$ref'], sorted(document['$defs']))\n"
        "document['$defs']['Sort']['required'].clear()\n"
        "print(schema('Sort')['$defs']['Sort']['required'])\n"
        "code = schema('IssueCode')['$defs']['IssueCode']['enum'][0]\n"
        "issue = {'code': code, 'phase': 'format', 'row_index': 2, 'field': None, 'native_path': None, 'http_status': None}\n"
        "print(validate('Issue', issue) == issue)\n"
        "try:\n"
        "    validate('Issue', {**issue, 'row_index': 2.0})\n"
        "except ValueError as error:\n"
        "    print(error)\n"
        "from function_library.forms.protein_phylogeny_result_contracts import phylogeny_result_schema\n"
        "print(sorted(phylogeny_result_schema('Selection')['$defs']), len(phylogeny_result_schema('Return')['$defs']))\n"
        "from function_library.forms.sequence_homology_evidence_sequence_masking_contracts import sequence_masking_operation_schema\n"
        "operation = sequence_masking_operation_schema(program='windowmasker', mode='create_counts')\n"
        "print(operation['properties']['program'], operation['properties']['requested_parameters']['properties']['unit'])\n"
        "from function_library.forms.native_hmmer_preparation_job_schema import preparation_job_schema\n"
        "print(preparation_job_schema('hmmpress', 'index')['properties']['input_metadata']['properties'],\n"
        "      preparation_job_schema('hmmfetch', 'index')['properties']['key'])\n"
        "from function_library.forms.native_blast_utility_contracts import native_blast_utility_job_schema\n"
        "print(native_blast_utility_job_schema(program='blastdbcheck', mode='integrity')['properties']['operation']['allOf'][1])\n"
    ),
    "runs": "python",
    "seen_in": (
        ("forms/bvbrc_data_schema.py", "the plainest case: _DEFINITIONS is the one table, schema(name) cuts a form "
         "to the definitions it reaches and returns a copy, and validate(name) checks a plain finite copy against "
         "that same cut schema with exact types and names the path of a refusal"),
        ("forms/protein_conservation_result_contracts.py", "conservation_result_schema: the cut for five kinds; "
         "_STRICT makes integers, numbers, arrays and objects exact; the validators run the cut schema"),
        ("forms/protein_phylogeny_result_contracts.py", "phylogeny_result_schema: the same cut as conservation for "
         "six kinds, with the same strict types; the model, the replicate count and the tree format are consts of "
         "the form"),
        ("calculations/phylogeny_calculation_contracts.py", "STATES, SUPPORT_METHODS, SUPPORT_SCALES, NATIVE_FIELDS, "
         "NATIVE_UNITS and COMPLETENESS: the vocabularies the phylogeny definitions use as enums"),
        ("forms/uniprot_return_contracts.py", "uniprot_return_selection_schema hands out the whole table with "
         "Selection as root; _full_pattern makes a pattern match the whole value, which no other member does"),
        ("forms/evolutionary_history_evidence_protein_structure_contracts.py", "_type_schema and _make_definitions "
         "make the definitions from the TypedDict declarations; protein_structure_schema_definitions hands out a "
         "copy of all of them and protein_structure_schema_ref a reference to one"),
        ("forms/structural_homology_evidence_protein_structure_contracts.py", "the same code as the "
         "evolutionary-history copy, bound to its own sibling modules"),
        ("forms/native_protein_structure_contracts.py", "_definitions adds this file's forms to the scientific "
         "ones and refuses a name owned twice; protein_structure_execution_schema names each document by its "
         "digest and narrows RequestedProteinJob to the commissioned bindings; _execution_validator keeps only "
         "fixed schemas"),
        ("forms/sequence_homology_evidence_sequence_masking_contracts.py", "PARAMETERS is the table, _operation "
         "the check written as code, sequence_masking_operation_schema the schema made from it for one program and "
         "mode"),
        ("forms/gene_context_evidence_sequence_masking_contracts.py", "the same masking table and schema for "
         "another kind of evidence"),
        ("forms/evolutionary_history_evidence_sequence_masking_contracts.py", "the same masking table and schema "
         "for another kind of evidence"),
        ("forms/native_blast_masking_contracts.py", "native_blast_masking_job_schema puts the operation schema "
         "inside a closed job for each of the five kinds and NATIVE_BLAST_MASKING_JOB_SCHEMA joins them; the "
         "compiler writes the command by iterating the operation schema's parameters; the outer object is new at "
         "each call but its software part is the module's own"),
        ("forms/native_blast_utility_contracts.py", "native_blast_utility_job_schema narrows only the operation of "
         "the family's schema to one program and mode; the full schema is an anyOf of three families"),
        ("forms/sequence_homology_evidence_blast_utility_contracts.py", "blast_utility_schema_for_version gives "
         "the operation schema of each family, which the utility job schema is narrowed with"),
        ("forms/native_hmmer_preparation_contracts.py", "operand_contract and output_contract are the tables, "
         "read by validate_native_hmmer_preparation_job"),
        ("forms/native_hmmer_preparation_job_schema.py", "preparation_job_schema writes one closed schema per "
         "program and mode from those tables, or an anyOf of every pair that fits, with input_metadata and key "
         "present only where a program reads them"),
        ("forms/fluorescence_result_contracts.py", "projection_schema and context_schema are assembled with obj, "
         "arr and nullable from the vocabularies of fluorescence_event_contracts; cell_request_schema leaves null "
         "every identity a kind of request does not use; the checks are code"),
        ("readers/fluorescence_return_views.py", "the fluorescence schemas are put under their source names as the "
         "report schema of a return form, and the check of the same source runs on what comes back"),
        ("readers/protein_structure_result_views.py", "starts from protein_structure_schema_definitions and adds "
         "only the selected-return layer by hand"),
        ("forms/evolutionary_history_evidence_communication.py", "where a parent's form is checked, a field bound "
         "to a conservation or phylogeny fact source must equal the registered schema as sorted-key JSON"),
        ("records/practical_execution_records.py", "the requested-job schemas of the HMMER preparation, masking "
         "and utility forms are joined into one anyOf of every kind of job"),
    ),
    "leads_to": (
        ("forms/lessons/bvbrc_data_schema/validate/a_form_that_crosses_is_closed_and_checked_on_a_plain_finite_copy.py",
         "the strict check on a plain finite copy, in full"),
        ("forms/lessons/bvbrc_data_schema/schema/the_shapes_of_a_fetched_result_layered_from_request_to_what_a_receiver_is_handed.py",
         "a pathway in which every step takes and gives one form cut from such a table"),
        ("forms/lessons/bvbrc_minhash_contracts/minhash_result_selector_schema/a_model_fills_a_closed_selector_and_code_fills_the_rest.py",
         "the other design: a short closed schema written by hand for a reply a model fills"),
        ("forms/lessons/uniprot_return_contracts/uniprot_selected_return_schema/a_parent_asks_by_selection_and_gets_back_one_checked_reply_for_each_request.py",
         "an answer form built from the same table for what was asked, and, for a hand-assembled result schema, the "
         "relationships it leaves to code"),
        ("forms/lessons/protein_conservation_result_contracts/conservation_fact_sources/a_kind_of_recorded_fact_is_registered_by_its_source_and_the_ways_sources_register_differ.py",
         "how a cut Return form becomes the one schema a parent's field must equal"),
        ("forms/lessons/sequence_homology_evidence_blast_utility_contracts/validate_blast_utility_record/shape_first_then_the_record_checked_against_itself.py",
         "what a check must say after the schema, because the schema cannot"),
        ("forms/lessons/native_hmmer_contracts/validate_native_hmmer_job/a_job_for_an_outside_program_is_closed_on_every_side_and_its_files_follow_a_table_by_program_and_mode.py",
         "the whole job form the masking and HMMER tables are one part of, what is checked after a job schema "
         "narrowed to one program and mode, and the table of what each mode leaves behind"),
        ("forms/lessons/native_hmmer_preparation_job_schema/preparation_requested_job_schema/a_declared_job_is_carried_beside_its_compiled_command_and_one_branch_of_a_larger_union.py",
         "how a job shape is carried beside its command and joined to the other kinds of job"),
        ("forms/lessons/native_blast_contracts/compile_native_blast_job/the_command_is_compiled_from_the_job_and_a_request_must_equal_its_own_compilation.py",
         "the third reader of the masking table: the command written from it"),
        ("forms/lessons/evolutionary_history_evidence_execution_contracts/canonical/one_canonical_text_names_a_value_binds_a_record_to_what_it_came_from_and_equality_is_exact_about_types.py",
         "the canonical text a schema is named by"),
    ),
}
