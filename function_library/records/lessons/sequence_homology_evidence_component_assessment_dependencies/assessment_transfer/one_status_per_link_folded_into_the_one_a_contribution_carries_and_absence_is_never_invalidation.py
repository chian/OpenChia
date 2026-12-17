LESSON = {'topic': 'Each link between a measurement and a proposed claim gets one of four statuses, established, '
          'withdrawn, invalid or unresolved, and many links fold into the one a contribution carries: '
          'established when any link is, withdrawn or invalid only when every link is, and no link at all is '
          'unresolved, never invalid',
 'use_when': 'scoring a proposed claim from measurements that were assessed against it, where a measurement '
             'may count only through a link that was received, still stands, applies and is shown for the '
             'positions asked about; reporting beside a value whether the evidence behind it was shown to '
             'apply; keeping what could not be shown apart from what was found not to apply, and listing the '
             'records still needed',
 'files': ('task.py', 'credit.py'),
 'with': ('annotation_assessments', 'assessment_details'),
 'says': 'The point: what could not be shown is never turned into evidence against the claim. Only the '
         "assessor's own word makes a link count against: invalid when it wrote applicability "
         "'incomparable', withdrawn when it withdrew its finding. Everything the Episode cannot show is "
         'unresolved, and the summary says which inputs are missing and which records would settle it. The '
         "docstring of the fold says it summarizes declared links 'without turning absence into "
         "invalidation'.\n"
         'One status per link. annotation_assessments(store, known_record_refs, annotation, subject, scope) '
         "gives one row for each assessment of the proposed annotation that is the store's current revision "
         'and was received, whose observation was received too (an unreceived observation cannot identify a '
         'measurement), names the subject and came from a tool or was extracted from a source. The status is '
         'the first that holds: withdrawn (assessment_withdrawn); unresolved (assessment_not_current) when '
         'assessment_dependencies finds it retired by a received revision or correction; invalid '
         '(assessment_explicitly_incomparable); unresolved (assessment_dependencies_not_received) when '
         "records it rests on were not received (the observation's source, dependencies and source subjects, "
         "the annotation's contexts, the conditions and assumptions of the assessment and of its finding's "
         'qualification; needed_refs lists them); otherwise established. An established link is then tested '
         "for its positions: the extent the assessment was written for is mapped to the subject's own "
         "positions and cut to the scope's; with no positions left, or an extent resting on a context "
         'allocation (which, the record form says, creates no molecular measurement or sequence mapping), it '
         'becomes unresolved (assessment_native_extent_unavailable). Each row carries the observation, the '
         'relation, the applicability, the conditions and assumptions, the qualification, the positions and '
         'the original extent. The lookup chooses nothing: which measurements count and in which direction '
         "is the caller's.\n"
         'The fold. assessment_transfer(rows, *, missing=()) is established if any row is; withdrawn if '
         'every row is withdrawn; invalid if every row is invalid; otherwise unresolved, which takes in a '
         "mix of the three and the case of no rows. It lists missing_inputs (the caller's and every row's), "
         'needed_refs, link_refs and the distinct statuses met, and keeps listing what the rows that did not '
         'establish are missing even when another row did, so a reader sees what a further received record '
         'would add. assessment_details(rows, references) gives, for the named assessments, the conditions, '
         'assumptions, qualification, applicability and relation: why each link was admitted, kept beside '
         'the value.\n'
         'The path. grading/native_correspondence.py _annotation_measurements keeps the rows whose '
         'observation is a received native search and takes the positions of only those that are established '
         'and strengthen, merged per observation; annotation_contribution scores the native evidence over '
         'those positions alone and binds assessment_transfer of every kept row, established or not, to the '
         'value as its transfer, with assessment_details for each source contribution. One established link '
         'makes the status established, and the value beside it is scored only over the positions the '
         'established links show. read_details, given an assignment, first resolves the annotation with '
         'assigned_annotation and selects its positions through the same rows.\n'
         'The variation, and when to want it. direct_target_application of the literature storages decides '
         'the same kind of question for a cell that sums several selected experiments, with two adjustments. '
         'It folds by every item: established only when every selected experiment is tied by an established '
         "link, and the cell's value is a sum over them all. And it passes over a retired link, setting no "
         'state, where annotation_assessments keeps it as an unresolved row with assessment_not_current that '
         'is listed among the missing inputs. Fold by any link when the value is computed only from what the '
         'established links show; fold by every item when the value sums items each of which must apply.\n'
         'The copies. The copy for evolutionary history evidence holds the same annotation_assessments, '
         'assessment_transfer and assessment_details over its own geometry module (the mapping of an extent '
         'to positions); no file of the library calls them there. The copy for experimental activity '
         'evidence holds none of them, only assessment_dependencies: that evidence decides application '
         'through direct_target_application.\n'
         'Fixed numbers: none. Keeping only observations whose origin is tool or extracted is a filter '
         'inside the lookup that takes no decision from an Episode.',
 'shows': 'from function_library.records.sequence_homology_evidence_component_assessment_dependencies import '
          'assessment_details, assessment_transfer\n'
          '\n'
          'def row(ref, status, missing=()):\n'
          "    return {'assessment_ref': ref, 'transfer_status': status, 'missing_inputs': list(missing), "
          "'needed_refs': [],\n"
          "            'condition_refs': [], 'assumption_refs': [], 'qualification': None,\n"
          "            'applicability': 'direct', 'relation': 'strengthens'}\n"
          '\n'
          "rows = [row('a1', 'established'), row('a2', 'unresolved', ['assessment_not_current'])]\n"
          "assert assessment_transfer(rows)['status'] == 'established'\n"
          "assert assessment_transfer(rows)['missing_inputs'] == ['assessment_not_current']\n"
          "assert assessment_transfer([row('a3', 'invalid'), row('a4', 'withdrawn')])['status'] == "
          "'unresolved'\n"
          "assert assessment_transfer([row('a3', 'invalid')])['status'] == 'invalid'\n"
          "assert assessment_transfer([])['status'] == 'unresolved'\n"
          "assert [d['assessment_ref'] for d in assessment_details(rows, ['a2'])] == ['a2']",
 'runs': 'python',
 'seen_in': (('records/sequence_homology_evidence_component_assessment_dependencies.py',
              'annotation_assessments gives the status of each link, in order; assessment_transfer folds '
              'them; assessment_details keeps why each was admitted'),
             ('records/evolutionary_history_evidence_component_assessment_dependencies.py',
              'the same three functions over the geometry of evolutionary history evidence; no file of the '
              'library calls them'),
             ('records/experimental_activity_evidence_component_assessment_dependencies.py',
              'none of the three: only the test of whether an assessment is retired'),
             ('grading/native_correspondence.py',
              '_annotation_measurements keeps established, strengthening rows and their positions; '
              'annotation_contribution scores over those positions and binds the folded status to the value; '
              'read_details with an assignment selects its positions through the same rows'),
             ('records/experimental_activity_evidence_domain.py',
              'extent_basis of the assessment form: context_allocation creates no molecular measurement or '
              'sequence mapping, which is why such a link is not shown for positions'),
             ('literature/evolutionary_history_evidence_literature_aggregation_storage.py',
              'direct_target_application: the fold by every selected experiment, and a retired link passed '
              'over'),
             ('literature/experimental_activity_evidence_literature_aggregation_storage.py',
              'direct_target_application: the same fold, over the assessments the Episode received')),
 'leads_to': (('findings/lessons/finding_validity/FindingValidity/what_still_stands_is_worked_out_from_revisions_and_correction_links_never_stored_as_a_flag.py',
               'how a link is found retired: received revisions and explicit corrections, followed through '
               'chains'),
              ('grading/lessons/contribution/correspondence_scalar/what_correspondence_contributes_to_one_proposed_annotation.py',
               'where the folded status is attached to the value as its transfer, what is done with a value '
               'whose evidence is not shown to apply, and how the sheet is read only over the selected '
               'positions'),
              ('literature/lessons/evolutionary_history_evidence_literature_aggregation_storage/direct_target_application/a_total_counts_for_a_proposed_annotation_only_as_a_bounded_signed_index_and_only_through_direct_current_links.py',
               'the lesson of the fold by every item: how a total across experiments becomes one signed '
               'index for the claim, withheld and never zero unless every experiment is tied by a direct, '
               'current link'),
              ('records/lessons/sequence_homology_evidence_component_assessment_dependencies/assigned_annotation/a_named_annotation_is_resolved_only_if_it_was_received.py',
               'how the proposed annotation this lookup is given is resolved from an assignment, only if it '
               'was received'))}
