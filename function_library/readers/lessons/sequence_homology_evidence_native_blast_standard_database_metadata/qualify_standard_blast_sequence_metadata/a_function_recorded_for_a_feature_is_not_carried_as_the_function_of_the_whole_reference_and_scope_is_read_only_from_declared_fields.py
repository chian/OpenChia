LESSON = {'topic': 'A function that a reference record gives for a feature of it is not carried as the function of '
          'the whole reference a search matched; the scope is read only from fields the record declares, '
          'never from its prose',
 'use_when': 'attaching what is known about a reference sequence (its function, taxon, assembly) to a hit of '
             'a whole-sequence similarity search, where some records state a function for a part of the '
             'sequence (a coding feature) and the hit is a statement about the whole sequence',
 'files': ('task.py',),
 'says': 'qualify_standard_blast_sequence_metadata(search, prepared_inputs=) joins, for one search, the '
         "facts supplied about its references: the reference metadata rows, the bindings from a hit's "
         'description to a row, the bindings of a hit to a proven full sequence, the profile of the '
         'database, and the target of the search. For each reference metadata row it calls _feature_scoped, '
         'and when the row is scoped to a feature and carries functions, the functions of the returned row '
         "are emptied and an issue ('feature_function_is_not_whole_reference_function', an unresolved "
         "relation, at the pointer of that row's functions) says so. Everything else of the row is kept: its "
         'identifier, source, taxon and lineage, origin, assembly and groups. So a taxon or an assembly of '
         'the record still reaches the calculation, and a function that belongs to a part does not.\n'
         '\n'
         'What counts as scoped is declared, not guessed. The docstring of the function: honor explicit '
         'scope declarations; never infer function from source prose. A row is scoped when its origin or its '
         "native record, as supplied, declares an assignment scope other than 'whole_sequence' (a missing "
         "scope is whole), an entity kind 'feature', a key 'CDS', or an entity whose kind is 'feature'. No "
         'text of a description, name or comment is read to decide it; a record that says nothing is taken '
         'as whole-sequence.\n'
         '\n'
         "Why: the issue's own name says it: a function of a feature is not the function of the whole "
         "reference, so it is not passed on as the reference's function, and the removal is recorded as an "
         'issue. The saved record is checked the same way: the validator of the saved record requires the '
         'functions of a saved row to be empty exactly where the original row is feature-scoped and equal to '
         "the original's otherwise.\n"
         '\n'
         'Circumstance: use this where function is carried from a database record onto a search hit and '
         'records of the database mix whole-sequence statements with statements about features. Where every '
         "record's function is about the whole sequence, nothing is removed and the rule costs nothing.\n"
         '\n'
         "Fixed values: 'whole_sequence', 'feature' and 'CDS' are values of the record's own declared "
         'fields, not thresholds; no decision of an Episode turns on them.',
 'seen_in': (('readers/*_evidence_native_blast_standard_database_metadata.py',
              '_feature_scoped decides the scope from declared fields; '
              'qualify_standard_blast_sequence_metadata empties the functions of a scoped row; '
              '_validate_saved_sequence_relations requires the same of a saved row; the same in the three '
              'kinds of evidence'),
             ('calculations/*_evidence_blast_sequence_database.py',
              'populate_blast_sequence_database_sheet takes the qualified rows into the sequence-database '
              'sheet')),
 'leads_to': (('readers/lessons/sequence_homology_evidence_native_blast_standard_database_metadata/derive_standard_blast_database_search_binding/a_supplied_identity_or_tie_binds_only_when_bytes_read_again_agree_or_code_derives_the_same_tie_and_is_kept_as_a_row_with_its_status.py',
               'The other half of the same qualifying step: which bindings of hits to full sequences it '
               'keeps, and how the organism of the query reaches a search only through a proven query tie.'),
              ('readers/lessons/sequence_homology_evidence_native_blast_database_metadata/prepare_native_blast_database_inputs/supplied_facts_about_a_search_enter_through_a_table_of_kinds_and_a_closed_shape_are_lowered_to_captured_bytes_and_each_keeps_a_status.py',
               'How the rows of several payloads are joined and a collision dropped on both sides, as the '
               'qualifying step does for the reference rows and sequence bindings.'),
              ('readers/lessons/sequence_homology_evidence_native_blast_vdb_function_metadata/populate_native_blast_vdb_function_sheets/a_function_reaches_a_searchs_function_sheet_from_the_databases_own_feature_records_or_from_a_supply_whose_scope_is_declared_and_supply_never_decides_whether_the_evidence_exists.py',
               "The same care for scope in an archive search: a function reaches a search's function sheet "
               "from the database's own feature records or from a supply whose scope is declared, and a "
               "feature's function is never read as the whole sequence's."),
              ('readers/lessons/sequence_homology_evidence_native_blast_standard_database_metadata/validate_standard_blast_database_sheet_set/a_saved_set_of_sheets_is_held_to_its_saved_inputs_and_to_the_relations_beside_it_and_the_version_it_declares_is_the_one_checked.py',
               "How the saved set of sheets is checked later, requiring a saved row's functions to be empty "
               'exactly where the original row is feature-scoped.'))}
