LESSON = {'topic': "A kind's quality verdicts are read twice: as the weight of its result in the claim's score, where "
          'conflicting counts 0, and as resolution for progress, where conflicting counts as resolved',
 'use_when': "the same quality checks must lower how much a result counts toward an answer's score and also "
             'measure how much uncertainty the work has removed, so that a definite failure weakens the '
             'answer while still counting as progress',
 'files': ('credit.py', 'task.py'),
 'with': ('criterion_resolved', 'row_weight', 'row_resolution'),
 'seen_in': (('literature/literature_*_converter.py', 'the verdicts and degrees each kind hands on'),
             ('literature/literature_row.py',
              'the row pools each criterion over its results and keeps every degree'),
             'literature/literature_direction.py',
             'literature/literature_row_contract.py'),
 'says': "What a kind's converter hands on (one status per sheet criterion, with a degree from 0 to 1 when "
         'supported) is read in two ways that are never mixed. For the score of the claim, '
         "criterion_resolution makes each verdict a part of the result's weight: supported gives its degree "
         "(1.0 without one), conflicting gives 0, unknown gives the kind's weight for an unstated check "
         "(weight_unknown), and not_applicable is dropped; row_weight averages over a result's applicable "
         "criteria, scaled by how closely the assayed protein is the claim's target, then averages over the "
         "row's results, and a result with no applicable criterion counts as unvetted at its kind's unknown "
         'weight (scaled by the same closeness), never at an invented 1.0. That weight multiplies the '
         "result's size in the score. For credit, criterion_resolved reads the same verdicts as answers: "
         'supported gives its degree, conflicting 1.0, unknown 0, and row_resolution averages them, with '
         "whether the row's direction and its independence are known, into the row's resolution, whose "
         'change is the credit. The reason for the two readings: a check the paper shows failing makes the '
         'measurement less trustworthy, so it weighs nothing in the score, but it is a definite answer and '
         'lessens uncertainty, while unknown is the uncertainty itself. Neither reading decides which way a '
         "result points: a measured effect supports by its strength on its kind's scale, a stated detection "
         "or non-detection supports or opposes, and the verdicts only lower the weight. So a kind's grader "
         'and converter steer how much its result counts, never whether it is for or against. Credit never '
         'reads the sign or size of a score and the score never reads credit. The numbers here (1.0 for a '
         'supported check with no degree, 0 for a conflicting one in the weight, 1.0 and 0 for conflicting '
         'and unknown in the resolution) define the two readings inside scoring code; no choice of an '
         'Episode turns on them.',
 'shows': 'from function_library.literature.literature_resolution import criterion_resolution, '
          'criterion_resolved, row_weight\n'
          'from function_library.literature.literature_row_contract import weight_unknown\n'
          '\n'
          '# a conflicting check weighs nothing in the score but counts as resolved for credit\n'
          "assert criterion_resolution('conflicting', None, 'itc', 'binding_controls') == 0.0\n"
          "assert criterion_resolved('conflicting', None) == 1.0\n"
          "# an unknown check keeps the kind's unknown weight in the score and resolves nothing\n"
          "assert criterion_resolution('unknown', None, 'itc', 'binding_controls') == weight_unknown('itc', "
          "'binding_controls')\n"
          "assert criterion_resolved('unknown', None) == 0.0\n"
          "result = {'experiment_type': 'itc', 'subject_resolution': 'database_id', 'subject_match_count': "
          "1, 'subject_closeness': 1.0,\n"
          "          'interpretations': {'binding_regime': {'status': 'supported', 'degree': 0.5}, "
          "'binding_controls': {'status': 'unknown'},\n"
          "                              'sampling_basis': {'status': 'not_applicable'}}}\n"
          "assert abs(row_weight([result]) - (0.5 + weight_unknown('itc', 'binding_controls')) / 2) < 1e-12",
 'runs': 'python',
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_assay_grading/grade_assay/a_converter_puts_one_kind_onto_the_common_sheet_of_its_class.py',
               "where the verdicts and degrees read here are made: each kind's questions combined onto its "
               "class's criteria, the smallest degree kept, and the quote support applied once"),
              ('literature/lessons/literature_row_contract/weight_unknown/how_much_an_unstated_check_counts_is_set_per_kind.py',
               'how the weight an unknown verdict keeps in the score is set for each kind, and why it is '
               'high for one method and low for another'),
              ('literature/lessons/literature_row/merge_row_state/a_row_is_rebuilt_from_all_it_holds_and_named_by_its_content_so_its_credit_is_the_change_of_its_resolution.py',
               "where the resolution becomes credit: the row's open questions scaled by closeness, and its "
               'change from one update to the next, which is never clamped'),
              ('literature/lessons/literature_direction/direction_and_ratio/a_measured_result_supports_by_where_its_best_determined_quantity_sits_on_its_own_scale_and_only_a_stated_non_detection_opposes.py',
               "where a result's direction and size come from, which the weight made here multiplies and "
               'never turns'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/from_a_raw_result_to_a_score_grader_subscoring_sheet_scoring_sheet.py',
               'the whole path from a raw result to a score, in which these two readings sit between the '
               'grader and the scoring sheet'))}
