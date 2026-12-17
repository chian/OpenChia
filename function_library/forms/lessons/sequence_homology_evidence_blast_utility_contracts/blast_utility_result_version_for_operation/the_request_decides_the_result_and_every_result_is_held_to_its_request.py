LESSON = {
    "topic": "The contracts of a set of database programs, walked from the request to the result: the request is "
    "checked whole before anything runs, one table says which kind of result answers it, the result carries the "
    "request and is checked alone by its version, and every later reader holds it to that request",
    "use_when": "making the forms for an outside program that runs in several modes (build a database, pull chosen "
    "sequences out of one, describe one, check one) whose results differ in shape and are kept and read later; "
    "deciding what the request may hold, which result answers it, what a result must carry so a reader can trust "
    "it, and what may be asked of a result once it is kept",
    "files": ("task.py", "messages/read_from_child.py"),
    "with": ("validate_blast_utility_operation", "validate_blast_utility_result", "blast_utility_record_name_for_version",
             "validate_blast_utility_record", "blast_utility_schema_for_version"),
    "says": (
        "The point. The request is the one thing chosen; everything after it is held to it. The request names the "
        "kind of result, the result never chooses it. One table "
        "(blast_utility_result_version_for_operation) turns a checked request into the version of the one result "
        "that answers it, and the request itself travels inside its result. So whoever makes the request, whoever "
        "makes the result, whoever plans which files a run brings back and whoever reads the result all find the "
        "same form, and a result kept for one request cannot be read as the answer to another.\n\n"
        "1. The request is checked whole before the program runs. validate_blast_utility_operation is "
        "validate_blast_utility_record('Operation', value); its docstring says it checks a selected request "
        "'without guessing its effective defaults'. The shape is one closed branch for each pair of program and "
        "mode (makeblastdb create_sequence_database; blastdbcmd extract_sequences, info and metadata; blastdbcheck "
        "integrity), holding only that mode's options, so an option of another mode is a shape error and never an "
        "ignored key. The request names the occurrences it reads, the database it is directed at (database_key, "
        "null only for a build, which makes the database) and the molecule. Then the conflicts a caller could "
        "otherwise leave to the program are refused by name, nothing filled in or chosen: a build gives a relative "
        "output prefix; a taxonomy id and a taxonomy map are exclusive, a map needs sequence identifiers parsed "
        "and may not also be a mask input; a build's inputs are exactly its dependencies (the masks and the map) "
        "plus exactly one other input, the sequences. An extraction numbers its selectors 0, 1, 2 ... in order; a selector value is one "
        "identifier (not 'all' in any case, no comma, no white space, no control character); a range starts no "
        "later than it ends; a protein is read only on the plus strand; duplicates and target-only are not asked "
        "at once. A full integrity check takes no sampling option (stride, random count, ends count). Every mode "
        "but the build names its database. The schema of a job for one program and mode "
        "(native_blast_utility_job_schema) takes its operation from blast_utility_schema_for_version and pins "
        "program and mode, so the job's form and the request's check are one branch. The two later families of requests (the preparation programs, the programs of the "
        "other kind of database) are sent by their version to their own checks.\n\n"
        "2. One table pairs request and result, and it reads only the request's version, program and mode. Each "
        "pair of the first family has its own result, and two modes share one (info and metadata are both a "
        "database inspection); a request of the second kind of database is answered by its extraction when it "
        "extracts and by its inspection otherwise; of the preparation family, the two modes that only read "
        "(blastdb_aliastool inspect_seqid_list, makembindex show_filters) are answered by a prepared inspection and "
        "every other mode by a prepared artifact set, so a new preparation mode that only reads must be named in "
        "the table. blast_utility_record_name_for_version turns a version into its record name and refuses one it "
        "does not know. Three later steps call the table rather than working the kind out again: the reader of results requires the result's "
        "version to equal it (result_operation_version_conflict); the check of what a receiver may ask of a result "
        "uses it to refuse a selection the request could never have produced (sequences only of an extraction, "
        "database fields only of an inspection or an artifact set, integrity only of an integrity check, "
        "preparation and the prepared database only of an artifact set); and the job context of a utility run "
        "uses it to say which files a finished run must hand back (a run whose result is an artifact set hands "
        "back the prepared database beside the result).\n\n"
        "3. The result is checked alone, by the version it declares. validate_blast_utility_result accepts only "
        "the versions whose record name is an extraction, an inspection, an integrity check or an artifact set "
        "(worked out from the one version registry), so a request, a document or a context handed in where a "
        "result belongs is refused as blast_utility_unknown_result_version, and the caller never says which kind "
        "it thinks it holds. Every result of the first family carries a copy of its request and the original "
        "outcome of the run, and its check ties them together: the program and mode are the ones this kind "
        "answers, an observation that the run passed needs the outcome 'succeeded', and a failure that carries a "
        "return code carries the outcome's. An extraction, an inspection and an integrity check also carry the "
        "database binding, which must have the request's database key and its molecule or 'unknown', with the "
        "request's inputs among the binding's occurrences and the outputs being outputs with identities of their "
        "own; an artifact set builds the database and has no binding. What each kind adds: an extraction ties every returned row to the "
        "selectors it answers by a stated association (exact: the selectors whose value is the row's identifier "
        "or accession, and only those; explicit: a supplied binding naming at least those; unresolved: none named "
        "and none matching), keys each row by its output and native row number ('<occurrence>#/records/<n>'), and "
        "requires the lists of selectors that found nothing and rows no selector asked for to equal what the rows "
        "show; an inspection's output format follows the mode (the info text or the metadata JSON) and it is "
        "complete only when its captured output is; an integrity check holds its two streams and diagnostics that "
        "point into them; an artifact set's detail must equal the request's parameters, its dependencies exactly "
        "the request's masks and map, and its inputs exactly the request's, so what was asked is kept beside what "
        "the program reported (native_metadata) and is never replaced by it. A prepared database handed on is "
        "'available' exactly when it carries a manifest, which is then checked by the manifest's own validator "
        "chosen by its version, and 'unavailable' only with a failure saying why.\n\n"
        "4. The reader holds the result to the request. That the result answers a given request is checked where "
        "both are held: the reader requires the result's copy of the request and its original outcome to equal the "
        "ones it was given, and its version to equal the table's (result_original_context_conflict, "
        "result_operation_version_conflict). The form checks the result alone; the place that has the two facts "
        "checks the pair.\n\n"
        "When to build it so. Use this path where one program, or a set of programs, has modes whose results differ "
        "in shape, the results are kept and travel alone, and code must find a record's form from the record: keep "
        "the pairing of request and result in one function beside the closed forms and let every maker and reader "
        "call it, so a new mode is added in one place. The request check either hands back a copy of the request "
        "as written, with no default filled in, or refuses with a code that names what is wrong. "
        "The module's docstring sets the limit of the whole file: these records check supplied facts, not files; "
        "no validator reads an artifact, starts work or checks a digest against bytes; the facts are supplied by "
        "the code that carried out the run. Where two kinds of record share most fields and one sheet serves both, a variant named "
        "by a field inside one version is the simpler design (see where this leads).\n\n"
        "Fixed numbers: a database format version of 4 or 5 for a build, a digest of 64 lowercase hexadecimal "
        "characters, line numbers and range positions counted from 1, selector ordinals and counts from 0. They say "
        "what the programs accept and what a record means; none takes from an Episode the choice of program, mode, "
        "database or selection."
    ),
    "shows": (
        "from function_library.forms.sequence_homology_evidence_blast_utility_contracts import (\n"
        "    blast_utility_record_name_for_version, blast_utility_result_version_for_operation,\n"
        "    validate_blast_utility_operation, validate_blast_utility_record, validate_blast_utility_result)\n"
        "\n"
        "extract = {'version': 'blast_utility_operation', 'program': 'blastdbcmd', 'mode': 'extract_sequences',\n"
        "           'input_occurrence_ids': [], 'database_key': 'db1', 'molecule': 'protein',\n"
        "           'parameters': {'selectors': [{'ordinal': 0, 'value': 'P12345'}], 'output_format': 'blastdbcmd_tabular',\n"
        "                          'range': None, 'strand': 'plus', 'get_dups': False, 'target_only': False}}\n"
        "# the request names its result\n"
        "assert blast_utility_record_name_for_version(blast_utility_result_version_for_operation(extract)) == 'SequenceExtraction'\n"
        "info = {**extract, 'mode': 'info', 'parameters': {'exact_length': True}}\n"
        "metadata = {**extract, 'mode': 'metadata', 'parameters': {}}\n"
        "assert blast_utility_result_version_for_operation(info) == blast_utility_result_version_for_operation(metadata)\n"
        "\n"
        "def refused(call, *args):\n"
        "    try:\n"
        "        call(*args)\n"
        "    except ValueError as error:\n"
        "        return str(error)\n"
        "\n"
        "# conflicting options are refused by name, never settled\n"
        "for change, code in (({'strand': 'minus'}, 'blast_utility_protein_strand'),\n"
        "                     ({'get_dups': True, 'target_only': True}, 'blast_utility_extraction_option_conflict'),\n"
        "                     ({'selectors': [{'ordinal': 0, 'value': 'P1,P2'}]}, 'blast_utility_selector_value')):\n"
        "    assert refused(validate_blast_utility_operation, {**extract, 'parameters': {**extract['parameters'], **change}}) == code\n"
        "# a request handed in where a result belongs is refused\n"
        "assert refused(validate_blast_utility_result, extract) == 'blast_utility_unknown_result_version'\n"
        "# a prepared database that could not be had says why\n"
        "assert refused(validate_blast_utility_record, 'PreparedDatabaseProjection',\n"
        "               {'status': 'unavailable', 'manifest': None, 'failures': []}) == 'blast_utility_unavailable_projection_reason'"
    ),
    "runs": "python",
    "seen_in": (
        ("forms/sequence_homology_evidence_blast_utility_contracts.py",
         "_PARAMETERS and _OPERATION (one closed branch for each program and mode); _operation (the conflicts of "
         "the first family's requests, and the hand-off of the other two families by version); "
         "blast_utility_result_version_for_operation (the table); _RESULT_VERSIONS and validate_blast_utility_result "
         "(only result versions taken); _result_context (a result tied to the request it carries); _extraction, "
         "_inspection, _integrity, _artifact_set and _projection (what each kind adds)"),
        ("forms/*_evidence_blast_utility_contracts.py",
         "the same code for each kind of evidence; only the import lines differ"),
        ("forms/sequence_homology_evidence_blast_preparation_contracts.py",
         "validate_preparation_operation: the preparation family's requests, reached by their version"),
        ("forms/sequence_homology_evidence_blast_vdb_utility_contracts.py",
         "validate_vdb_utility_operation and the second kind of database's extraction and inspection, which the "
         "table and the result check reach by version"),
        ("forms/native_blast_utility_contracts.py",
         "native_blast_utility_job_schema takes the operation's branch from blast_utility_schema_for_version and "
         "pins program and mode; the job validators check the operation first"),
        ("records/native_blast_utility_materializations.py",
         "validate_preparation_job checks the job's operation through the same request check"),
        ("jobs/native_blast_utility_*_context.py",
         "the job context of a utility run: the table decides whether a finished run hands back the prepared "
         "database beside the result"),
        ("readers/sequence_homology_evidence_blast_utility_result_views.py",
         "_result_context requires the result's request, outcome and version to equal the ones supplied; "
         "validate_blast_utility_result_selector uses the table to refuse a selection the request could not have "
         "produced; the field lists are read from blast_utility_schema_for_version"),
        ("tools/makeblastdb_artifacts.py",
         "builds the artifact set: detail copied from the request's parameters, compatibility left 'unverified', and "
         "the prepared-database projection available or unavailable with its failure; available means only that the "
         "kept preparation facts meet the manifest's contract, never that compatibility rose or an integrity check "
         "was run"),
        ("tools/blast_database_inspection.py", "builds the inspection and integrity results the forms check"),
        ("tools/sequence_homology_evidence_blast_database_extraction.py",
         "builds the extraction: rows keyed by output and row number, joined to selectors by stated association"),
    ),
    "leads_to": (
        ("forms/lessons/sequence_homology_evidence_blast_utility_contracts/blast_utility_schema_for_version/"
         "a_new_kind_of_record_joins_a_closed_family_as_new_branches_and_the_old_ones_stay_exact.py",
         "how the later families of requests and results were joined to this one without changing the old branches, "
         "and the variant named by a field that is the other design"),
        ("forms/lessons/sequence_homology_evidence_blast_utility_contracts/validate_blast_utility_record/"
         "shape_first_then_the_record_checked_against_itself.py",
         "the two steps every record of this file goes through: a closed shape, then the record against itself"),
        ("forms/lessons/sequence_homology_evidence_blast_utility_contracts/validate_blast_utility_record/"
         "a_wrong_form_is_refused_and_a_fault_in_the_data_is_kept_as_a_coded_issue.py",
         "why a fault of the caller raises here while a fault of the program is kept in the result as failures and checks"),
        ("forms/lessons/protein_conservation_result_contracts/validate_conservation_selection/"
         "a_part_says_how_it_stands_to_the_whole_and_claims_the_whole_only_on_evidence_in_the_same_record.py",
         "the extraction's complete_selection, the integrity scope and the 'validated' built database: a claim of "
         "the whole carried only with its evidence"),
        ("forms/lessons/sequence_homology_evidence_blast_utility_contracts/validate_blast_utility_record/"
         "a_contract_kept_as_one_copy_for_each_kind_of_evidence_is_the_same_code_bound_to_that_kinds_own_modules.py",
         "why each kind of evidence keeps its own copy of this file"),
        ("forms/lessons/native_hmmer_contracts/validate_native_hmmer_job/"
         "a_job_for_an_outside_program_is_closed_on_every_side_and_its_files_follow_a_table_by_program_and_mode.py",
         "the job that binds this request to real files, among the other job forms for outside programs"),
        ("readers/lessons/hmmer_native_result_views/validate_native_hmmer_result_selector/"
         "a_receiver_picks_families_rows_and_measures_in_a_closed_selector_refused_unless_the_run_behind_it_could_hold_them.py",
         "the reader's side of the table: what may be asked of a kept result depends on the request it answers; "
         "the utility selector is mapped there among the other selectors"),
    ),
}
