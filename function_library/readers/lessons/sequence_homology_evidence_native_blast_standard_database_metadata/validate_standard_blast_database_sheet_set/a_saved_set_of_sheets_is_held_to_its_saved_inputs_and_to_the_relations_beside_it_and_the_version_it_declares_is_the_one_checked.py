LESSON = {'topic': 'A saved set of sheets is held to its saved inputs and to the relations beside it, and the version '
          'a sheet declares is the version that is checked, never one guessed from its fields',
 'use_when': 'accepting a saved set of calculation inputs that was built from a prepared record, where each '
             'part (the bindings, the qualified metadata, the sheets) was made by a different step, they '
             'must still agree with each other and with the originals, and a sheet may be of one of several '
             'declared versions',
 'files': ('task.py',),
 'says': 'validate_standard_blast_database_sheet_set(value) returns a copy of the saved set or raises '
         'ValueError with a stable code. It first validates the prepared record the set carries (see the '
         "lesson on the saved record) and requires that the collection's invocation, the saved profile "
         'sheets and the saved results of parsing the metadata are those of that record. The collection must '
         'be the closed report collection with no search key twice, and there must be exactly one sheet, one '
         'binding result and one metadata result for each of its searches, each for the same search key as '
         'its search.\n'
         '\n'
         'For each search: the binding result and the metadata result are checked by their own validators '
         "(see the lesson on those); the binding of the binding result, when there is one, is the sheet's "
         "search binding, and when there is none the sheet's search binding is the all-null placeholder; the "
         'sheet has exactly the fields of its declared version (the plain version, the version with record '
         'locators, or the population version, which has the associations too) and is checked by the '
         "sequence-database calculation's own validator for that version. The comment of the code says why: "
         'the saved declared version is authoritative; never redispatch by fields. A sheet is judged by the '
         'version it says it is, and one whose fields would fit another version is not quietly taken for it. '
         "The sheet's report source must be the captured original report of the search (with the source "
         'reference added exactly in the population version); its query binding must equal the query binding '
         'derived again from the prepared record; and every part of the sheet that holds metadata (reference '
         'metadata, description bindings, sequence identity bindings, target, database profile and '
         'population associations) must equal that of the metadata result.\n'
         '\n'
         'Then the relations of the search are checked against the saved originals, without populating any '
         'row (the docstring of that check). A binding, when there is one, needs the original report to be '
         "available, its database identity to be the job's, the report's database name to be allowed, the "
         "database's custody relation to be 'available' and its program context to equal the context "
         "resolved again; its origin is 'supplied' only when the binding equals the one supplied row and "
         "'derived' only when none was supplied and its provenance is the sealed record's request. The "
         'metadata result must hold exactly the reference rows the valid payloads give for this search (none '
         'when the original report is not available), each equal to its original but for the functions '
         'emptied of a feature-scoped row; each description binding must be one the originals allow, with '
         'its index moved by the rows before it; each sequence identity binding must have an available proof '
         'equal to it; the database profile must be the one profile the originals give or none; the '
         'population associations must be present exactly when a population payload names the search; and '
         'the target must be the one original row, for the operand the search itself carries (its operand '
         'binding).\n'
         '\n'
         'Circumstance: use a check of this kind where a set is made of results of several steps and each '
         'step could have been run on a different version of its inputs: the relations are checked against '
         'the originals in one place, so a saved set whose bindings, metadata and sheets do not come from '
         'one prepared record does not pass. It checks what the saved set says against what is saved beside '
         'it and does not run the steps again.\n'
         '\n'
         'Fixed values: none that an Episode decides; the names of the three sheet versions and the closed '
         'sets of fields are the form of the record.',
 'seen_in': (('readers/*_evidence_native_blast_standard_database_metadata.py',
              'validate_standard_blast_database_sheet_set is the function; '
              '_validate_saved_sequence_relations checks the relations of each search; the same in the three '
              'kinds of evidence'),
             ('calculations/*_evidence_blast_sequence_database.py',
              'the validator of the sheet for its declared version (_validate) is called, not a dispatch by '
              'fields')),
 'leads_to': (('readers/lessons/sequence_homology_evidence_native_blast_standard_database_metadata/validate_standard_blast_database_prepared_inputs/a_saved_record_is_accepted_only_when_every_row_in_it_is_shown_to_come_from_the_originals_it_also_holds_with_nothing_read_and_nothing_rebuilt.py',
               'The check of the prepared record this one begins with, which shows that every saved row '
               'comes from the originals the record holds.'),
              ('readers/lessons/sequence_homology_evidence_native_blast_standard_database_metadata/validate_standard_blast_database_binding_result/a_saved_result_that_may_say_unavailable_is_held_to_one_closed_shape_and_to_what_its_status_requires_and_refuses_with_one_named_error.py',
               'The validators of the binding result and of the metadata result that this one calls for each '
               'search, and what each status requires of its content.'),
              ('readers/lessons/sequence_homology_evidence_native_blast_database_metadata/prepare_native_blast_database_inputs/supplied_facts_about_a_search_enter_through_a_table_of_kinds_and_a_closed_shape_are_lowered_to_captured_bytes_and_each_keeps_a_status.py',
               'How the set is made: one sequence-database sheet for every search, with an all-null binding '
               'where nothing was tied, from rows merged with a disagreement dropped on both sides.'),
              ('calculations/lessons/sequence_homology_evidence_blast_sequence_database/populate_blast_sequence_database_sheet/what_is_kept_of_a_search_lets_it_be_checked_again_the_rows_are_read_again_from_the_kept_bytes_and_a_saved_binding_is_checked_from_its_own_parts.py',
               'The three versions of the sequence-database sheet and the validator for each, which this '
               'check calls by the version a sheet declares.'))}
