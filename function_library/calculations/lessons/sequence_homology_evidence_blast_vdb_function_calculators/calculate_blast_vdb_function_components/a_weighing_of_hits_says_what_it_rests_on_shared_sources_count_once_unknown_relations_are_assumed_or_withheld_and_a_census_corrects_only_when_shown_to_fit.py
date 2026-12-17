LESSON = {'topic': 'A weighing of hits shows what it rests on instead of assuming it: hits that are one sequence or '
          'share a source count once, relations that are not known are either weighed as separate with that '
          'assumption written or withheld, a function is corrected for how common it is only against a '
          'census shown to describe this search, and each stratum says whether everything it rests on held',
 'use_when': 'weighing what a list of hits says when many hits repeat one thing (one sequence under several '
             'names, several sequences from one sample, features of one parent sequence, sources declared '
             'dependent), when the facts that say which hits share a source may be unknown for some, when a '
             "label's weight should account for how often it occurs in the searched collection and the "
             'correction needs that collection enumerated and proved, and when a later reader must know '
             'whether the hit list was cut short or its metadata incomplete',
 'files': ('task.py',),
 'says': 'The weighing of the functions a hit list carries (the lesson it leads back to) rests on three '
         'things that a saved sheet may or may not show: which hits are one source, whether every relation '
         'needed for that is known, and, for a corrected weight, a census of the searched collection. Each '
         'is either shown by the sheet or said in the result, never filled in. The model chooses what to do '
         "with each; the stratum's status and its issues say what held.\n"
         '\n'
         "Hits that are one source count once. The model's 'grouping_model' chooses the group. "
         "'target_duplicates_only': a group is one distinct target identity (a sequence, or a feature of "
         'one, with its digest); every alignment and alias of that target is in it and a function takes the '
         'best score among them, so the same sequence found twice is one vote; a hit with no target identity '
         'is in no group. It needs nothing about where the sequences came from; the relations the sheet '
         'holds are still measured and returned in dependency_measurements and listed as kept and not used. '
         "'known_source_blocks': targets are joined, by union of every stated relation, into a connected "
         'block when the sheet shows they are dependent: one origin sample (only where that relation is '
         'available), features of one parent sequence (in a census, only where a full-member proof shows the '
         'parent), or a supplied dependency record naming them together. The block is the group, so it '
         'counts at most once however many of its targets were hit (but when it joins a target with no '
         'function whose unknown bucket scores above every assigned function: the weighing lesson says how '
         "its functions can then count more than once), and the result names 'source_block_mass_cap'. Whole "
         "sequences and features are never joined (the code's comment: they never share a cap budget). The "
         'first is the grouping that asks only for the sequences; the second is for where the sources of the '
         'hits are known well enough to say which are one.\n'
         '\n'
         'When relations are not known. A target whose sample relation is not available, or a dependency '
         'record that cannot be resolved to targets of the sheet or was not qualified, leaves its block '
         "unknown; an issue 'dependency_unknown' names them under either grouping. Under "
         'target_duplicates_only no relation is used, so the status is not lowered. Under '
         "known_source_blocks the model's 'unknown_source_dependency' decides: 'qualify_separate' weighs "
         "those targets as separate groups, gives the stratum status 'partial' and adds the assumption "
         "'unknown_dependency_separate', so the weight comes with what it assumed written beside it; "
         "'withhold_weights' empties every derived number of the stratum with 'dependency_unknown', status "
         "'unavailable', and keeps its counts, its groups and the best score of every function in every "
         'group, so no weight is given whose grouping is not known.\n'
         '\n'
         'A census corrects only when it was shown to fit. Beside the conditional weight, a stratum gets a '
         "representation-adjusted weight only when the model's census_selection names, for its exact scope "
         'and namespace, a census record of the sheet (a name that is not one raises '
         "'blast_vdb_function_census_selector_invalid'), and only when the reader of the sheet qualified "
         "that census as 'available'. A census is an enumeration of the searched collection from a source "
         'other than this search (the reader refuses a search as its own census): its entities, the '
         'functions each carries, the reported total, whether it is complete and paged to the end, and '
         "proofs of each member's identity. Its entities are grouped by the same model as the hits; an "
         'observed hit is mapped onto a census entity only when it has eligible alignments, matches exactly '
         'one census entity by address and has the same target and parent identity; census entities the '
         "search did not return form groups but bring no alignments. Each function's mass is taken again "
         'over the census groups; its representation rate is its prior times that mass over the number of '
         'census groups that carry it; the rates normalised are the adjusted weight, in function mass per '
         'target unit or per dependence block. The count of groups with the function and the total are kept; '
         'the share of groups is given only when the enumeration is complete, paged to the end, its total '
         'equals the number of distinct entities listed and no identity proof conflicts, and otherwise is '
         "empty with 'census_partial' while the count stays. A correction that is made adds "
         "'complete_matching_census'. A census not selected leaves the corrected cells empty with "
         "'census_missing' and the stratum's status untouched; one selected but not usable leaves them empty "
         "with the census's own reason and makes the stratum 'partial'. Under known_source_blocks a census "
         "whose own relations are unknown makes no correction under 'withhold_weights', and under "
         "'qualify_separate' corrects, makes the stratum 'partial' and adds 'unknown_dependency_separate'. A "
         'function with no grouped census count drops the correction for the stratum with '
         "'census_function_missing' or 'census_zero_conflict' (the code's comment: the reader normally "
         "catches this first); the stratum's status and the assumption 'complete_matching_census' were set "
         'before this check and stay as they were, and only the issue says the correction was dropped. Every '
         'census, used or not, is described in census_results by its counts, completeness and issues.\n'
         '\n'
         'Whether the hit list and its metadata held. The weights are conditional on the hits the report '
         "kept, and the result always says so ('conditional_on_retained_output'). The report counts as "
         'complete only when the program exited normally, the producer says it is complete, no hit limit and '
         'no alignment limit was asked for, the hit array is there, the search carries no issue, the count '
         "of hits equals the hits kept, in the JSON form every hit's alignments are all kept, and the saved "
         "base measurement is neither unavailable nor incompatible; otherwise 'native_output_partial'. The "
         'metadata is complete only when every entity has eligible alignments, no origin is unknown, every '
         'eligible entity has a function in the namespace, and every observation and assignment link is '
         "qualified. A stratum is 'complete' when the report, the metadata, (under known_source_blocks) the "
         "relations and any selected census all held, 'partial' when any did not, with the numbers still "
         "made and the issues naming what failed; 'no_eligible_functions' when hits exist but none carries a "
         "function; 'no_reported_hits' with true zeros when the search found nothing; 'unavailable' or "
         "'incompatible', with every derived number emptied as 'base_source_unavailable' or "
         "'base_source_conflict', when the saved base measurement was missing or in conflict. The whole "
         "result takes the base status first, then 'no_eligible_functions' if no stratum has a function, "
         "'complete' if all are, 'unavailable' or 'incompatible' if all are one of those, and 'partial' "
         'otherwise.\n'
         '\n'
         'The three files are one code: they differ only in which reader checks the sheet. No fixed number '
         'is here: the scopes, the relations a sheet can state and the two groupings are the form of the '
         'data and of the model, blocks are made by union with no cut, and every census count is the '
         "census's own.",
 'shows': 'import function_library.calculations.sequence_homology_evidence_blast_vdb_function_calculators as '
          'm\n'
          '\n'
          'def entity(key, digest, sample):\n'
          '    return dict(entity_key=key, target_identity=dict(assignment_scope="whole_sequence", '
          'sha256=digest),\n'
          '                address=dict(assignment_scope="whole_sequence", accession=key), '
          'parent_sequence_identity=None,\n'
          '                sample_relation_status="available" if sample else "unknown", '
          'origin_sample_keys=[sample] if sample else [])\n'
          '\n'
          'hits = [entity("a", "d1", "s1"), entity("a_alias", "d1", "s1"), entity("b", "d2", "s1"), '
          'entity("c", "d3", None)]\n'
          'none = lambda entity, sample: []\n'
          'by_target = m._partition(hits, [], grouping="target_duplicates_only", sources=none)\n'
          'by_source = m._partition(hits, [], grouping="known_source_blocks", sources=none)\n'
          '# the same sequence under two names is one group under either grouping\n'
          'assert len(by_target["units"]) == 3 and len(by_target["groups"]) == 3\n'
          '# two sequences from one sample are one block only when the model joins sources\n'
          'assert len(by_source["groups"]) == 2\n'
          "# a hit whose sample is not known is kept apart and named, for the model's policy to decide\n"
          'assert by_source["unknown_samples"] == ["c"]\n'
          '# a share of a census is given only when the census is complete; the count stays either way\n'
          'assert m._fraction(3, 12, True)["value"] == 0.25\n'
          'partial = m._fraction(3, 12, False, "census_partial")\n'
          'assert partial["value"] is None and partial["numerator"] == 3 and partial["unavailable_reason"] '
          '== "blast_vdb_function_census_partial"\n',
 'runs': 'python',
 'seen_in': (('calculations/sequence_homology_evidence_blast_vdb_function_calculators.py',
              '_partition makes the target units, the relation edges, the sample groups and the blocks; '
              '_census_result groups a census by the same model, decides whether it is complete and maps the '
              'hits onto it; _report_complete tells whether the hit list was cut; _stratum applies the '
              'policy for unknown relations, makes the corrected weight and sets the status; the end of '
              'calculate_blast_vdb_function_components sets the status of the whole and the assumptions'),
             ('calculations/evolutionary_history_evidence_blast_vdb_function_calculators.py',
              'the same code line for line; only the sheet is checked by the reader of evolutionary history '
              'evidence'),
             ('calculations/gene_context_evidence_blast_vdb_function_calculators.py',
              'the same code line for line; only the sheet is checked by the reader of gene context '
              'evidence'),
             ('readers/sequence_homology_evidence_blast_vdb_function_inputs.py',
              'where each relation comes from and is qualified (the sample origins of each entity, the '
              'dependency records, each stating one of same original molecule, same library, same study or '
              'declared dependent) and where each census is given its status and issues before the weighing '
              'reads them')),
 'leads_to': (('calculations/lessons/sequence_homology_evidence_blast_vdb_function_calculators/calculate_blast_vdb_function_components/the_functions_a_hit_list_carries_are_weighed_by_their_best_score_in_each_group_under_a_model_handed_in_beside_the_saved_sheet.py',
               'the weighing these groups, policies and census serve, and the model record that chooses '
               'them'),
              ('readers/lessons/sequence_homology_evidence_native_blast_vdb_function_metadata/populate_native_blast_vdb_function_sheets/a_function_reaches_a_searchs_function_sheet_from_the_databases_own_feature_records_or_from_a_supply_whose_scope_is_declared_and_supply_never_decides_whether_the_evidence_exists.py',
               'what a census or a dependency record must show to be qualified, and why a search cannot be '
               'its own census'),
              ('calculations/lessons/sequence_homology_evidence_blast_vdb_calculators/calculate_blast_vdb_components/a_hit_is_tied_to_a_member_a_sample_a_feature_a_sequence_or_an_organism_only_through_a_stated_link_and_a_tie_that_would_need_a_guess_is_reported_unavailable.py',
               'how a hit joins a sequence group or a sample only through a stated link, the relations the '
               'groupings here are made from'))}
