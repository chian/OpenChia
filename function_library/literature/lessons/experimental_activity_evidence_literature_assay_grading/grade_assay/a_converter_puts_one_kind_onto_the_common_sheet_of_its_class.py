LESSON = {'topic': "A converter for each kind turns its grader's answers into the one input every kind of its class "
          "shares: verdicts on the class's criteria, the measured effect only when honestly stated, and a "
          'reason for every part it cannot fill',
 'use_when': 'results of many different methods must enter one common sheet for what they evidence, each '
             'method keeping its own checks while the sheet, and everything above it, reads only a shared '
             'set of criteria, quantities and statuses',
 'files': ('task.py', 'credit.py'),
 'seen_in': (('literature/literature_*_converter.py',
              'convert_<kind>: CRITERIA_MAP, the effect and its variance, NULL_REASONS, dependence, '
              'qualitative_effect'),
             ('literature/literature_page_update.py',
              'CONVERTERS, and the result built from what a converter returns'),
             'literature/literature_quote_support.py'),
 'says': "Each kind's convert_<kind>(graded) builds the input grade_assay takes (the class as assay_type, a "
         "quantity kind of that class, quantities on fixed roles, interpretations on the class's criteria, "
         'no prediction model), runs grade_assay on it, and returns that with the dependence keys, a reason '
         'for every role left empty (null_components), the support class of the field that fixes the '
         "result's direction (direction_field_support) and, when no effect is stated, the experiment's "
         'stated result (qualitative_effect). This is the step for evidence where very different methods '
         'show the same thing (binding, a rate, a conversion, a transport): each method keeps its own '
         "criteria, and the converter is where they meet the class's. Where only one method speaks to a "
         'question, its grader and converter feed the score directly and no common sheet is needed. '
         "CRITERIA_MAP sends each sheet criterion of the class to the kind's criteria that answer it; one "
         'criterion may serve two sheet criteria when one fact answers both. They combine the same way in '
         'every kind: not_applicable members are dropped; any conflicting makes the sheet criterion '
         'conflicting, else any unknown makes it unknown, else it is supported; references are kept only for '
         "supported; the degree is the smallest of the members' degrees, so one weak member is not averaged "
         'away. A sheet criterion with no member, or only not_applicable ones, is left out and reported as '
         'not selected, since the sheet refuses not_applicable for a criterion its class requires. The quote '
         'support kept by the grader is applied here once: it lowers the degree of a supported verdict by '
         "the weakest field's factor and never changes a status. The effect is filled only from a point "
         "value the source gives, in the class's own unit by exact factors only; when several effect "
         "quantities are stated, the best determined in the class's declared order is taken. Its variance is "
         'filled only when it belongs to that very estimate: a standard error squared; a standard deviation '
         'squared over n only when the replicates verdict is supported; a confidence interval is not '
         'converted, and an effect worked out from two stated values has no spread of its own. Every other '
         'role (recovery, an attributed share, a nuisance condition, the predictions of the claim) stays '
         'null with its reason, because the method cannot fill it honestly, and an unknown is never turned '
         "into 0. A value that is no effect stays out: a conversion not above the paper's own control is not "
         "filled, and the paper's statement decides. With no effect, the stated yes/no fact the grader kept "
         'becomes the statement (detected, not detected, not stated) with its spans; a method whose own '
         'result is a yes/no observation always takes this path. The kind maps its preparations onto the '
         'four dependence keys (analyte, immobilized, surface, dataset); one it cannot name stays None, '
         'which counts as dependent. grade_assay checks the input (a supported or not_applicable verdict '
         'without references, a criterion of another class, not_applicable on a required criterion are '
         'refused) and works out the common cells; the degree rides with its verdict and the sheet itself '
         'turns no verdict into a weight. What is read further up is only the effect, its variance and unit, '
         "the verdicts with their degrees, the statement, the dependence keys and the direction's support. "
         'This assembly holds no number that judges: its unit factors are exact and its variance rules are '
         'those of a mean.',
 'leads_to': (('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/from_a_raw_result_to_a_score_grader_subscoring_sheet_scoring_sheet.py',
               'The whole path from a raw result to a score, of which the converter is the middle step: a '
               'grader, the subscoring sheet of a class, and a scoring sheet.'),
              ('literature/lessons/literature_populated_grader/literature_populated_grader/a_grader_for_each_kind_records_facts_and_judges_no_number.py',
               'The grader whose answers a converter takes: it records what the source states of one '
               'experiment and judges no number.'),
              ('literature/lessons/evolutionary_history_evidence_literature_assay_grading/grade_experimental_measurement/one_experiment_on_a_common_sheet_of_nine_cells_each_from_what_it_names_with_a_log_evidence_ratio_only_under_a_declared_model.py',
               'The common sheet grade_assay makes from what a converter builds: its nine cells, the '
               'verdicts each rests on, and the copy whose verdicts carry a degree.'),
              ('literature/lessons/literature_quote_support/apply_support/how_directly_a_quote_states_a_value_is_kept_unjudged_by_the_grader_and_lowers_only_the_degree_on_the_sheet.py',
               'How the support of each quote travels unjudged through the grader and is applied once in the '
               'converter, lowering only the degree of a supported verdict.'),
              ('literature/lessons/literature_resolution/criterion_resolution/one_verdict_read_as_weight_for_the_score_and_as_resolution_for_credit.py',
               'How the verdicts and degrees a converter hands on are read further up, as weight in the '
               "claim's score and as resolution for credit."))}
