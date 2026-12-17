LESSON = {'topic': 'A saved layered sheet is proved by recomputing every dependent fact from the original rows it '
          'saved and requiring equality, never by running its producer again',
 'use_when': 'accepting a saved record that was built in layers (original rows of a search, components '
             'calculated from them, then a layer of measurements and qualifications on top) where it may '
             'have been edited, truncated or made by other code, and where the check must not re-read the '
             'outside files or run the whole producer again, must not change a stored value, and must refuse '
             'a sheet in which any saved fact is not what its own rows give',
 'files': ('task.py',),
 'says': 'validate_blast_vdb_function_sheet(sheet) returns a detached copy of the sheet, value for value, or '
         "raises ValueError('blast_vdb_function_<code>'): 'sheet_schema_invalid' when a part is missing or "
         "has other fields, 'reference_out_of_range' when a key, index or pointer does not lead to the row "
         "it names or does not agree with it, 'record_key_duplicate', 'record_fields_invalid', "
         "'finite_json_required'. Its docstring says what it does not do: it uses only fields already saved, "
         'including the original rows and the source proofs, it performs no parser, base-calculator or '
         'population call, and it does not change a stored number, qualification, order or pointer. It is '
         'the last step of populate_blast_vdb_function_sheet, is called again by the caller that gathers '
         'sheets for each search, and is the first thing the calculator that weighs functions does with a '
         'sheet it is given, so a sheet that was edited after it was made is refused where it is used.\n'
         '\n'
         'How it proves each layer. (1) The base sheet inside is checked by the base check. (2) The saved '
         'base components are checked against the original rows kept in the sheet and not against a new run: '
         "every saved source locator must be the pointer that the search's own key and the row's ordinals "
         'give (or the saved line numbers of a tabular report); each saved native alignment must equal the '
         "one in the saved native report; each alignment's columns are re-derived from the saved aligned "
         'query and reference texts (the column relationship, the position interval of every column walked '
         'from the reported start and end, the frame and its phase, and that the number of aligned symbols '
         'times the symbol width equals the span); the saved translation map is rebuilt by translating the '
         "feature's saved bases in the stated genetic code and strand and compared codon by codon; the saved "
         "membership and sample groups are re-derived with the base's pure relation joins and compared (the "
         "module's own words: derived sample labels cannot become their own source of authority); saved "
         'numbers must carry their unit, status and reason in one consistent form, ratios must be numerator '
         'over denominator, and the weight model of the base must say that none is defined. Components of an '
         'earlier form that have no span fields are not asked for them, and their numeric cells are checked '
         'for type only, without recalculating them. (3) The literal assignments that the metadata writes '
         'must each be present, with their sources, in the saved assignment records. (4) Each saved entity '
         "is rebuilt from the sheet's own rows and must equal what was saved, and the set of entities must "
         'be exactly the set of members and features bound. (5) Each saved link result is recomputed from '
         'the assignment, dependency or census it is for and must equal what was saved, with the input '
         'pointer that names that record. (6) Each saved observation must point to an original alignment '
         "that the entity's hits contain, and must equal the measurements and issues that the same measuring "
         'function gives for the entity, alignment and assignment; an observation with no function must be '
         "available; the entity's list of eligible alignments must be exactly those alignments for which an "
         'observation with no function exists and for which the measurement can be made without an issue; '
         'and an assignment that has exactly one record at an address must have an observation for every '
         "alignment of every hit bound there. (7) The sheet's list of issues must equal the distinct union "
         "of the base's, the literal extraction's and every saved row's own, so that every upstream "
         'qualification and every local one stays visible and nothing is added from nowhere.\n'
         '\n'
         'The same functions that made the sheet are the ones that check it (the entity context, the '
         'measuring of an alignment, the issues of an assignment, a census or a dependency), not a second '
         'written description of them. What differs from running the producer again is what is not repeated: '
         'no native bytes are parsed, the base calculator is not run, and nothing is chosen anew.\n'
         '\n'
         'Fixed values: none that takes a decision from an Episode. Everything is exact equality of saved '
         'against rederived values, with no tolerance, the symbol widths 1 and 3, frames of -3 to 3 and '
         'codon starts 1 to 3 being the form of the data.',
 'seen_in': (('readers/evolutionary_history_evidence_blast_vdb_function_inputs.py',
              'the copy for evolutionary history evidence: the same check; its saved-membership step reuses '
              "that kind's base calculator joins (_members, _samples)"),
             ('readers/gene_context_evidence_blast_vdb_function_inputs.py',
              'the copy for gene context evidence: the same check; its saved-membership step reuses that '
              "kind's base calculator joins (_members, _samples)"),
             ('readers/sequence_homology_evidence_blast_vdb_function_inputs.py',
              '_saved_base proves the base layer, _saved_columns the alignment columns, _saved_translation '
              'the codon map, _saved_membership_and_samples the groups; the body of '
              'validate_blast_vdb_function_sheet proves entities, links and observations'),
             ('calculations/sequence_homology_evidence_blast_vdb_function_calculators.py',
              'calculate_blast_vdb_function_components validates the sheet before reading it'),
             ('readers/sequence_homology_evidence_native_blast_vdb_function_metadata.py',
              "calls populate and then validate for each search, and leaves that search's unit out when "
              'either raises')),
 'leads_to': (('readers/lessons/blast_hsp_site_inputs/validate_blast_hsp_column_sheet/a_saved_sheet_carries_its_inputs_and_is_made_again_from_them_and_refused_unless_identical.py',
               'The plainer form of the same trust, for a sheet made by one deterministic reader: it is made '
               "again whole from its saved inputs and compared, and the refusal can tell 'cannot be made "
               "again' from 'made again differently'."),
              ('readers/lessons/sequence_homology_evidence_blast_vdb_function_inputs/populate_blast_vdb_function_sheet/a_hit_is_attributed_to_a_function_only_by_measuring_the_original_alignment_against_the_target_and_keeping_each_failed_relation_as_a_named_reason.py',
               'The producer whose measuring functions this check calls again, and what each issue and '
               'qualification it recomputes means.'),
              ('calculations/lessons/sequence_homology_evidence_blast_vdb_function_calculators/calculate_blast_vdb_function_components/the_functions_a_hit_list_carries_are_weighed_by_their_best_score_in_each_group_under_a_model_handed_in_beside_the_saved_sheet.py',
               'The calculator that runs this check first on every sheet it is given and then weighs '
               'functions only from the observations qualified as available.'),
              ('readers/lessons/sequence_homology_evidence_native_blast_vdb_function_metadata/populate_native_blast_vdb_function_sheets/a_function_reaches_a_searchs_function_sheet_from_the_databases_own_feature_records_or_from_a_supply_whose_scope_is_declared_and_supply_never_decides_whether_the_evidence_exists.py',
               "The whole path from the database's own feature records and supplied payloads to one function "
               'sheet for each search, at whose end every sheet made is run through this check.'))}
