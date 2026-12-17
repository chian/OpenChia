LESSON = {'topic': "A saved result that may say 'unavailable' is held to one closed shape and to what its status "
          'requires of its content, and it refuses with one named error, never with an error of the language',
 'use_when': 'writing the check of a saved result that carries a status (available, unavailable, '
             'incompatible) beside its content, so that a result that says it is available without the '
             'content, or holds content while saying it is not, is refused; and where a malformed saved '
             'structure must be refused with a stable code',
 'files': ('task.py',),
 'says': 'Two validators of the results made for each search, with the same build. '
         'validate_standard_blast_database_binding_result(value) checks the result of the tie of a search to '
         'its database: exactly the fields binding, status, origin, input pointers and issues; the status is '
         "one of 'available', 'unavailable' and 'incompatible'; the origin is none, 'derived' or 'supplied'; "
         "and the relation between them: the binding is present exactly when the status is 'available', and "
         "the origin is present exactly when the status is 'available'. A binding that is present has "
         "exactly its fields, a valid search key, the stage 'sequence_database' with no biological round, a "
         "provenance of a source and a pointer, a database identity that passes the form's schema of one, "
         'and a profile key that is none or text. validate_standard_blast_sequence_metadata_result(value) '
         'checks the qualified metadata of a search: exactly its fields (and, only when present, the '
         'population associations, which go through the closed check of the tools module); the pointers; '
         'every reference row field by field (non-empty identifier namespace, accession and source, a '
         'pointer, a taxon none or at least 1, an origin of plain values, functions with a function, '
         'evidence and a source, an assembly with exactly its fields); every description binding and every '
         'sequence identity binding with exactly its fields, for this search key, with no repeats, and a '
         "description binding's metadata index inside the reference rows; for a sequence identity binding "
         "the kind 'full_sequence_digest', the algorithm sha256, a digest of 64 lowercase hexadecimal "
         "characters, the molecule 'aa' or 'nt', a length of at least 1, and a group that is 'sha256:' "
         'followed by the digest; the target and the database profile each none or with exactly their fields '
         '(a count unit of unique sequences or sequence groups, a total of at least 1 and counts that are '
         'not negative).\n'
         '\n'
         "Issues in either result are held to two namespaces: the form's own codes, with their closed "
         'fields, and the public metadata codes of the payload check, with theirs; any other code is '
         'refused. A result of the wrong shape is not allowed to escape as a Python error: the validators '
         'are wrapped so that a missing key, a bad index or a wrong type is refused with '
         "'native_blast_standard_database_saved_structure_invalid'.\n"
         '\n'
         'These validators check shape and what the status requires; they re-derive nothing. That the saved '
         'result is the one the originals give is the work of the validator of the set of sheets (see '
         'leads_to). A binding and an unavailable status that cannot both be present is the point: the form '
         "lets a step say 'could not tie this' and still requires that saying to be exact.\n"
         '\n'
         'Fixed values: the sha256 form, the sets of statuses, origins, molecules and count units are the '
         'form of the record; no decision of an Episode turns on them.',
 'seen_in': (('readers/*_evidence_native_blast_standard_database_metadata.py',
              'validate_standard_blast_database_binding_result and '
              'validate_standard_blast_sequence_metadata_result are the functions, _saved_validator wraps '
              'them, _validate_link, _validate_reference and _validate_issues are the parts they share; the '
              'same in the three kinds of evidence'),
             ('forms/*_evidence_native_blast_standard_database_contracts.py',
              'DATABASE_IDENTITY_SCHEMA is the form of the database identity a binding holds'),
             ('tools/blast_database_population_associations.py',
              'validate_blast_database_population_context is the closed check the population associations go '
              'through')),
 'leads_to': (('readers/lessons/sequence_homology_evidence_native_blast_standard_database_metadata/validate_standard_blast_database_sheet_set/a_saved_set_of_sheets_is_held_to_its_saved_inputs_and_to_the_relations_beside_it_and_the_version_it_declares_is_the_one_checked.py',
               'The check that asks whether a saved result is the one the originals give, which these shape '
               'checks leave to it.'),
              ('readers/lessons/sequence_homology_evidence_native_blast_standard_database_metadata/derive_standard_blast_database_search_binding/a_supplied_identity_or_tie_binds_only_when_bytes_read_again_agree_or_code_derives_the_same_tie_and_is_kept_as_a_row_with_its_status.py',
               'The step that makes the binding result, and what makes a tie available, unavailable or '
               'incompatible.'),
              ('readers/lessons/sequence_homology_evidence_native_blast_standard_database_metadata/qualify_standard_blast_sequence_metadata/a_function_recorded_for_a_feature_is_not_carried_as_the_function_of_the_whole_reference_and_scope_is_read_only_from_declared_fields.py',
               "The step that makes the qualified metadata result, including why a feature-scoped row's "
               'functions are emptied.')),
 'with': ('validate_standard_blast_sequence_metadata_result',)}
