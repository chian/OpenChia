LESSON = {'topic': 'The question an aggregation sheet answers is its claim and its comparison, not the experiments it '
          'adds up: a new aggregation of the same question becomes the current one even over other '
          'experiments',
 'use_when': 'keeping the versions of a saved total so that what is current is decided by what the total is '
             'about, and deciding whether the set of things added up belongs in that identity or is the '
             "total's content",
 'files': ('task.py',),
 'seen_in': (('literature/experimental_activity_evidence_literature_sheet_policy.py',
              "family_use: the identity of an aggregation sheet's use is {assertion_ref, comparison_ref}; "
              'that of a grading sheet holds the experiment, assay type, quantity kind and the physical '
              'identity of the measured effect'),
             ('literature/experimental_activity_evidence_literature_aggregation_storage.py',
              'populate writes SHEETS (every sheet) and CURRENT (one row for each question) with this '
              'identity; current_sheet_refs lists the current ones'),
             ('literature/experimental_activity_evidence_literature_assay_grading_storage.py',
              'its family(), the same construction with a richer identity'),
             ('literature/literature_assay_grading_features.py',
              'current_aggregation_features reports only the current sheet of each question'),
             ('literature/literature_task_answers.py',
              'assembled_answers looks only at the current sheets, so a newer aggregation of the same '
              'question is the one that is tested against the commissioned experiments')),
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_assay_grading_storage/LiteratureAssayGradingRepository/the_grading_store_saves_each_sheet_once_keeps_one_current_sheet_per_experiment_effect_and_hands_up_only_the_cells_asked_for.py',
               'The same two tables for a grading sheet, where the experiment and the measured effect are '
               'part of the question.'),
              ('literature/lessons/experimental_activity_evidence_literature_aggregation_storage/LiteratureA105AggregationRepository/only_the_current_aggregation_of_each_question_is_reported_and_counted.py',
               "What is done with the current sheet of each question: the parent's finding and the credit of "
               'an assembly.'),
              ('literature/lessons/evolutionary_history_evidence_literature_sheet_updates/publication/keeping_sheets_current_the_same_question_the_rebuilt_total_the_read_back_and_who_keeps_custody.py',
               'The policy where this question is defined, and how the refresh of saved sheets uses it to '
               'make a total the current one.')),
 'says': 'family(arguments) is the identity of the question an aggregation sheet answers: the provider with '
         'the claim (assertion_ref) and the comparison (comparison_ref, null when none was declared), '
         'hashed. It is worked out from the selection alone, before the sheet exists, and nothing else of '
         'the selection enters it: not the experiments, not which metrics or which graded cells were '
         'chosen.\n'
         "What follows. populate saves every sheet in SHEETS and sets CURRENT for the sheet's question to "
         'the new sheet, so the latest sheet saved for a question is its current one and the earlier ones '
         'stay saved and readable. An aggregation of the same claim and comparison replaces the current one '
         'even if it selects other experiments or other cells; an aggregation of the same claim under '
         'another comparison is another question and replaces nothing. What is reported upward and what is '
         'tested against an assembly task is the current sheet only, so after a re-aggregation over a '
         'different set of experiments the earlier set no longer counts.\n'
         "Set beside the grading sheet's identity: a grading sheet's identity includes its experiment; an "
         "aggregation's identity leaves the experiments out, so the experiments it adds up are what the "
         'sheet holds for that question.\n'
         'Fixed numbers: none.'}
