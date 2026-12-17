LESSON = {'topic': 'From the overall total across experiments to one signed contribution for one proposed annotation: '
          'tanh(total / 2) of a complete sum of natural-log evidence ratios, from exactly one current total, '
          'withheld (never zero) unless every experiment it sums is tied to the target by a direct, current '
          'assessment; and the variation that looks only at the assessments the Episode was passed',
 'use_when': 'turning a total of evidence measured on several experiments into a signed value from -1 to 1 '
             'for a claim about one target, so that it can be combined with other kinds of evidence, where '
             'opposition must count as well as support, an incomplete total must not stand in, and evidence '
             'measured on something else may count only through a link someone assessed directly; deciding '
             'whether that link may be found in everything the store holds or only in what the Episode was '
             'given',
 'files': ('credit.py', 'task.py'),
 'with': ('LiteratureA105AggregationRepository',),
 'seen_in': (('literature/evolutionary_history_evidence_literature_aggregation_storage.py',
              'annotation_contribution and current_annotation_cells on the class, and '
              'direct_target_application over every assessment the store lists: the whole path from the '
              'current total to the bound contribution'),
             ('literature/experimental_activity_evidence_literature_aggregation_storage.py',
              'direct_target_application over context.received_record_refs only'),
             ('literature/evolutionary_history_evidence_literature_aggregation.py',
              'annotation_scalar: the index, and the checks that only a complete log-evidence-ratio overall '
              'is mapped; this copy is the one annotation_contribution imports'),
             ('literature/experimental_activity_evidence_literature_aggregation.py',
              'the same annotation_scalar'),
             ('literature/literature_assay_contribution.py',
              '_result, require_attribution and bind_contribution: the record of the index, its withholding, '
              'and what it is bound to'),
             ('literature/literature_annotation_scalar.py',
              'the same _number, _result, require_attribution and bind_contribution, from which the '
              "experimental copy's annotation_scalar takes its record"),
             ('records/evolutionary_history_evidence_component_assessment_dependencies.py',
              'assessment_dependencies: whether an assessment is retired (superseded by a later revision or '
              'an explicit correction) among the references it is given; the module docstring: never '
              'substitute a newer claim or inspect an unreceived assessment'),
             ('records/experimental_activity_evidence_component_assessment_dependencies.py',
              'the same assessment_dependencies, with the same scope field; what counts as received is what '
              'the caller passes as known'),
             ('literature/evolutionary_history_evidence_literature_sheet_updates.py',
              'current_scoring_sheets: which saved totals are current, read by current_annotation_cells'),
             ('grading/native_correspondence.py',
              'NativeCorrespondenceScoring.annotation_contribution: the same question answered for another '
              'kind of evidence')),
 'leads_to': (('grading/lessons/contribution/correspondence_scalar/what_correspondence_contributes_to_one_proposed_annotation.py',
               'the one-sided form of the same record for evidence that can only support, where not '
               'measured, a measured zero and evidence not shown to apply are kept apart'),
              ('literature/lessons/literature_axis_output/axis_output/one_bounded_signed_score_for_a_candidate_with_unknown_kept_apart_from_zero_and_its_credit_read_apart.py',
               'the record the index travels in: support, opposition, a measured zero and unknown kept '
               'apart'),
              ('literature/lessons/experimental_activity_evidence_literature_aggregation/aggregate_a105/a_total_across_graded_experiments_is_declared_arithmetic_over_the_one_cell_the_parent_chose_for_each.py',
               'how the overall total this starts from is made, and when it is complete'),
              ('literature/lessons/evolutionary_history_evidence_literature_sheet_updates/publication/keeping_sheets_current_the_same_question_the_rebuilt_total_the_read_back_and_who_keeps_custody.py',
               'which saved totals count as current'),
              ('records/lessons/sequence_homology_evidence_component_assessment_dependencies/assessment_transfer/one_status_per_link_folded_into_the_one_a_contribution_carries_and_absence_is_never_invalidation.py',
               'the same four states of a link between a measurement and a proposed claim, and how many '
               'links fold into the one state a contribution carries without absence ever counting against '
               'the claim'),
              ('findings/lessons/finding_validity/FindingValidity/what_still_stands_is_worked_out_from_revisions_and_correction_links_never_stored_as_a_flag.py',
               "how a later revision or an explicit correction is worked out from the records' links, chains "
               'included, which is what makes an assessment retired here')),
 'says': 'Point. annotation_contribution(store, context, target=, annotation=, scope=, comparison_ref=None, '
         'selection=None) gives back one signed contribution of the experimental evidence to one proposed '
         'annotation. Its value is tanh(overall / 2) of the one current overall total for that claim, made '
         'only from a complete overall that sums natural-log evidence ratios, and it is withheld (null, '
         'unavailable, direction unknown; never zero) unless every experiment that total sums is tied to the '
         'target by a direct, current assessment. Nothing carries evidence from one thing to another by a '
         'rule of transfer: the docstring of direct_target_application says these are the current direct '
         'experiment-to-target links with no invented transfer kernel, and that of require_attribution that '
         'an unresolved source-to-target application cannot support or refute the target.\n'
         '1. Exactly one current total. current_annotation_cells takes the overall cells of the current '
         'final sheets: when current_scoring_sheets names totals of this axis, the overall cells of those '
         'whose status is current, so a superseded total is not offered; otherwise the overall cell of every '
         'held total. It reads every held total first in either case (project_cells over held_sheet_refs), '
         'so a held total that fails its strict read makes the call raise. It keeps the cells whose claim is '
         'the annotation and, when given, the comparison and the one sheet selected. With none left the '
         'value is unavailable (no_received_current_final_cell_for_this_question); with several it is '
         'unavailable too (multiple_current_axis_questions_require_explicit_sheet_selection), with the '
         'sheets listed. The code never takes the larger or the more favourable of several current totals '
         'and never blends totals made under different conditions: the caller names the sheet.\n'
         '2. The index. annotation_scalar(cell) raises ValueError for a cell that is not a mapping, whose '
         'component is not overall, whose value is not a finite number, or that is complete but not '
         'dimensionless or whose only source component is not source_log_evidence_ratio. A complete cell '
         'gives tanh(value / 2); a partial or unavailable one gives the same record with no value, direction '
         'unknown and the reason complete_axis_log_evidence_ratio_unavailable, so a partial subtotal is '
         'never mapped. The index is taken after the experiments are summed, so negative and positive log '
         'ratios both enter and the index can be negative, opposing the annotation; a native rate, a '
         'precision or a partial total is no substitute. Its record says it is a defined index, not a '
         'probability that the function holds. The measurement families turn their own natural-log ratios '
         'into a signed index for each source the same way (tanh(score / 2) in the kinetic, rate, binding '
         'interaction and activity calculations), so such an index has one scale wherever it is made.\n'
         '3. The link to the target. direct_target_application(store, context, cell, target, scope=None) '
         "looks at the assessments of the cell's claim whose finding is about the target and whose "
         "observation names one of the cell's experiments (as a subject, a source subject or a dependency). "
         'Each is sorted: a withdrawn finding gives withdrawn; an incomparable applicability gives invalid; '
         'a retired one (superseded by a later revision or an explicit correction) is passed over, tying '
         'nothing and setting no state, though it is listed among the links consulted; one with no '
         'dependency record, or whose extent rests on a context allocation, is unresolved; for the rest, the '
         "records it needs (the observation's source and dependencies, its conditions and assumptions, those "
         "of its finding's qualification) must be in hand or be subjects of the problem, and when a scope is "
         'given its written extent must contain it, otherwise it is unresolved and what is missing is listed '
         'as needed. One that passes is established and ties its experiments. The result is established only '
         'when there are experiments and every one is tied; a total is never applied on the strength of some '
         'of its experiments. Otherwise the status is withdrawn when the only state met was withdrawn, '
         'invalid when it was only invalid, and unresolved in every other case, no assessment at all '
         'included, with the one missing input a105_direct_target_experiment_application_unresolved, the '
         'records still needed, the links consulted and the states met.\n'
         '4. Withholding. If the saved request of the total does not contain the requested scope, the link '
         'is made unresolved with received_axis_result_does_not_cover_requested_scope. require_attribution '
         'then withdraws the value when the link has any missing input, keeping the measured numbers '
         'readable among its native inputs, and bind_contribution names the annotation, the subject, the '
         'scope, the link and the source sheet. A value not shown to be about this target is held back '
         'rather than counted as zero, since a zero would be a measurement.\n'
         'The variation: where the assessments come from. The two direct_target_application functions take '
         'the same steps and differ in one thing. The evolutionary copy goes through every assessment its '
         'store lists and counts as known whatever the store holds. The experimental copy goes only through '
         'context.received_record_refs, the references the Episode was passed: the observation must be among '
         'them, the records an assessment needs must be received or be subjects of the problem, and its '
         'assessment_dependencies looks for later revisions and corrections among the received records '
         'alone, so a revision the Episode was not passed leaves the assessment current for this decision. '
         'The evolutionary copy of the dependencies module states the rule in its docstring: never '
         'substitute a newer claim or inspect an unreceived assessment. Use the experimental form where the '
         'store behind the Episode holds more than the Episode was given and the decision may rest only on '
         'what it was given; use the evolutionary form where the store lists exactly what the Episode may '
         'use. Only the evolutionary copy has annotation_contribution, which calls its own '
         'direct_target_application; the two annotation_scalar functions are the same code.\n'
         'Fixed numbers: the 2 in tanh(total / 2) maps a natural-log evidence ratio onto (-1, 1); it is the '
         "scoring code's convention and no decision of an Episode turns on it. details_limit 0 and "
         'details_offset 0 are page bounds of the detail rows (none are handed back unless asked for). The '
         'scope of direct_target_application is optional and without it the extent is not tested; '
         'annotation_contribution always passes one.'}
