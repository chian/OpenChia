LESSON = {'topic': 'Many results of one kind of evidence become one row in which evidence resting on one thing counts '
          'once: dependent results are one group whose mean counts, groups add, a check fails on the row if '
          'any result fails it, and effects pool only in one unit; one level up the same rule joins kinds '
          'that rest on one dataset or source',
 'use_when': 'turning many results of one kind of evidence about one candidate answer into one signed row, '
             'where several results may come from the same sample, the same preparation or the same data, '
             'some cannot be read for direction, and agreement from one source must not pass for agreement '
             'of several; adding rows of different kinds that may rest on the same data; pooling quality '
             'checks or measured values of several experiments',
 'files': ('task.py', 'credit.py'),
 'with': ('dependent', 'dependence_groups'),
 'says': 'Point. merge_row turns every result of one kind of evidence about one candidate into one row, by '
         'one rule: evidence resting on the same thing counts once. Dependent results form one group, a '
         'group gives the mean of its members, and independent groups add. The main sheet applies the same '
         'rule once more, between the rows of different kinds, with three adjustments (below). Use it '
         'wherever many measurements of one question arrive from sources that may share a sample or a '
         'dataset.\n'
         "Inside one kind (merge_row, dependent, dependence_groups). A result's magnitude is log_ratio x "
         'weight x effect_support, and only a known direction (supports, opposes, neutral) counts; an '
         'unknown direction adds 0. Two results are dependent when they are the same experiment; when either '
         'does not state its analyte or its immobilized preparation (an unknown preparation counts as shared '
         'with everything); when they share a stated preparation, surface or dataset; or when a preparation '
         'of one is a preparation of the other in the other role. A surface or dataset that is not stated '
         'links nothing, and the source document is no key here: two experiments of one paper on different '
         'preparations, surfaces and datasets are independent. The groups are the connected components of '
         'that relation, so dependence is transitive, and the results are put in result_ref order first, so '
         'the groups do not depend on the order of arrival. In a group, support is the sum of the supporting '
         "members' magnitudes and opposition the sum of the opposing members' magnitudes, each divided by "
         "the number of ALL members, so a member of unknown direction dilutes its group. The row's support "
         'and opposition are the sums over groups, and net is support minus opposition. Status keeps three '
         'cases apart: unknown when no group has a member with a known direction (support, opposition and '
         'net null, never 0); measured_zero when every known member is neutral (all three exactly 0.0: '
         'looked at, came to nothing); measured otherwise. The row counts experiments (distinct '
         'experiment_ref) and independent_groups, and stores independence_known, true when no member lacks a '
         "preparation reference; the row's resolution asks it as an open question, so a row whose results do "
         'not say what they rest on is less resolved.\n'
         'Quality checks are pooled strictly. Per check, results that say not_applicable are dropped (all '
         "dropped gives not_applicable); of the rest the row's verdict is conflicting if any result "
         'conflicts, supported only if every one supports, else unknown, and a result that does not give the '
         'check counts as unknown for it. Degrees are not combined: interpretation_degrees keeps each '
         "experiment's degree per check, and when the row is read for credit a supported check takes the "
         'least of them (WEIGHT_POOLED_DEGREE), so the weakest experiment limits it, as the verdict rule '
         "asks all to support. min_degree and mean_degree summarise every degree given. Each result's "
         'weight, which enters its magnitude, is scaled by how far its assayed protein is the target, and '
         "the row's subject fields (identified_closeness, and the record, sequence and closeness behind it) "
         'are those of its best identified member, the greatest identified_closeness, ties by the least '
         'result_ref.\n'
         'Measured effects pool only where one unit is shared: the variation by kind. For a class whose '
         'results all report one quantity in one declared unit (POOLED_UNIT_BY_CLASS: ligand binding in nM) '
         "the row carries a pooled effect. A group's effect is the mean of its members' effects, its "
         'variance the square of the mean of their standard deviations when every member has one; across '
         'groups it is the inverse-variance mean when every group has a variance above 0 (variance 1 over '
         'the sum of the weights, precision that sum), else the plain mean with variance and precision null, '
         'because a missing variance is never 0. relative_deviation is the pooled standard deviation over '
         'the absolute effect, null when there is no pooled variance or the effect is 0. For the classes of '
         'NOT_POOLED_CLASSES (rate, transport, conversion, product distribution, reaction coupling) the '
         'three are null: there the effect of a result is one of several quantities in different units, '
         'chosen per experiment, so no mean of them has a unit; in reaction coupling the quantities all read '
         'as a fraction, so a pooled fraction would pass a unit check and average numbers that do not mean '
         'the same thing. A designer wants this adjustment for any kind of evidence that reports a different '
         'quantity from one experiment to the next. A class with an effect and no declared unit raises, and '
         'so does a result in another unit; nothing is converted. The pooled figures are descriptive: '
         'support and opposition never read them, and relative_deviation is read into the finding features '
         'that go up.\n'
         'The row also carries qualitative_statements, for each of the three statements the number of '
         'distinct experiments stating it, and qualitative_support_refs, the distinct support references of '
         'results that state a detection or a non-detection (null when none): counts and references, no '
         "text. What reads the row takes the part it uses: merge_main the row's names (row_ref, sheet, "
         'assertion_ref, target_id) and the fields named below, row_resolution the checks with their '
         'degrees, the status, independence_known and identified_closeness, row_features the same names, the '
         'counts of experiments and groups, the signal (net, support, opposition), relative_deviation and '
         'the status. A statement already counts in the score: a result with a statement and no measured '
         'effect has the direction its statement fixes (detected supports, not detected opposes, not stated '
         'unknown), and validate_result refuses any other.\n'
         "One level up: the main sheet's row (merge_main), the variation. A main row copies the row's "
         'status, support, opposition, net, weight, resolution, experiments and independent_groups, and adds '
         "one mark, dependence_unit_ref: 'dataset:<ref>' when the row rests on one dataset, else "
         "'source:<ref>' when it rests on one source, else None. The page stamps dataset_ref and source_ref "
         'on the row it hands in only when every member result shares one non-null value; merge_main turns '
         'them into the mark and removes them before the row is validated, as they are no stored field. '
         'merge_main only marks; axis_output collapses: the rows of one unit give the mean of their support '
         'and of their opposition, and units add. Three things are adjusted from the rule inside a kind: the '
         'keys are the dataset, then the source, not the preparations; a row that names no single dataset or '
         'source is its own unit and adds, where inside a kind a result that does not state its preparation '
         "is joined to everything; and the unit's mean is over its rows of known status only, an unknown row "
         'never entering, where inside a kind a member of unknown direction stays in the divisor. Which to '
         'use turns on whether an unnamed base is most likely shared. Where the pieces are made the same way '
         '(results of one kind of evidence about one candidate), a piece that does not name its preparation '
         'most likely used the same one as the rest (one paper, one protein) and shares its error, so join '
         'it to everything and keep a member whose direction cannot be read in the divisor, as part of what '
         'that one base shows. Where the pieces are made by different methods (rows of different kinds of '
         'evidence), each is a different measurement with its own errors and only a dataset or source both '
         'name ties them, so let a piece that names neither stand alone and add, and leave a piece of '
         'unknown status out of the mean, as it says nothing about the claim. A row carried unchanged from '
         'the sheet before takes its mark from the stamps of this update; a prior row this update does not '
         'touch keeps the mark it had. Dependence is recorded on the row where it is known and applied in '
         'the one place that sums.\n'
         'Numbers. None is tuned: the mean inside a group, the sum across groups, the strict pooling of '
         'checks and the inverse-variance mean are the rule of the merge, and no choice of an Episode turns '
         'on them.',
 'shows': "def result(ref, experiment, analyte, direction='supports', **more):\n"
          "    base = {'result_ref': ref, 'experiment_ref': experiment, 'assertion_ref': 'a1', 'target_id': "
          "'hsp90', 'experiment_type': 'spr',\n"
          "            'sheet': 'ligand_binding', 'target_match': 'same', 'relevance': 'relevant', "
          "'direction': direction, 'log_ratio': 1.0,\n"
          "            'weight': 0.9, 'effect_support': 1.0, 'source_ref': 's1', 'dataset_ref': None, "
          "'measured_effect': None,\n"
          "            'effect_variance': None, 'effect_unit': None, 'analyte_preparation_ref': analyte,\n"
          "            'immobilized_preparation_ref': 'i-' + experiment, 'surface_ref': 'sf-' + experiment, "
          "'direction_field_support': 'direct',\n"
          "            'statement': None, 'statement_support_refs': None, 'subject_record_ref': 'rec', "
          "'subject_sequence_ref': 'seq',\n"
          "            'subject_resolution': 'database_id', 'subject_match_count': 1, 'subject_closeness': "
          "1.0, 'comparison_ref': 'cmp'}\n"
          '    base.update(more)\n'
          '    return base\n'
          'from function_library.literature.literature_row import complete_row, dependence_groups, '
          'merge_row\n'
          'from function_library.literature.literature_main_sheet import merge_main\n'
          '\n'
          "unread = dict(direction='unknown', log_ratio=None, effect_support=None, "
          "direction_field_support=None, statement='interaction_not_stated')\n"
          "against = dict(direction='opposes', statement='interaction_not_detected')\n"
          "results = [result('r1', 'e1', 'prep1', interpretations={'controls': {'status': 'supported', "
          "'degree': 0.8}}),\n"
          "           result('r2', 'e2', 'prep1', interpretations={'controls': {'status': 'supported', "
          "'degree': 0.5}}),  # same preparation: one group\n"
          "           result('r4', 'e4', 'prep1', **unread),      # same group, direction unknown: dilutes "
          "the group's mean\n"
          "           result('r3', 'e3', 'prep9', **against)]     # an independent group that opposes\n"
          "row = merge_row('ligand_binding', 'a1', results)\n"
          "assert row['independent_groups'] == 2 and row['experiments'] == 4 and row['row_status'] == "
          "'measured'\n"
          "assert abs(row['support'] - 1.8 / 3) < 1e-9 and abs(row['opposition'] - 0.9) < 1e-9\n"
          "assert row['criteria']['controls'] == 'unknown'                      # r3 and r4 are silent on "
          'it: not supported\n'
          "assert row['interpretation_degrees'] == {'controls': {'e1': 0.8, 'e2': 0.5}}   # every degree "
          'kept, none combined\n'
          "assert len(dependence_groups(results + [result('r5', 'e5', None)])) == 1   # an unstated "
          'preparation joins everything\n'
          '\n'
          '# effects pool in one unit, the tighter measurement weighing more; a class of several quantities '
          'pools nothing\n'
          "a = result('r6', 'e6', 'p6', measured_effect=20.0, effect_variance=4.0, effect_unit='nM')\n"
          "b = result('r7', 'e7', 'p7', measured_effect=40.0, effect_variance=16.0, effect_unit='nM')\n"
          "assert abs(merge_row('ligand_binding', 'a1', [a, b])['pooled_effect'] - 24.0) < 1e-9\n"
          "rate = result('r8', 'e8', 'p8', experiment_type='spectro_direct', sheet='activity_rate', "
          "measured_effect=5.0, effect_variance=1.0, effect_unit='s^-1')\n"
          "assert merge_row('activity_rate', 'a1', [rate])['pooled_effect'] is None\n"
          '\n'
          '# one level up the row is only marked with what it rests on; the axis collapses the rows of one '
          'unit\n'
          "full = complete_row(merge_row('ligand_binding', 'a1', [a]), 0.9, 0.5, 0.5)\n"
          "main = merge_main([dict(full, dataset_ref='d9', source_ref='s1')], {'a1': ['ligand_binding']}, "
          "targets={'a1': 'hsp90'})\n"
          "assert main[0]['dependence_unit_ref'] == 'dataset:d9' and 'dataset_ref' not in main[0]\n",
 'runs': 'python',
 'seen_in': (('literature/literature_row.py',
              'dependent and dependence_groups: the dependence relation and its connected components in '
              'result_ref order; _scores: the group mean over all members, the sum over groups and the three '
              'statuses; _criteria: the strict pooling of checks with every degree kept; _pool with '
              "POOLED_UNIT_BY_CLASS and NOT_POOLED_CLASSES and the comment giving each class's reason; "
              '_qualitative: counts and references; merge_row_state: the best identified member gives the '
              'subject fields'),
             ('literature/literature_main_sheet.py',
              'the variation one level up: _dependence_split sets dependence_unit_ref from the stamped '
              'dataset_ref, else source_ref, and strips them; merge_main copies the score fields and marks, '
              'and an unchanged carried row takes the mark stamped now'),
             ('literature/literature_resolution.py',
              '_row_criterion_degree: a supported check of the row is read at the least degree over its '
              "experiments; row_weight scales each result's weight, which enters the magnitude, by its "
              'identified_closeness'),
             ('literature/literature_row_contract.py',
              'ROW_DEPENDENCE_KEYS, GROUP_MEAN_DIVIDES_BY, GROUP_KNOWN_WHEN, WEIGHT_POOLED_DEGREE; '
              'CROSS_CLASS_DEPENDENCE_KEYS, CROSS_CLASS_COLLAPSE_RULE and MAIN_ROW_INPUT_KEYS for the level '
              'above; _validate_score_triplet refuses a number where unknown asks null, a measured zero that '
              'is not exactly 0.0 and a net that is not support minus opposition; _validate_row_body refuses '
              'qualitative_support_refs on a row with no detected or not-detected statement'),
             ('literature/literature_direction.py',
              "direction_and_ratio: where each result's direction, log_ratio and effect_support come from, "
              "which the row multiplies by the result's weight"),
             ('literature/literature_page_update.py',
              '_stamp: a row is stamped with a dataset or source only when every member result shares one '
              'non-null value, else None'),
             ('literature/literature_axis_output.py',
              '_score: where the marked rows are collapsed: mean over the known rows of a unit, sum over '
              'units, a row with no unit alone, an unknown row never entering'),
             ('literature/literature_target.py',
              "identified_closeness: the standing that scales each result's weight and picks the row's best "
              'identified member')),
 'leads_to': (('literature/lessons/literature_resolution/criterion_resolution/one_verdict_read_as_weight_for_the_score_and_as_resolution_for_credit.py',
               "how the pooled verdicts and each result's checks are read as weight for the score and as "
               'resolution for credit'),
              ('literature/lessons/literature_row/merge_row_state/a_row_is_rebuilt_from_all_it_holds_and_named_by_its_content_so_its_credit_is_the_change_of_its_resolution.py',
               'how this row is kept from one update to the next, completed with its weight, resolution and '
               'credit, and what it earns'),
              ('literature/lessons/literature_axis_output/axis_output/one_bounded_signed_score_for_a_candidate_with_unknown_kept_apart_from_zero_and_its_credit_read_apart.py',
               "where the main sheet's marks are applied and the kinds become one score"),
              ('literature/lessons/literature_sheet_features/row_features/what_is_handed_on_about_a_graded_record_is_a_table_of_features_read_by_code_each_validated_and_an_unknown_is_never_a_zero.py',
               "which of this row's fields go up to the parent as checked features (the signal, the counts "
               'of experiments and groups, the relative deviation, the status), with an unknown left null '
               'and never 0'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/from_a_raw_result_to_a_score_grader_subscoring_sheet_scoring_sheet.py',
               'the whole path from a raw result to a score, of which this row is the subscoring step'),
              ('episodes/lessons/gene_annotation/build_each_part_for_the_decision_it_serves.py',
               'step 4 of it, combining pieces by what they mean: pieces resting on one base count once, an '
               'unnamed base is shared within one kind, and a different kind adds'))}
