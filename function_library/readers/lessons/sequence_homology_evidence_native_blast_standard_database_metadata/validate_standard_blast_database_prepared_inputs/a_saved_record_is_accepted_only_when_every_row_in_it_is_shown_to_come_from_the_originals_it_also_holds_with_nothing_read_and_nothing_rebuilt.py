LESSON = {'topic': 'A saved record of prepared inputs is accepted only when every row in it is shown to come from the '
          'originals the record also holds, with nothing read from outside and nothing rebuilt by running '
          'the maker again',
 'use_when': 'checking, later and elsewhere, a record that was saved after a long preparation and that a '
             'calculation will rely on, where the record may have been edited or may be stale, the originals '
             'it was made from are kept inside it, and the check must need no file, no network and no second '
             'preparation',
 'files': ('task.py',),
 'says': 'validate_standard_blast_database_prepared_inputs(value) returns a copy of the saved prepared '
         "record, or raises ValueError('native_blast_standard_database_<code>') at the first thing that "
         'cannot be shown. Its docstring: validate saved detached inputs and the original attempt without '
         'I/O. It never calls the preparation again; it asks of each saved row whether the originals saved '
         'beside it can give that row.\n'
         '\n'
         'What is checked, in the order of the code. (1) The record has exactly the closed set of fields, '
         'its schema name, and lists where lists belong; every issue is in one of the two namespaces the '
         'form knows. Each source relation has its closed fields, one of the five kinds (attempt, database, '
         'subject, profile master, metadata) and one of the three statuses; a metadata relation carries no '
         'value; an available subject relation holds a snapshot and a sequence that agree in alphabet, '
         'length and sha256; a profile master that is complete has its length and column mapping consistent. '
         '(2) The job is read from the saved request and validated again; the one available attempt relation '
         'holds a sealed record that is validated again against that job and the saved attempt identity; the '
         "saved request equals the request compiled from the job; the invocation's context equals what this "
         'form fixes (the program, database mode, hpc resource, the query kind, sequence references); the '
         'effective options equal the options checked again from the job; and the completion equals what the '
         "sealed record's process and failures give. (3) Query records are closed rows with a unique "
         '(artifact, ordinal), their sequence ASCII with the stated length and sha256, and a subject '
         "reference exactly when the status is 'available'. (4) Every captured and received file that is "
         "'available' has bytes (from the saved hexadecimal) of the catalog's size and sha256, and its saved "
         'decoded JSON is what those bytes decode to; one that is not available holds no content.\n'
         '\n'
         "Then the record's own saved bytes are used as if they were handed in (the same checked-bytes "
         'object the preparation uses is built from them), and: each metadata result is checked (an invalid '
         'or unsupported one has no normalized form; a valid one has a payload that passes its closed schema '
         'and equals the decoded bytes of its source, a map of normalized pointers to original pointers that '
         'covers every normalized unit exactly once, every normalized document equal to the original '
         'declaration resolved again, and every normalized unit equal to its original slot except where the '
         "form's explicit address substitutions put a captured artifact key, a source reference, a profile "
         'key or a database identity in place of a declared output key, document key or database key; native '
         'records, evidence and origin stay literal JSON); each saved profile sheet is tied to its captured '
         'source, its text equals the bytes and its profile keys are the canonical text of its artifact key '
         'and ordinal; each full-sequence proof row is checked again (see the lesson on proofs); each query '
         'record is tied to the captured query file, to its one received subject and to the one original '
         'relation that names it; each operand equals its query record; and each database relation equals '
         "the job's database with the captured manifest, and 'available' needs the manifest equal to the "
         "job's and every file check verified. A population payload's retained source records are checked "
         'against the sealed record and the resolved documents.\n'
         '\n'
         'A saved structure of the wrong shape (a missing key, an index out of range, the wrong type) does '
         'not escape as a Python error: the validator is wrapped so that it refuses with '
         "'native_blast_standard_database_saved_structure_invalid'.\n"
         '\n'
         'Circumstance: the preparation reads many files and joins many facts, and its record is what every '
         'later step relies on. Checking the record by narrower, independent rules against the originals it '
         "holds (the code's words: 'check saved normalized values against original slots, without a parser'; "
         "'check existing rows against saved originals, without populating any row') means a row edited by "
         'hand, dropped, or kept from another run does not pass, and nothing outside the record is needed. '
         'The population associations of the same reader are checked by the other route, by rebuilding them '
         'from the originals (see leads_to).\n'
         '\n'
         'Fixed values: none that an Episode decides; the closed sets of keys and statuses are the form of '
         'the record.',
 'seen_in': (('readers/*_evidence_native_blast_standard_database_metadata.py',
              'validate_standard_blast_database_prepared_inputs is the function; _validate_saved_metadata, '
              '_validate_pssm_sources and _validate_saved_proofs check the parts; _check_lowered says what a '
              'normalized unit may differ in from its original slot; the same in the three kinds of '
              'evidence'),
             ('forms/*_evidence_native_blast_standard_database_contracts.py',
              'validate_standard_blast_database_job, validate_standard_blast_database_bundle, '
              'requested_job_from_standard_blast_database and validate_standard_blast_database_options are '
              'called again on the saved job and sealed record'),
             ('readers/*_evidence_native_blast_database_metadata.py',
              'metadata_schema_registry and the closed payload schemas the saved payloads are checked '
              'against'),
             ('readers/*_evidence_native_blast_database_population_metadata.py',
              '_validate_retained_records checks the saved source records of a population payload')),
 'leads_to': (('readers/lessons/sequence_homology_evidence_native_blast_standard_database_metadata/prepare_standard_blast_database_inputs/a_search_is_prepared_from_bytes_handed_in_and_a_sealed_attempt_checked_against_an_outside_identity_and_every_supplied_fact_keeps_a_status.py',
               'The preparation whose record this checks: what each row means, and which faults refuse at '
               'once and which are kept with a status.'),
              ('readers/lessons/sequence_homology_evidence_native_blast_standard_database_metadata/validate_standard_blast_database_sheet_set/a_saved_set_of_sheets_is_held_to_its_saved_inputs_and_to_the_relations_beside_it_and_the_version_it_declares_is_the_one_checked.py',
               'The next check, on the set of sheets built on this record, which begins by running this one '
               'and then holds each sheet and binding to the originals.'),
              ('readers/lessons/sequence_homology_evidence_native_blast_database_population_metadata/extract_native_blast_database_population_associations/a_stated_population_is_carried_as_two_addresses_and_tied_to_the_searched_database_only_when_every_record_of_it_agrees.py',
               'The other route the same reader takes for its population records: a saved tie checked by '
               'building it again from the originals kept whole.'),
              ('readers/lessons/sequence_homology_evidence_native_blast_standard_database_metadata/derive_standard_blast_database_search_binding/a_supplied_identity_or_tie_binds_only_when_bytes_read_again_agree_or_code_derives_the_same_tie_and_is_kept_as_a_row_with_its_status.py',
               'How the query records and proof rows checked here were made at preparation, and what each of '
               'their statuses means.'))}
