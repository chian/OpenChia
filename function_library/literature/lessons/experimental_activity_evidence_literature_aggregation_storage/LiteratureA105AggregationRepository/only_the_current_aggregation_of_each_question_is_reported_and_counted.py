LESSON = {'topic': 'From a saved aggregation to the parent and to credit: only the current sheet of each question is '
          'reported, as controlled features read by code from the saved sheet, and an assembly task is '
          'answered only by a current sheet over exactly the commissioned experiments',
 'use_when': 'an Episode is asked to assemble one total over a set of experiments the parent names, and the '
             'parent needs to receive the result as fixed fields, and the Episode needs to earn credit for '
             'the assembly only when the total stands over what was asked and rests on the graded sheets '
             'that are current now',
 'files': ('credit.py', 'messages/final_to_parent.py', 'task.py'),
 'seen_in': (('literature/literature_assay_grading_features.py',
              'aggregation_features reads one saved sheet (its overall cell and what it rests on) into the '
              'fields of AGGREGATION_FEATURES; current_aggregation_features does so for each sheet in '
              'current_sheet_refs()'),
             ('literature/literature_finding_forms.py',
              'AGGREGATION_FORM and the aggregation_sheets field of FINDING_FORM: what the parent receives, '
              'every text field a fixed list, no model text'),
             ('literature/literature_task_answers.py',
              'assembled_answers: the one answer an assembly task can have, and task_credit, which pays a '
              'fixed amount for each answer'),
             ('literature/literature_task_credit.py',
              'validate_yield_bindings: the credit_unit, cutoff and uncertainty_alpha declared for the '
              'assembly task, and the stop that kind uses'),
             ('literature/literature_credit_policy.py',
              "the assembly task's form (experiment_refs and metrics), the sheet source it needs, and the "
              'refusal of a commission whose metrics are not among the components the Episode may request'),
             ('literature/experimental_activity_evidence_literature_aggregation.py',
              'the overall cell the features are read from: its value, available value and status'),
             ('literature/literature_task_families.py',
              'the row that binds this repository by module and class name, with the field of the commission '
              'that carries the requested metrics and the instruction shown while the family is offered')),
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_aggregation_storage/family/the_question_of_an_aggregation_is_its_claim_and_comparison_not_its_experiments.py',
               'What makes a sheet the current one: the question it answers, not the experiments it adds '
               'up.'),
              ('literature/lessons/experimental_activity_evidence_literature_aggregation/aggregate_a105/a_total_across_graded_experiments_is_declared_arithmetic_over_the_one_cell_the_parent_chose_for_each.py',
               'The arithmetic of the total and the two stores that save and list the sheets this path '
               'starts from.'),
              ('literature/lessons/literature_sheet_features/row_features/what_is_handed_on_about_a_graded_record_is_a_table_of_features_read_by_code_each_validated_and_an_unknown_is_never_a_zero.py',
               'How the features of a total are read and checked by code, with the complete and the partial '
               'total under their own names.'),
              ('literature/lessons/literature_task_answers/task_credit/a_commissioned_task_is_paid_its_unit_for_each_answer_held_and_a_sheet_that_can_be_saved_empty_is_paid_the_share_of_its_fields_that_stand.py',
               'How an assembly is answered and paid beside the other kinds of commissioned task, and why an '
               'answer resting on a replaced grading no longer counts.'),
              ('literature/lessons/literature_task_credit/validate_yield_bindings/the_stop_follows_from_what_the_commissioned_answers_are.py',
               'Why the assembly task gets a completion stop toward one answer, and how its credit unit, '
               'cutoff and uncertainty level are checked before work.')),
 'says': 'The path has four steps, each in a different file.\n'
         '1. The parent commissions an assembly: the experiments (experiment_refs) and the metrics. The '
         'commission is refused when its metrics are not among the components the Episode may request (the '
         'field of its assignment that lists them), so what the Episode may hand back and what it is asked '
         'for cannot differ.\n'
         '2. The Episode saves the aggregation with populate; the class lists the sheet it saved for each '
         'question in current_sheet_refs() (one question being a claim with its comparison).\n'
         "3. What goes up is not the sheet's cells. aggregation_features reads the saved sheet by code and "
         'returns fixed fields about its overall cell: the sheet and claim references, how many experiments '
         'were selected, the overall status (complete, partial or unavailable), how many experiments '
         'contributed, whether the overall cell sums natural-log evidence ratios, and whether it rests on a '
         'synthetic or a proposed input. overall_value is present only when every selected experiment '
         'contributed; overall_available_value is the total over those that did and is absent when none did. '
         'The features are checked (a number must be a number, contributors cannot outnumber the selected) '
         'and one entry is reported for each current sheet. A parent therefore decides from the status, the '
         "counts and the value, not from the child's cells, and a partial total is never presented as a "
         'complete one.\n'
         '4. Credit. assembled_answers counts one answer when, among the current aggregation sheets, there '
         'is one whose claim is the proposed annotation, whose experiments are exactly the commissioned '
         'ones, and whose selection for every commissioned metric of every experiment is a cell of a grading '
         'sheet that is still current (not replaced by a later grading of that experiment). The credit is '
         'the credit unit times the number of answers, and there is at most one answer, so an assembly over '
         'other experiments, one with a metric left unselected, or one resting on a grading sheet since '
         'replaced earns nothing until it is made again, and a second assembly of the same thing earns '
         'nothing more.\n'
         'The finding is made of fields that code reads from the saved sheets, and no field holds model '
         'text; credit is paid for the assembled answer that stands now, by counting answers.\n'
         'Fixed numbers: credit_unit, cutoff and uncertainty_alpha are declared for the assembly task in the '
         "Episode's yield bindings (the kind is remaining_commissioned_credit, a completion stop over the "
         'credit still to be earned; credit_unit must be a finite number above zero). They are settings of '
         'the stop rule, tuned for the case: what an answer is worth, the level of estimated next credit at '
         'or below which the Episode stops, and the uncertainty level of that estimate; none of them takes a '
         'decision from an Episode.'}
