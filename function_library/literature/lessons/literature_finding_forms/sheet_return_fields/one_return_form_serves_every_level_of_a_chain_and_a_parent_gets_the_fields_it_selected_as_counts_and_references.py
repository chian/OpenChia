LESSON = {'topic': 'One return form serves every level of a chain: credit and the finding always, and the fields a '
          'parent may select filled only when it selects them, each a count, a yes or no or references; a '
          'level adds a field only where the level above acts on it, and a commission for one typed result '
          'is checked against what the return can carry before any work',
 'use_when': 'deciding what the Episodes of a chain hand up and how a parent asks for it: one return form '
             'shared by several levels, optional answers a parent selects when it commissions (references to '
             'continue the same work, sources worth following, what was already examined), counts that sum '
             'up many graded records without pooling them, and a commission that asks for one typed result '
             'whose credit is counted',
 'files': ('messages/final_to_parent.py',
           'messages/msg_to_child.py',
           'messages/read_from_child.py',
           'messages/read_from_parent.py',
           'messages/internal_summary.py'),
 'with': ('sheet_finding_of',
          'lead_answer',
          'screening_answer',
          'examined_field',
          'return_fields',
          'finding_of'),
 'says': 'Point. sheet_return_fields() is the one return form of the chain page, web search, strategy and '
         "literature Episode. Two fields are always there: the Episode's credit, and the finding. Three are "
         "selectable (not required): the references of the saved sheet states, so the parent's next "
         'commission continues the same sheet; the leads answer; and the screening answer. The finding '
         '(sheet_finding_of) is the scores of each candidate (the candidate and its target, the status, '
         'support, opposition, net and the scalar tanh(net / 2) in [-1, 1]) and the features of each row of '
         'the sheet, each record with its null numbers dropped, and empty lists for a page that ran no '
         "update. The credit goes up as its own field and the row's resolution, which is the channel of the "
         'credit, is not in the finding, so the finding says what the evidence says and the credit says how '
         'productive the Episode was.\n'
         'How a parent asks and a child answers. The parent names the selectable fields it wants when it '
         'commissions (the selection its msg_to_child builds: the head asks its literature child for the '
         'sheet states and the leads; the literature Episode and the strategy ask for the sheet states, the '
         'examined articles and the leads; the web search asks the page for the sheet states and the leads), '
         'and each final_to_parent fills a selectable field only when the selection holds it. A selection '
         "the child's form does not declare fails the run where the child is built. The head's "
         'read_from_child takes the credit, the scores, the features, the sheet states, the lead references '
         'and the committed records, and computes nothing from them. The levels above the page hand up the '
         'scores and features of their latest child return that carried features, unchanged: nothing is '
         'combined or recomputed on the way up.\n'
         'Answers are counts and references, never the words found. lead_answer gives how many distinct '
         'sources were validated as relevant leads, and their references; the sources stay with the Episode '
         'that found them. screening_answer gives how many spans were examined and declared, with a source, '
         'to hold no applicable evidence, and a yes or no for whether those declarations cover every span '
         'the parent commissioned, which the count alone does not say. No field of either holds text a model '
         'wrote; the answers are small by what they carry, never by being cut. No Episode of the library '
         'fills the screening answer.\n'
         'Variation: a field added by the level that holds it, for the level that acts on it. The web search '
         'and the strategy extend the shared form by one field, {**sheet_return_fields(), EXAMINED: '
         'examined_field()}: a selectable list of the article sources their pages examined. The literature '
         'Episode gathers the lists of its strategy children and passes them to each later strategy run, and '
         'the strategy sends down every article it has examined or was given, so an article already examined '
         'is not offered again as a search result and is not fetched and read twice. The page does not '
         'return the field (the web search that commissioned it gave it its paper), and the literature '
         "Episode's own return leaves it out, so the list goes no higher than the level that uses it. The "
         'head of the chain is another adjustment: it declares the same finding form and the sheet states, '
         'adds the records it committed, and declares no leads or screening answer.\n'
         'Variation: a return of each graded record instead of scores already combined (return_fields and '
         'finding_of). Its finding lists the features of each current grading sheet and of each total across '
         'experiments, and carries counts worked out by code over the sheets of the commissioned assertion: '
         'the distinct experiments graded, the sheets, and the distinct experiments whose sheet has a '
         'conditional evidence ratio, with the number of spans declared to hold no applicable result. '
         "merged_sheet_features lists an Episode's own sheets and those its children returned side by side, "
         'one entry per sheet reference, the first seen kept (its own before the returned), so the same '
         'saved sheet reaching the parent by two routes counts once; an experiment graded twice is one '
         'experiment and two sheets. Nothing is pooled here: putting the experiments into one total is a '
         'step of its own, with its declared sum or maximum and its statement of what is missing, so a count '
         'never stands for a total. A designer wants this return where the parent needs each graded '
         'experiment and not a combined score. None of the Episodes of the library binds it.\n'
         'Variation: a commission that asks for one typed result. Where a parent commissions a child for one '
         'typed result whose credit is counted (a measurement from one passage, the grading of a list of '
         'experiments, the assembly of graded experiments into totals), the commission has one of three '
         'closed shapes (task_schema_variants), and required_source names the sheet the result must come '
         'from. Before any work, the commission is refused if that sheet is not among the sources of the '
         "parent's return contract, if the metrics or components asked for are not all offered by it, if its "
         'sources lie outside the page assigned, or if a screening span ends at or before its start '
         '(commissioned_task); and validate_commission refuses an experiment listed twice and a metric or '
         'component the assignment did not request. Nothing is repaired or defaulted: a wrong commission '
         'stops the work before it begins. The most such an Episode can earn is its credit unit times the '
         'number of experiments listed for a list of experiments, and one unit for the others, and it is '
         'stopped by a controller of the finite-target kind with that maximum as its target. The literature '
         'Episodes of the library take one kind of task only (sources worth reading) and do not carry these '
         'checks.\n'
         'Fixed numbers: none take a decision. tanh(net / 2) is the definition of the scalar; the lists of '
         'components, metrics and kinds of experiment, and the minimum of one item, are the closed '
         'vocabularies of the typed results.',
 'shows': 'from function_library.literature.literature_credit_policy import required_source, '
          'validate_commission\n'
          'from function_library.records.evolutionary_history_evidence_domain import ContractError\n'
          '\n'
          "assembly = {'kind': 'a105_assembly', 'metrics': ['overall']}\n"
          "print(required_source(assembly))                     # the sheet the parent's return must carry\n"
          "validate_commission(assembly, {'requested_a105_aggregation_components': ['overall', "
          "'validity']})\n"
          'for commission, assignment in ((assembly, {}),        # a metric the assignment did not request\n'
          "                               ({'kind': 'a105_experiments',\n"
          "                                 'experiments': [{'experiment_ref': 'e1'}, {'experiment_ref': "
          "'e1'}]}, {})):  # one experiment twice\n"
          '    try:\n'
          '        validate_commission(commission, assignment)\n'
          '    except ContractError as error:\n'
          "        print('refused before any work:', type(error).__name__)\n",
 'runs': 'python',
 'seen_in': (('literature/literature_finding_forms.py',
              'sheet_return_fields, SHEET_FINDING_FORM, SCORE_FORM and sheet_finding_of (null numbers '
              'dropped); LEAD_FORM, SCREENING_FORM, lead_answer and screening_answer; examined_field; '
              'return_fields, FINDING_FORM and finding_of'),
             ('literature/literature_sheet_features.py',
              'row_features: the features of each row the finding carries'),
             ('literature/literature_assay_grading_features.py',
              'merged_sheet_features (one entry per sheet, the first seen kept), assay_counts and '
              'COUNT_MEANINGS: the counts of the return of each graded record'),
             ('literature/literature_credit_policy.py',
              'task_schema_variants, required_source and validate_commission: the typed commission and its '
              'checks'),
             ('literature/literature_task_credit.py',
              "commissioned_task: the commission checked against the sources and components of the parent's "
              'return contract; _private_yield_controller: the finite target'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/messages/final_to_parent.py',
              'the page: the shared form as it is, the finding from its latest sheet update, the selected '
              'fields filled'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/messages/final_to_parent.py',
              'the web search: the shared form with the examined articles added'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/messages/final_to_parent.py',
              'the strategy: the same addition one level up'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/messages/final_to_parent.py',
              'the literature Episode: the shared form without the examined articles, which stop here'),
             ('episodes/gene_annotation/experimental_activity_evidence/messages/final_to_parent.py',
              'the head: the finding form and the sheet states, with the records it committed and no '
              'answers'),
             ('episodes/gene_annotation/experimental_activity_evidence/messages/msg_to_child.py',
              'the selection the head names for each of its children'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/messages/msg_to_child.py',
              'the literature Episode selects the sheet states, the examined articles and the leads, and '
              'sends down the articles already examined'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/messages/msg_to_child.py',
              'the strategy sends down every article it has examined or was given'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/messages/internal_summary.py',
              'the scores and features of the latest child return that carried features; the examined '
              'articles gathered'),
             ('episodes/gene_annotation/experimental_activity_evidence/messages/read_from_child.py',
              'what the head takes from a return, computing nothing from it'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/messages/read_from_parent.py',
              "the commission of the one task kind the library's literature Episodes take, read without the "
              'typed checks')),
 'leads_to': (('episodes/lessons/gene_annotation/what_passes_up_starts_at_the_parents_decision.py',
               "the general rule this return is one case of: what goes up is set by the parent's next "
               'decision'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/handing_up_the_latest_sheet_as_controlled_values.py',
               'the same return as the literature Episode hands it up, round after round'),
              ('literature/lessons/literature_sheet_features/row_features/what_is_handed_on_about_a_graded_record_is_a_table_of_features_read_by_code_each_validated_and_an_unknown_is_never_a_zero.py',
               'how the features in the finding are read by code from the graded record and checked, with an '
               'unknown never written as 0'),
              ('literature/lessons/experimental_activity_evidence_literature_aggregation/aggregate_a105/a_total_across_graded_experiments_is_declared_arithmetic_over_the_one_cell_the_parent_chose_for_each.py',
               'where graded experiments are put into one total by a declared rule, the result an assembly '
               'commission asks for'),
              ('literature/lessons/literature_task_credit/validate_yield_bindings/the_stop_follows_from_what_the_commissioned_answers_are.py',
               'the stop each kind of commissioned task is given, which follows from how many answers the '
               'commission can hold'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/from_a_paper_to_a_score_one_sheet_filled_where_the_evidence_is_whole.py',
               'the whole chain this return form travels up, from the page that fills the sheet to the claim '
               "tester's parent, and why only numbers, fixed words and references go up"))}
