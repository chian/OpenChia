LESSON = {
    "topic": "A kind of recorded fact is registered by the source that produces it, and a parent's field that asks for "
    "it must carry exactly the source's schema; how the sources register differs with how the shape of their answer "
    "is fixed",
    "use_when": "making a new result something a parent can ask a child for by name in its form; deciding where the "
    "schema of a recorded kind and the check of its rows are kept; choosing between comparing the shape a parent "
    "asks for and comparing the values it is handed; registering a kind whose answer is shaped by the question",
    "files": ("messages/msg_to_child.py", "messages/final_to_parent.py", "messages/read_from_child.py"),
    "says": (
        "The source that produces a kind of recorded fact owns its schema and the check of its rows. The form module "
        "holds no copy of the shape: when a parent's form holds a field of that key, it imports the source's schema "
        "and requires the field to be a whole top-level field whose schema equals the source's as whole JSON (sorted "
        "keys, finite numbers), else invalid_schema. The parent chooses which facts it wants and under what field "
        "name, and cannot change what a fact looks like; what it receives is the shape the source gives. The code's "
        "comment gives the two reasons: these recorded contracts hold native strings, tagged identities, tuples and "
        "numerical relationships outside the form's small grammar, so the whole schema is taken as the source wrote "
        "it; and the comparison is of JSON text, not of Python values, because Python equality would treat True, 1 "
        "and 1.0 as equal.\n\n"
        "The plain variant. conservation_fact_sources returns one entry under protein_conservation_outcomes: type "
        "array, and a report_schema that is an array of Return items with every definition inside it, marked with "
        "its own key under x-source, and with an $id made by code from the schema itself "
        "(urn:protein-conservation-facts: and the sha256 of the schema's canonical text), so any change to any "
        "definition is a new identity. phylogeny_fact_sources is the same for protein_phylogeny_outcomes. In the "
        "form module that binds them, a kind takes a few lines in up to three places: a branch on the key in the "
        "form's compile check (whole top-level field, schema equal to the source's, the source imported only when a "
        "form holds such a field); a branch in admission where the rows have a check of their own (these two must "
        "be arrays, else protein_conservation_return_array_required or protein_phylogeny_return_array_required, and every row must pass validate_conservation_return "
        "or validate_phylogeny_return); and the key in the set of kinds whose schema is a complete document with "
        "local definitions, which validate_form and the meaning check both consult: such a field is checked against "
        "its own document alone, an empty placeholder stands in its place in the enclosing form, and its "
        "'#/$defs/...' references are followed only inside it (any other is refused). This variant is for an "
        "answer whose shape is fixed by the source.\n\n"
        "A kind need not be registered at all. A key that matches no registered name passes the grammar as an "
        "ordinary closed field and is still filled by form_with_facts; a key that begins like a family of registered "
        "keys (execution.blast_utility_, execution.masking_, execution_blast_database_ and the others matched by "
        "prefix) but names none of them is refused (invalid_schema). The MinHash reader offers four kinds, each "
        "with its meaning; the gene context and sequence homology copies of the form module match only bvbrc_minhash_calculation_diagnostics against its registered "
        "schema (its path field carries a pattern, a keyword the grammar does not have), and bind the matches, "
        "counts and calculations kinds by key alone. A source registers where its shape is too rich for the "
        "grammar.\n\n"
        "Comparing the values instead of the shape: BV-BRC. fact_schemas() returns six closed schemas, fully "
        "expanded and written within the grammar (each passes validate_closed_schema as a field), one for each kind "
        "of fact a result can give: the coverage of a retrieved page, the matching counts, the buckets of a facet "
        "with their saved fractions, selected native rows with their numbers, feature occurrences with their "
        "sequence associations, and molecular measurements with their recorded relationships. No form module holds "
        "a branch for them. The receiver's own check, validate_bvbrc_data_return, requires instead that for every "
        "field bound to one of them the form's array equal the array recorded for that source, compared as "
        "canonical JSON (bvbrc_recorded_facts_mismatch), so what the receiver is told cannot differ from what was "
        "found. The facts hold counts, saved numbers with their unit and basis, booleans, fixed words and references, each reference marked with the "
        "namespace of what it points to, and no free text; the values behind them are delivered afterwards by "
        "materialize_bvbrc_received_values, only once that equality holds, with units and missingness kept and "
        "what could not be given listed with a reason, under a key that is the digest of the run, receiver, schema, "
        "field, source and facts. Use this variant where a result is large and exact and the receiver's decision "
        "turns on counts, coverage and references, with the values fetched when needed. Where the receiver needs a "
        "few numbers, a closed record of those numbers is enough.\n\n"
        "A shape made by the question: UniProt. uniprot_fact_sources lists uniprot_selected_returns with its type, "
        "its meaning and a base schema (the selection with no pages). The schema that matters exists only for a "
        "selection: a form's field carries its selection under x-uniprot-selection and is compared with the schema "
        "that selection builds (requested_uniprot_selection; at most one such field in a form). Use this where the "
        "answer is a function of the question; register one whole schema where it is not.\n\n"
        "Smaller adjustments in the copy with the most kinds: the perturbation summary is accepted in three shapes "
        "(the full one, one without its covariance interpretations, one without its interpretation basis); the "
        "protein structure kinds are compared with the registered schema with the key added; the protein structure "
        "and fluorescence rows are checked by their sources' validators. Which copy of the form module registers "
        "which kinds is the variation lesson on the copies.\n\n"
        "An entry's parts: the UniProt, MinHash, BLAST utility, masking, native BLAST database, protein structure and "
        "fluorescence sources give a type and a meaning for each key beside its schema; the conservation and "
        "phylogeny entries hold only the type and the schema; fact_schemas gives bare schemas and the BV-BRC "
        "reader's bvbrc_data_fact_sources adds the type and the meaning; the file capture kind and the literature "
        "tables are bare schemas that the form check imports by name.\n\n"
        "Fixed numbers: none. The sha256 is an identity, not a setting."
    ),
    "shows": (
        "from function_library.forms.protein_conservation_result_contracts import conservation_fact_sources, FACT_SOURCE\n"
        "from function_library.forms.evolutionary_history_evidence_communication import validate_closed_schema, ReportBoundaryError\n"
        "from function_library.forms.bvbrc_data_schema import fact_schemas\n"
        "registered = conservation_fact_sources()[FACT_SOURCE]['report_schema']\n"
        "print(registered['$id'] == conservation_fact_sources()[FACT_SOURCE]['report_schema']['$id'], registered['$id'][:31])\n"
        "form = {'type': 'object', 'additionalProperties': False, 'required': ['kept'], 'properties': {'kept': registered}}\n"
        "print(validate_closed_schema(form) == form)\n"
        "for changed in ({**form, 'properties': {'kept': {**registered, 'minItems': 1}}},\n"
        "                {'type': 'object', 'additionalProperties': False, 'required': ['outer'], 'properties': {'outer': form}}):\n"
        "    try:\n"
        "        validate_closed_schema(changed)\n"
        "    except ReportBoundaryError as error:\n"
        "        print(error.diagnostic['code'], '-', error)\n"
        "counts = fact_schemas()['execution_bvbrc_counts']\n"
        "print(validate_closed_schema({'type': 'object', 'additionalProperties': False, 'required': ['n'], 'properties': {'n': counts}})['properties']['n'] == counts)\n"
    ),
    "runs": "python",
    "with": ("project_conservation_return", "validate_conservation_return"),
    "seen_in": (
        ("forms/protein_conservation_result_contracts.py", "conservation_fact_sources: one key, the Return array with "
         "its definitions inside, and the $id that is the digest of the schema"),
        ("forms/protein_phylogeny_result_contracts.py", "phylogeny_fact_sources: the same registration for the tree "
         "result, under its own urn"),
        ("forms/evolutionary_history_evidence_communication.py", "the compile check's branch for each registered key "
         "(conservation, phylogeny, protein structure with its key added, fluorescence, file capture, the literature "
         "tables, the perturbation summary in three shapes, UniProt, BLAST and masking); the admission's row "
         "validators; the set of kinds checked as their own document"),
        ("forms/sequence_homology_evidence_communication.py", "the same compile check for its kinds: BLAST utility, "
         "masking, native BLAST databases, UniProt and the MinHash diagnostics; the native kinds are the BLAST "
         "utility and masking ones"),
        ("forms/gene_context_evidence_communication.py", "the same kinds as the sequence homology copy; the comment "
         "that gives why the schema is compared as whole JSON stands in this copy"),
        ("forms/bvbrc_data_schema.py", "fact_schemas: six closed, fully expanded schemas written within the grammar, "
         "each carrying its own name under x-source"),
        ("readers/bvbrc_data_views.py", "validate_bvbrc_data_return compares the handed arrays with the recorded "
         "ones; materialize_bvbrc_received_values delivers the values behind the references; bvbrc_data_fact_sources "
         "adds a meaning to each source; the module docstring says the qualification of the results is a "
         "precondition the host establishes, not a token this code can check"),
        ("forms/uniprot_return_contracts.py", "uniprot_fact_sources lists the key, its meaning and a base schema; "
         "requested_uniprot_selection compares a field with what its own selection builds"),
        ("readers/sequence_homology_evidence_bvbrc_minhash_views.py", "minhash_fact_sources: four kinds with a meaning "
         "each, of which only the diagnostics kind is registered with the form check"),
        ("forms/bvbrc_minhash_contracts.py", "the selector a model fills, from which the saved MinHash facts are "
         "drawn"),
        ("readers/protein_structure_result_views.py", "protein_structure_fact_sources and the row validators of the "
         "protein structure kinds"),
        ("readers/fluorescence_return_views.py", "fluorescence_fact_sources and validate_fluorescence_fact_values"),
        ("readers/*_blast_utility_result_views.py", "blast_utility_fact_sources: a key, a meaning and a fixed schema "
         "for each BLAST utility kind"),
        ("records/local_file_capture_results.py", "OUTCOMES_SCHEMA, the schema the file capture kind must equal"),
        ("literature/literature_perturbation_summary_storage.py", "perturbation_summary_cells_schema, accepted in its "
         "three shapes"),
    ),
    "leads_to": (
        ("forms/lessons/sequence_homology_evidence_communication/form_with_facts/what_a_parent_is_handed_judgements_a_model_fills_and_recorded_facts_code_fills.py",
         "the whole path this registration is the first step of: the split, the filling, the admission and the one "
         "reference the host grants"),
        ("forms/lessons/gene_context_evidence_communication/validate_form/the_same_boundary_for_another_kind_of_evidence.py",
         "which copy of the form module registers which kinds"),
        ("forms/lessons/uniprot_return_contracts/uniprot_selected_return_schema/a_parent_asks_by_selection_and_gets_back_one_checked_reply_for_each_request.py",
         "the comparison of a field with what its own selection builds"),
        ("readers/lessons/sequence_homology_evidence_blast_utility_result_views/validate_blast_utility_projection/a_view_is_trusted_only_after_what_it_may_hold_and_the_references_it_hands_on_are_derived_again.py",
         "how the values behind the BV-BRC references are delivered"),
        ("readers/lessons/fluorescence_return_views/fluorescence_fact_sources/a_kind_of_recorded_fact_is_registered_once_beside_the_code_that_makes_it_and_a_parent_binds_a_field_to_it_with_exactly_that_schema.py",
         "the same registration walked for the fluorescence and protein structure kinds, with the sentence each kind says of what it means"),
        ("forms/lessons/bvbrc_data_schema/schema/a_fetched_value_carries_its_absence_its_exactness_and_its_unit_beside_it.py",
         "what the unit, basis and reason fields inside the BV-BRC facts say"),
        ("forms/lessons/evolutionary_history_evidence_execution_contracts/canonical/one_canonical_text_names_a_value_binds_a_record_to_what_it_came_from_and_equality_is_exact_about_types.py",
         "how a value is given one digest from a canonical text, as the materialization key is"),
    ),
}
