LESSON = {
    "topic": "What a parent is handed: one closed report whose judgement fields a model fills and whose recorded fields "
    "code fills, unchanged, from what the source recorded, every reference in it counting only if it names something "
    "that exists where the report is admitted",
    "use_when": "designing the form a parent asks of a child when the report mixes things already recorded (a job's "
    "reference, a count, a saved table, a stored result) with judgements about them; deciding whether a model should "
    "write out recorded values or code should copy them; making a stored result reachable again by one reference; "
    "deciding which code may calculate and which only copies and checks",
    "files": ("messages/msg_to_child.py", "messages/final_to_parent.py", "messages/read_from_child.py"),
    "says": (
        "A parent says in its form what it wants back, and every top-level field of that form is one of two kinds. A "
        "judgement field is filled by the model. A recorded field carries 'x-source': <key> and is filled by code "
        "with the value recorded under that key, unchanged. The parent receives the facts exactly as the source "
        "recorded them, beside what the child concluded about them, in one closed report, and no model writes a "
        "fact out again on the way up. The module gives the reason in its own words: recorded fields bind to facts "
        "instead of asking a second model to compose them.\n\n"
        "The path, in order.\n"
        "1. The form. validate_closed_schema accepts the parent's form only in the closed grammar, and a recorded "
        "field only as a whole top-level field. Where its key is one a source registers, the field's schema must "
        "equal the source's schema as whole JSON; how sources register, and how they differ, is the next lesson.\n"
        "2. What the model is asked. interpretation_schema(form) is the form of the judgement fields alone. "
        "generation_schema(form) is the whole form translated for a model: format, x-reference-namespace, x-source, "
        "x-unique-by and uniqueItems are dropped, a const becomes a one-value enum, and a unit field with no enum is "
        "given the list of units. The form itself keeps all of these, and the form, not the translation, is what the "
        "report is checked against.\n"
        "3. Filling. form_with_facts(interpretations, form, facts) takes exactly the judgement fields from the model "
        "(any other set is refused, interpretation_fields), adds each recorded field from facts[key] as plain data "
        "(a tuple becomes a list) and returns the whole report; a key missing from the facts is refused "
        "(unknown_fact). It computes nothing.\n"
        "4. Admission. validate_form(report, form, resolver) checks the shape, then the meaning of every string. A "
        "string of a reference kind (reference, identifier, accession) counts only when the resolver accepts it for "
        "its field's x-reference-namespace; with no resolver every reference is refused (unknown_reference). "
        "reference_resolver(registry) builds the plain resolver from namespaces to the collections held at that "
        "moment, so a reference that existed earlier and is gone is refused; a field with no "
        "x-reference-namespace is accepted when the value is in any namespace of the registry. Where the references "
        "live in a store, the store gives its own resolve(value, namespace): the homology job registry passes its "
        "resolve method, which looks a job, a handoff receipt or a sample up in its own tables and compares the "
        "registry's reference with the one it was configured with. The BV-BRC reader's resolve_bvbrc_data_identifier "
        "answers the same question by exact membership in what was selected, with the selected results as its first "
        "argument. Use "
        "the table where the known references are few and held by the caller; use the store's lookup where the "
        "store is the authority.\n"
        "5. What the source puts under its key. The code that makes a recorded value assembles it and calculates "
        "nothing: conservation_public_value copies the parsed alignment, the requested and resolved scope, the "
        "per-site components the calculation contract produced, the input and run records and the row associations, "
        "ties them to each other (the scope must equal what binding the request to the alignment gives, the "
        "components are checked again by the calculation contract) and passes the whole through the same validator "
        "as a value that arrives from elsewhere; project_phylogeny_value copies saved records and quantities and "
        "parses and recalculates nothing. The reader parses, the calculation counts, and this code joins what they "
        "gave and refuses what does not agree. The value then goes up as a Return: the same value with one more key, "
        "source_ref. project_*_return adds the reference it is handed and checks the whole again; validate_*_return "
        "checks the reference's form and then checks the rest as a value without it, so a value is never valid "
        "because of its reference. The modules authenticate no producer, file or Source: the host that stores the "
        "result gives the reference. Only this outer source_ref is marked format reference in namespace source; the "
        "source references inside the value are plain strings (the input's source_ref is checked by the Source "
        "pattern, the source_ref of an artifact or a piece of evidence only for being non-empty). So at admission only the outer one is put "
        "to the resolver, and it is the one handle the parent holds: both results accept a later call in mode "
        "read_stored with that reference and a new selection, to read other pages.\n\n"
        "When to use it. Where a report mixes what is known with what is judged. Where the parent's next decision "
        "turns on a recorded fact, the parent asks for it as a recorded field of its form: the report holds the "
        "fields the parent asked for and nothing else. Where nothing in the report is recorded, every field is a "
        "judgement, interpretation_schema lists them all and code fills nothing. Where the judgement is itself a "
        "choice of which recorded result to use, the split runs the other way round: the model fills a closed "
        "selector (the native result or a saved sheet, and which metadata numbers, each with its evidence) and the "
        "host supplies the publication inputs, which code checks bind each supplied number to exactly one evidence "
        "entry and agree with the selector. Of the three copies of the form module, the gene context copy only "
        "admits reports and holds none of the three functions that split and fill them.\n\n"
        "Fixed numbers: none that a choice turns on. The grammar's limit of 128 characters on a field name or a code "
        "and its cache of 128 compiled forms are guards of validate_closed_schema. The conservation value carries a threshold of 0.8 "
        "(strictly greater, on the unrounded ratio) and a display of two decimal places with ties to even as "
        "constants of its module; they say what its numbers mean, the calculation contract requires the same, and "
        "no choice of an Episode turns on them.\n\n"
        "What it raises: ReportBoundaryError with a code and the field at the form boundary; a ValueError naming the "
        "first relation that failed in the conservation and phylogeny code. Nothing is repaired and no partial value "
        "is returned."
    ),
    "shows": (
        "from function_library.forms.sequence_homology_evidence_communication import ReportBoundaryError, form_with_facts, interpretation_schema, reference_resolver, validate_form\n"
        "from function_library.forms import protein_phylogeny_result_contracts as phylogeny\n"
        "form = {'type': 'object', 'additionalProperties': False, 'required': ['call', 'jobs_seen'], 'properties': {\n"
        "    'call': {'type': 'string', 'enum': ['hit', 'no_hit']},\n"
        "    'jobs_seen': {'type': 'array', 'items': {'type': 'string', 'format': 'reference', 'x-reference-namespace': 'homology_job'}, 'x-source': 'jobs'}}}\n"
        "print(sorted(interpretation_schema(form)['properties']))\n"
        "report = form_with_facts({'call': 'hit'}, form, {'jobs': ('j1', 'j2')})\n"
        "print(report)\n"
        "print(validate_form(report, form, reference_resolver({'homology_job': {'j1', 'j2'}})) == report)\n"
        "try:\n"
        "    validate_form(report, form, reference_resolver({'homology_job': {'j1'}}))\n"
        "except ReportBoundaryError as error:\n"
        "    print(error.diagnostic['code'], error.diagnostic['field'])\n"
        "defs = phylogeny.phylogeny_result_schema('Return')['$defs']\n"
        "outer = defs['Return']['properties']['source_ref']\n"
        "inner = defs['Context']['properties']['input_source_ref']\n"
        "print(outer['format'], outer['x-reference-namespace'], 'format' in str(inner))\n"
    ),
    "runs": "python",
    "with": ("interpretation_schema", "generation_schema", "reference_resolver"),
    "seen_in": (
        ("forms/sequence_homology_evidence_communication.py", "the whole path: interpretation_schema, "
         "generation_schema, form_with_facts, validate_form and reference_resolver; the module docstring states why "
         "recorded fields are bound to facts"),
        ("forms/evolutionary_history_evidence_communication.py", "the same three functions that split and fill a "
         "form, and the same resolver; it can bind the most recorded kinds, among them the conservation and "
         "phylogeny Returns, each row of which its admission checks with the source's validate_*_return"),
        ("forms/gene_context_evidence_communication.py", "the same admission and resolver, and no "
         "interpretation_schema, generation_schema or form_with_facts: it checks forms and admits reports and fills "
         "none"),
        ("forms/protein_conservation_result_contracts.py", "conservation_public_value assembles the value from "
         "supplied parts and calculates nothing; the alignment's metadata is copied without its rows, which appear "
         "only as the page the selection names with its own offset and limit, so no page size is fixed here; "
         "project_conservation_return and validate_conservation_return are "
         "the value with the one reference the host grants; only Return.source_ref is marked as a reference; "
         "Arguments accepts read_stored with that reference"),
        ("forms/protein_phylogeny_result_contracts.py", "project_phylogeny_value copies saved records and "
         "quantities; project_phylogeny_return and validate_phylogeny_return are the same pair as for conservation; "
         "the docstring says only the outer Return.source_ref grants a reference"),
        ("forms/bvbrc_minhash_contracts.py", "minhash_result_selector_schema: the judgement is a closed selector the "
         "model fills; validate_minhash_publication_inputs checks that what the host supplies binds each supplied "
         "number to exactly one evidence entry and agrees with the selector"),
        ("readers/sequence_homology_evidence_bvbrc_minhash_views.py", "where the publication inputs are checked "
         "against the selector before the saved MinHash quantities are copied into facts"),
        ("forms/bvbrc_data_schema.py", "fact_schemas: facts made of counts, saved numbers with their unit and "
         "basis, booleans, fixed words and references, with no free text, so what the parent is handed is small and "
         "every cell value behind it is reachable by reference"),
        ("readers/bvbrc_data_views.py", "resolve_bvbrc_data_identifier: a resolver answered by exact membership in "
         "what was selected; validate_bvbrc_data_return: the receiver's own check that the handed facts equal the "
         "recorded ones"),
        ("forms/uniprot_return_contracts.py", "validate_uniprot_selected_values: what validate_form runs first on a "
         "recorded UniProt field, against the selection the field carries"),
        ("jobs/sequence_homology_evidence_homology_jobs.py", "HomologyJobs.resolve: a resolver with the same call "
         "shape answered from the registry's own tables, passed to validate_form"),
        ("model_exchange/strict_output.py", "a similar dropping of keywords for a model that takes only a strict "
         "form (it drops pattern, which generation_schema keeps, and keeps x-unique-by)"),
    ),
    "leads_to": (
        ("forms/lessons/protein_conservation_result_contracts/conservation_fact_sources/a_kind_of_recorded_fact_is_registered_by_its_source_and_the_ways_sources_register_differ.py",
         "step 1 in full: how a source registers its kind of recorded fact, and the variants for an answer of fixed "
         "shape, a large exact result handed as references, and an answer shaped by its question"),
        ("forms/lessons/gene_context_evidence_communication/validate_form/the_same_boundary_for_another_kind_of_evidence.py",
         "the three copies of the form module side by side: which copy to take, and whether a boundary only admits "
         "reports or also fills them"),
        ("forms/lessons/sequence_homology_evidence_communication/validate_closed_schema/what_one_episode_hands_another_is_a_closed_form_the_receiver_chose_filled_by_a_model_and_by_code_and_admitted_or_refused.py",
         "what a form may hold at all, which is what makes the split safe"),
        ("forms/lessons/sequence_homology_evidence_communication/validate_form/a_report_is_admitted_by_a_closed_grammar_and_refused_with_a_code_and_the_place.py",
         "step 4 in full: the order of the checks when the report is admitted"),
        ("forms/lessons/bvbrc_minhash_contracts/minhash_result_selector_schema/a_model_fills_a_closed_selector_and_code_fills_the_rest.py",
         "how the closed selector a model fills ties each field to the choice and to its evidence"),
        ("forms/lessons/sequence_homology_evidence_blast_utility_contracts/validate_blast_utility_record/shape_first_then_the_record_checked_against_itself.py",
         "the relations an assembled value must satisfy"),
        ("forms/lessons/protein_conservation_result_contracts/validate_conservation_selection/a_part_says_how_it_stands_to_the_whole_and_claims_the_whole_only_on_evidence_in_the_same_record.py",
         "how a page of a stored result held by its reference says what was kept, selected, returned and left out"),
        ("readers/lessons/sequence_homology_evidence_blast_utility_result_views/validate_blast_utility_projection/a_view_is_trusted_only_after_what_it_may_hold_and_the_references_it_hands_on_are_derived_again.py",
         "a resolver that answers from what was selected"),
        ("model_exchange/lessons/strict_output/strict_output_schema/the_strict_form_of_an_answer_schema.py",
         "the other translation of a form for a model, with the parts of it generation_schema lacks"),
        ("reports/lessons/report_reading/need_problems/each_need_says_what_it_is_for.py",
         "the rule for what a parent asks back at all: what would move its next decision and nothing it would not "
         "use"),
    ),
}
