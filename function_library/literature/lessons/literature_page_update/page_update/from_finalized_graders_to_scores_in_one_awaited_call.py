LESSON = {'topic': "One awaited call takes a document's finalized graders and the sheet so far to converted results, "
          'rows, the main sheet, the scores and the credit: each kind reached through one table of '
          'converters, each class through its own direction function, each named molecule identified once, '
          "and a result reaching a row only where who was measured is the claim's target and what was asked "
          'is relevant',
 'use_when': 'laying out where raw measurements of many kinds become a score and a credit for one or more '
             'claims, and at which level that grading happens; writing the one step that updates a '
             'persistent sheet from new evidence without holding any store; turning one measured experiment '
             'into evidence for several claims, where an experiment may be about another molecule or test '
             'another relation and must then neither support nor oppose; tying a name found in a text to a '
             'reference record by an expensive lookup and comparison before a result about it can count',
 'files': ('task.py', 'credit.py'),
 'says': 'page_update(sheet_state, graders, claims, target_sequence_refs, resolve_subject, '
         'subject_closeness) is the whole scoring of one document, awaited: finalized graders and the '
         "subscoring sheet's states before this document go in; the new states, the completed rows, the main "
         'sheet, the axis records, the credit and the scores of each candidate, and the controlled features '
         'of each row come out. It holds no store and writes nothing: only the two functions it is handed '
         "reach outside (one resolves a molecule's name to a reference record, one awaits a sequence "
         'comparison), and saving what it returns belongs to the step that calls it. It is one call because '
         'one experiment never spans documents, so a grader is complete where its document is held; updating '
         'the subscoring sheet there updates the main sheet, the scores and the credit in the same step, the '
         'children that read passages only extract, and the levels above only receive numbers and compute '
         'nothing.\n'
         'What goes in. graders is a list of items, each a FINALIZED grader with the leaf records of its '
         "members beside it, because the grader holds only its members' references and this function reads "
         'no store; an item whose finding says the source holds no applicable experiment is skipped. claims '
         'is {candidate reference: claim}, each claim exactly a predicate, a subject and a partner or none, '
         "and target_sequence_refs names for each claim the record holding the target's sequence, or None. "
         "From the claims it derives each candidate's target (its subject, normalized) and the classes it "
         "commissions: every class whose list of predicates holds the claim's predicate, so one predicate "
         "can commission several classes ('catalyzes' commissions four: activity rate, endpoint conversion, "
         'product distribution and reaction coupling). sheet_state holds the rows as stored, without weight, '
         'resolution or credit: those are recomputed from the held results on every call.\n'
         'Each kind through one table. For each grader its members are joined into one record '
         "(merged_record), then the kind's grader states the facts and judges no number (GRADERS[kind]) and "
         "the kind's converter judges them onto its class's sheet (CONVERTERS[kind], every converter taking "
         "the one argument its grader returned). Both tables are keyed by the kind's name, so nothing in "
         'page_update knows what any kind measures: 82 kinds in six classes (26 ligand binding, 19 activity '
         'rate, 10 transport response, 10 endpoint conversion, 9 product distribution, 8 reaction coupling), '
         'their converters named convert_<kind> except convert_trp for trp_quenching and convert_alpha for '
         'alphascreen. A new kind adds its grader, its converter and its two table entries; its class '
         '(CLASS_OF_EXPERIMENT_TYPE) says which sheet its result goes on.\n'
         'Who was measured and what was asked: both are needed. For each claim, one result is made from each '
         'converted grader, and two separate questions decide whether it bears on the claim, because a '
         'result can be about the right molecule and test the wrong relation, or test the right relation of '
         "another molecule. Relevance asks what was asked: irrelevant if this kind cannot test the claim's "
         "predicate; relevant if the claim names no partner, or the experiment's partner is the claim's, or "
         'the experiment reached the claim by the partner route of a symmetric predicate; irrelevant if the '
         "experiment's partner is another molecule; unresolved if it names no partner although an "
         'interaction or an effect was measured, and irrelevant if it names none and measured neither. The '
         'target match asks who was measured: not stated when the grader states no target; when the assayed '
         'molecule was identified, the sequence decides (same at the exact sequence, related below it); when '
         'it was not, the names decide (equal names, or the partner route of a symmetric predicate, same; '
         'other names different). A result is on the row, and so can score, only when the target match is '
         'same or related and the relevance is relevant or unresolved. Every other result is still made and '
         'validated, with direction unknown and no log ratio or effect support, and is then left out when '
         'the rows are built: it supports nothing, opposes nothing and is held in no sheet state.\n'
         'Identification only where it can matter, each question once. The assayed molecule is identified '
         'for a claim only when the grader states a target and the experiment is not irrelevant to the '
         'claim; any other result gets the unidentified record (unresolved, no record, no closeness). The '
         "molecule identified is the record's target, or its partner when the partner is the claim's subject "
         'on the partner route, read with the name (in its comparable form, without a fused tag), '
         'identifier, database and organism the grader states. Within one call, each distinct name question '
         'is resolved once and each distinct pair of records is compared once, so the graders and claims '
         'that ask the same thing share one lookup and one comparison. When a name resolves to several '
         'records, the closeness of each candidate that has a sequence is measured and the closest carries '
         'the result (its record, sequence, closeness and comparison); an earlier candidate keeps a tie, and '
         'the number of candidates is kept on the result as a fact that lowers nothing. With no target '
         'sequence to compare with, or no candidate with a sequence, no closeness is measured and the names '
         'decide who was measured. The closeness then scales the result smoothly through '
         "identified_closeness: it multiplies the result's weight and, as the best over the row's results, "
         "the row's resolution, so a result about a protein that could not be tied to a sequence counts for "
         'little and is never cut off.\n'
         'Direction by class, only for a result on the row. The direction and the log ratio are worked out '
         "by the class's function, not by kind, because each class hands over its effect in its own anchor: "
         "ligand binding uses the plain direction_and_ratio; activity rate is also given the enzyme's stated "
         'molar mass that each activity-rate converter carries (or None), which the ends of an anchor stated '
         'as specific activity need; transport response, endpoint conversion, product distribution and '
         'reaction coupling each have their own function that needs nothing beyond the converted result, '
         'since no end of their anchors depends on a mass. A new class needs its own direction function, its '
         'place in this choice and a list of predicates so that a claim can commission it.\n'
         "What a result keeps. Its reference is a hash of the grader's and the claim's references, so the "
         'same grader for the same claim always makes the same result and a repeat changes nothing in the '
         'row state. It keeps the weight of this one result (row_weight over its criteria, scaled by the '
         'standing), the converted effect with its variance and unit when a point effect was measured, the '
         'references of the preparations, surface, source and dataset, the subject fields of the '
         'identification, and the quote support of the field that fixed the direction when the direction is '
         "known. A scored result's target is the claim's subject even when it reached the claim by the "
         'partner route, because every result of a row must name one target and the row and its score are '
         "about the claim's subject; an unscored result keeps the record's own target, normalized, or none.\n"
         'Rows, main sheet, axis. The results on the row are grouped by class and candidate and merged into '
         'the prior state (merge_row_state); each row is completed with its weight over all held results, '
         'its resolution, and a credit that is the change of resolution from the prior row (credit_change; a '
         'first fill starts from 0). The prior main sheet is rebuilt from the prior states, since the page '
         'holds none: each prior row completed with credit 0 and given its own reference as source; because '
         "a row's reference is a hash of its member results' references, merge_main carries an unchanged row "
         'with credit 0 and rebuilds a changed one with the change of its resolution. Each row handed to '
         'merge_main is stamped with the dataset and the source its results share, only when all of them '
         'share one non-null value, so rows resting on one dataset or source are counted as one unit in the '
         'axis and a mixed row stands alone. axis_output then gives each candidate its score channel and its '
         'credit channel, and row_features the controlled features that go up with them.\n'
         'Which states to hand in. A grader whose members grew has a new reference, so its results are new '
         'and would be held beside the earlier ones. A caller that updates more than once on one document '
         'therefore hands in, each time, the states it was given and all the records regrouped, never the '
         "states its last update returned; the page's update_sheet does so, and its latest update is the "
         "page's whole result.\n"
         "Fixed numbers. The only number set here is the 24 hexadecimal characters of a result's reference, "
         'which are only its length as an identifier. The numbers this call passes through sit inside '
         "scoring code and no decision of an Episode turns on them: the standing's floor (0.05) and the "
         'closeness from which a protein is the exact sequence (0.99, a label only, every number scaling '
         'with the closeness itself) are expert-review settings of literature_target. Anything out of shape '
         'raises and nothing is repaired: a grader not finalized or of an unknown kind, member records that '
         'are not its members, a predicate no class lists, a subject that is not a molecule name, target '
         'references that do not match the claims, a sheet state under the wrong key.',
 'seen_in': (('literature/literature_page_update.py',
              'page_update: the whole flow; CONVERTERS: the table by kind; _results_of_grader: one result '
              'per claim, relevance then identification then target match, direction by class only when on '
              'the row; _identifier: the two caches and the closest candidate; _stamp and _prior_main_row: '
              'what merge_main is handed'),
             ('literature/literature_grader_record.py',
              "merged_record: a grader's members joined into one record"),
             ('literature/literature_populated_grader.py',
              'GRADERS: the grader of each kind, which states facts and judges no number'),
             ('literature/literature_*_converter.py',
              "one converter per kind, all of one form: convert_<kind>(grade) puts the kind on its class's "
              'sheet; the activity-rate converters also carry enzyme_mass_g_per_mol'),
             ('literature/literature_row_contract.py',
              'CLASS_OF_EXPERIMENT_TYPE and CLAIM_PREDICATES_BY_CLASS (the class of each kind, the '
              'predicates each class answers); TARGET_MATCH_ON_ROW, RELEVANCE_ON_ROW and on_row; '
              'SKIPPED_GRADER; validate_result'),
             ('literature/literature_relevance.py', 'relevance: what was asked, against the claim'),
             ('literature/literature_target.py',
              'target_match, assayed_molecule and is_partner_route: who was measured; identified_closeness, '
              'SUBJECT_UNIDENTIFIED_STANDING and EXACT_SEQUENCE_CLOSENESS: the standing, 0.05 + 0.95 x '
              'closeness and 0.05 when the subject could not be identified, so the floor is the same as a '
              'resolved record of closeness 0 and there is no step between the two'),
             ('literature/literature_subject_resolution.py',
              'resolve_subject: the first function handed in, a name to a record or to several candidates'),
             ('literature/literature_subject_closeness.py',
              "subject_closeness: the second, the awaited sequence comparison of a record with the target's"),
             ('literature/literature_direction.py',
              'direction_and_ratio: the plain direction function, used for ligand binding'),
             ('literature/literature_activity_direction.py',
              "activity_direction_and_ratio: given the enzyme's molar mass as well"),
             ('literature/literature_transport_response_direction.py',
              'transport_direction_and_ratio: the converted result alone'),
             ('literature/literature_endpoint_conversion_direction.py',
              'endpoint_direction_and_ratio: the converted result alone'),
             ('literature/literature_product_distribution_direction.py',
              'product_distribution_direction_and_ratio: the converted result alone'),
             ('literature/literature_reaction_coupling_direction.py',
              'coupling_direction_and_ratio: the converted result alone'),
             ('literature/literature_row.py',
              'group_by_candidate (results not on the row left out, one target per row), merge_row_state (a '
              'repeat changes nothing) and complete_row'),
             ('literature/literature_resolution.py',
              'row_weight, row_resolution and credit_change: the weight the score reads and the resolution '
              'the credit reads, both scaled by the standing'),
             ('literature/literature_main_sheet.py',
              'merge_main: one row per commissioned class, an unchanged row known by its content address, '
              'the stamps turned into a dependence unit'),
             ('literature/literature_axis_output.py',
              "axis_output: each candidate's score channel and credit channel from the main sheet"),
             ('literature/literature_sheet_features.py', 'row_features: the controlled features of each row'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/task.py',
              'update_sheet: the one caller; it regroups all records, finalizes the graders, hands in the '
              'states the page was given, binds the two functions to its store and context, saves each state '
              'and hands up only references, scores, the credit channel and the features')),
 'leads_to': (('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/from_a_raw_result_to_a_score_grader_subscoring_sheet_scoring_sheet.py',
               "the path from a raw result to a score that this call is the page's whole step of"),
              ('literature/lessons/literature_identity/group_leaf_records/records_of_one_experiment_are_grouped_by_what_both_state_and_merged_without_picking.py',
               'how the graders handed in are formed: records grouped into one grader per experiment, '
               'regrouped from the same base at every update, and merged without picking'),
              ('literature/lessons/literature_populated_grader/literature_populated_grader/a_grader_for_each_kind_records_facts_and_judges_no_number.py',
               'what the grader of each kind states of an experiment before its converter judges it'),
              ('literature/lessons/experimental_activity_evidence_literature_assay_grading/grade_assay/a_converter_puts_one_kind_onto_the_common_sheet_of_its_class.py',
               'what one converter does for its kind'),
              ('literature/lessons/literature_target/target_match/whether_a_result_bears_on_a_claim_is_two_questions_who_was_measured_and_what_was_asked_and_a_missing_link_is_graded_not_dropped.py',
               'the two checks that decide whether a result is on the row, who was measured and what was '
               'asked, with the partner route of a relation that holds both ways'),
              ('literature/lessons/literature_subject_closeness/closeness_of_features/how_close_the_assayed_protein_is_to_the_target_is_measured_from_what_the_paper_gives_and_scales_its_standing_never_gating.py',
               'the standing the closeness becomes, and why a floor and not zero'),
              ('literature/lessons/literature_direction/direction_and_ratio/a_measured_result_supports_by_where_its_best_determined_quantity_sits_on_its_own_scale_and_only_a_stated_non_detection_opposes.py',
               'how a direction and its strength are worked out'),
              ('literature/lessons/literature_row/merge_row_state/a_row_is_rebuilt_from_all_it_holds_and_named_by_its_content_so_its_credit_is_the_change_of_its_resolution.py',
               'how the results are merged into the row state, and why a repeat earns exactly zero credit'),
              ('literature/lessons/literature_axis_output/axis_output/one_bounded_signed_score_for_a_candidate_with_unknown_kept_apart_from_zero_and_its_credit_read_apart.py',
               'how the credit and the score of a candidate are read from the main sheet'))}
