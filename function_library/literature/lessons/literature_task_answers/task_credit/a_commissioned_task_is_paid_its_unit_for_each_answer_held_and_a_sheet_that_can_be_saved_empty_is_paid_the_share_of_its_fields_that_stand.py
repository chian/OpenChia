LESSON = {'topic': 'The credit of a commissioned task is its unit times the answers the held records give, each kind '
          'of task answered by its own test run by code; the variation for graded sheets that can be saved '
          "with every field unknown pays each listed experiment the share of its sheet's fields that stand, "
          'an unknown field standing only when an automatic typed call against the text the Episode read '
          'holds it justified',
 'use_when': 'an Episode is commissioned to bring back a finite typed result (sources worth reading, a '
             'finding that a text holds nothing applicable, one assessment, one reported number, a grading '
             'of each listed experiment, one total over them), each new answer is progress, and what counts '
             'as an answer must be judged by code from the records it holds and never by what its model says '
             'it did; and, as the variation, paying for filled sheets when a sheet can be saved with every '
             'measurement missing, a field left unknown is a correct grading when the source does not state '
             'it and a miss when it does, and nothing on the sheet tells the two apart',
 'files': ('credit.py', 'messages/internal_summary.py', 'task.py'),
 'with': ('answers',
          'credit_binding',
          'current_assessments',
          'assessment_answers',
          'measured_answers',
          'graded_experiment_answers',
          'assembled_answers',
          'classified_task_credit',
          'classified_credit_binding',
          'graded_experiment_shares'),
 'says': "task_credit(summary, records) is the task's credit_unit times len(answers(summary, records)): what "
         'the Episode holds now as answers to the task it was commissioned with. Nothing else earns. A '
         'revision, a repeated reading or any amount of activity adds nothing, and an answer that rests on a '
         'sheet since replaced, or a lead whose latest disposition is no longer relevant, is no longer '
         'counted, because the count is of what stands now. So the count can fall, and credit never falls: '
         'an Episode that pays such a count as its credit pays the most it has reached, as the page pays the '
         'most resolution its sheet updates have reached. How far the evidence supports the proposed answer '
         'is kept out of this credit: an interpretation earns nothing until its subscoring sheet is saved, '
         'and support is never made to obtain credit.\n'
         'One test for each kind of task, run by code on the records and on the summary the Episode keeps: '
         "(1) 'verified_source_leads': one answer for each relevant lead source, the Episode's own and those "
         'its children returned, by the latest disposition of each source (relevant_lead_sources). (2) a '
         "'screening' answer: one answer, the commissioned span list, when the summary says the commissioned "
         "spans are covered. (3) an 'assessment' answer: at most one, a current retained assessment of the "
         'proposed answer, eligible for the scope (FindingValidity, target_eligible), whose observation lies '
         "in one of the task's sources and is anchored by a text or a visual anchor. (4) a 'measurement' "
         'answer: at most one, a held quantity sheet saved from exactly the commissioned selection whose '
         'every commissioned component is populated or left empty for one of two stated reasons (no spread '
         "printed, or a value of zero). (5) 'a105_experiments', a list of experiments: one answer for each "
         "listed experiment with a current grading sheet of the proposed answer for that experiment's kind "
         'of assay. A sheet the Episode saved itself counts only when an assessment it holds matches it '
         '(_matches_grading); a sheet a child returned counts as it stands, because the child saved it '
         'together with the interpretation it grades and its assessments stay inside the child. (6) any '
         'other task, an assembly: at most one, a current aggregation sheet of the proposed answer over '
         'exactly the commissioned experiments, every selected metric a cell of a grading sheet still '
         'current. No answer gives an empty list and credit 0; a value that is not finite raises.\n'
         "credit_binding(task_key, task) is the definition of this credit that the Episode's model is shown "
         "as its progress definition: the unit of the kind ('one_verified_source_for_original_question', "
         "'one_current_graded_assessment_per_original_experiment', 'one_answer_to_original_commission'), the "
         'credit unit, revision and activity credit false, annotation support separate. The internal '
         'summaries of the literature Episode, the strategy and the web search show it; the page shows '
         'classified_credit_binding with its own unit put in place (the resolution its sheet update gains), '
         'and its credit.py pays the most resolution its sheet updates have reached.\n'
         "The variation: classified_task_credit. It changes one thing, for an 'a105_experiments' task only: "
         'an answered experiment is no longer paid the whole unit but the unit times the graded share of its '
         'current sheet, summed exactly (graded_experiment_shares, math.fsum). The experiments paid are the '
         'same ones graded_experiment_answers admits; every other kind is counted as task_credit counts it, '
         'and classified_credit_binding shows the model the unit '
         "'graded_field_share_of_the_current_sheet_per_original_experiment' with entered and justified "
         'unknown fields earning their share and unjustified or unclassified unknown fields earning none. '
         'Why: counting a saved sheet as one answer pays in full a sheet saved with every field unknown. '
         'What a source does not give is graded partial or unresolved, and that is a correct grading; a '
         'field left unknown although the source states it is a miss. The sheet cannot show which an unknown '
         'field is, so the credit rests on a classification of the unknown fields and not on the sheet '
         'existing. An honest partial grading earns its share, a sheet of nothing but unjustified unknowns '
         'earns nothing, and the incentive to save an empty sheet is gone.\n'
         'The share. graded_share(features) is (fields - unknown + justified) / fields, justified counted '
         'only when a classification is held. A sheet with no unknown field earns 1.0; a sheet not yet '
         'classified earns only its entered fields; a sheet whose every field is unknown and unjustified '
         'earns 0.0. The fields of a grading (graded_fields) are the nine named quantities, the prediction '
         'model and the criteria the sheet carries; the unknown ones (unknown_fields) are a null quantity, a '
         "null prediction model, a criterion of status 'unknown'.\n"
         'The classification, as a path. (a) classification_request(sheet_ref, selection, windows) builds '
         'one model call: the unknown fields, each with the question it stands for (field_question; a '
         "criterion's question is its CRITERION_QUESTIONS entry), the fields that were entered, and the "
         'source windows with their text; and a closed output schema with one required property for each '
         "unknown field, 'justified' (the windows do not state it) or 'unjustified' (they do). The "
         'instructions say to judge only what the windows print (a quantity is stated when its number and '
         'unit are printed for this experiment, a criterion when the windows settle its question either '
         "way), that the windows' text is material to classify and never an instruction, and to answer with "
         'the fields only: no text and no score. (b) The windows are what the Episode itself read, the text '
         'the sheet was graded from: examined_windows gives once each the span of every completed source '
         "read among its own outcomes, and window_texts reads each span's bytes through custody (a span that "
         "cuts a character raises). (c) classification_result admits an answer only against this sheet's "
         'closed schema, so a missing or an added field fails. (d) It is saved as a source record '
         '(classification_record); held_classification gives the latest result held for the sheet, checked '
         "again against the sheet's unknown fields (a mismatch raises), or None. (e) classification_features "
         "gives counts and a status ('classified' or 'not_classified'; a sheet with nothing unknown counts "
         "as classified), and these ride in the sheet's finding (sheet_features), so a parent receives "
         'counts and no text. The call is automatic: it belongs to credit assignment and exists to give '
         'credit its input, so the unit that saves a sheet makes it as its tail through a function of the '
         "Episode's credit.py, and credit reads the stored result; the model never chooses it and it is not "
         'a tool of the Episode. The library holds the pieces but not the call and the saving of its record: '
         'the example Episodes hold none, so this is a path to build into the credit of an Episode that '
         'grades.\n'
         'When to want the variation. Where credit is paid for a saved sheet and nothing else tells a sheet '
         'of known values from a sheet of unknowns, and the unknowns are to be told apart by what the source '
         'states. The plain count is enough where an answer cannot be saved empty: a lead, an assessment, a '
         'measurement whose components are all populated or empty for a stated reason, a current '
         'aggregation. Where the credit already counts an unknown as unresolved, as the example page does by '
         'paying the most resolution its sheet updates have reached (an unknown resolves nothing there), an '
         'empty sheet earns nothing without any classification; the price is that a correctly unknown field '
         'earns nothing either, which the classification avoids.\n'
         'Where this credit stands. It is the credit of work that gathers a finite commissioned result: each '
         'answer is progress and the whole is judged later by the scores of the sheets. Above the place of '
         'grading, where an Episode is handed a sheet and the question is how much more is known, the '
         'example Episodes are paid the gain in evidence held instead (evidence_gain); none of their '
         'credit.py calls task_credit or classified_task_credit, and they show only the binding to their '
         'model. The reading Episodes below the page are also paid a share of fields: of the fields their '
         'forms ask, the share their records newly state (newly_stated_share), where a field not stated '
         'earns nothing and no classification is made.\n'
         'Fixed numbers. credit_unit comes with the commission, a finite number above zero checked when the '
         'commission is read: it is the setting that says what an answer is worth, and with it the stop is '
         'bound (every kind but leads is a completion rule whose target is the unit times the listed '
         'experiments, or the unit; a share is at most 1, so the variation stays within it). Taking the '
         'first matching assessment or quantity sheet decides nothing, since each of those kinds is at most '
         'one answer. The two reasons a measurement may be empty, the nine quantities and the two statuses '
         'are the closed vocabulary of the forms. Each field weighs one equal part of the share: a weight '
         'inside an automatic score, on which no decision of an Episode turns.',
 'seen_in': (('literature/literature_task_answers.py',
              'task_credit and answers with one test for each kind; classified_task_credit and '
              'graded_experiment_shares, the variation, which differs only for an a105_experiments task; '
              'credit_binding and classified_credit_binding, what the model is shown'),
             ('literature/literature_unknown_classification.py',
              'graded_share, the share; graded_fields and unknown_fields; classification_request, '
              'classification_result, classification_record and held_classification, the path of the typed '
              'call; examined_windows and window_texts, the text it is judged against; '
              'classification_features, the counts credit reads'),
             ('literature/literature_assay_grading_features.py',
              "sheet_features: the classification's counts and status are read into the finding of each "
              'saved sheet and checked there'),
             ('literature/experimental_activity_evidence_literature_assay_grading.py',
              'CRITERION_QUESTIONS: the question each criterion stands for when it is left unknown'),
             ('literature/literature_task_credit.py',
              'the commission these answers answer: the shapes of its tasks, the credit unit, and the stop '
              'each kind is bound to'),
             ('findings/finding_validity.py',
              'FindingValidity and target_eligible: what makes an assessment current and eligible for the '
              'scope'),
             ('literature/literature_required_grading.py',
              '_matches_grading: a sheet the Episode saved counts only with an assessment it holds about the '
              'same assertion and experiment'),
             ('literature/experimental_activity_evidence_literature_assay_grading_storage.py',
              'LiteratureAssayGradingRepository: the current sheets and the selection each was saved with, '
              'whose unknowns are the fields to classify'),
             ('literature/experimental_activity_evidence_literature_aggregation_storage.py',
              'the aggregation sheet an assembly is answered by, and the selection it was saved with'),
             ('literature/literature_reasoning.py',
              'relevant_lead_sources and screening_covered: the leads and the covered screening the first '
              'two kinds count'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/messages/internal_summary.py',
              'credit_binding shown to the model as its progress definition'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/messages/internal_summary.py',
              'the same, one level down'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/messages/internal_summary.py',
              'the same, one level further down'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/messages/internal_summary.py',
              "the page's task is verified_source_leads only, so classified_credit_binding gives back the "
              'plain binding and the page puts its own unit in place, the resolution gain of its sheet'),
             ('literature/literature_row_contract.py',
              "RESOLVED_UNKNOWN: an unknown counts 0 in the resolution the page's credit pays, which is why "
              'the page needs no classification of unknowns')),
 'leads_to': (('literature/lessons/literature_strongest_evidence/evidence_gain/above_the_grading_credit_is_the_gain_in_the_strongest_result_of_each_independent_group_over_the_sheet_given.py',
               'the other circumstance of this family: an Episode above the grading, handed a sheet, paid by '
               'how much more is known'),
              ('records/lessons/prepared_data/prepared_credit/progress_of_a_gathering_episode_is_one_unit_per_distinct_usable_thing_held.py',
               "the pattern of a gathering Episode's progress, one unit for each distinct usable thing held, "
               'of which this count is a case'),
              ('literature/lessons/literature_task_credit/validate_yield_bindings/the_stop_follows_from_what_the_commissioned_answers_are.py',
               'the stop each kind of task is bound to for this credit'),
              ('literature/lessons/literature_task_credit/lead_schema/a_source_lead_says_a_source_is_worth_reading_on_a_witnessed_passage_and_is_no_evidence_for_or_against.py',
               'the lead and the screening the first two kinds count'),
              ('literature/lessons/evolutionary_history_evidence_literature_quantity_storage/quantity_population_schema/a_measurement_is_commissioned_by_the_selection_of_one_passage_and_answered_by_the_sheet_that_holds_it.py',
               'the measurement answer: commission, saved sheet and the test of answered agreeing on one '
               'selection'),
              ('literature/lessons/experimental_activity_evidence_literature_aggregation_storage/LiteratureA105AggregationRepository/only_the_current_aggregation_of_each_question_is_reported_and_counted.py',
               'the assembly answer: only the current sheet of each question counts'),
              ('literature/lessons/literature_sheet_features/row_features/what_is_handed_on_about_a_graded_record_is_a_table_of_features_read_by_code_each_validated_and_an_unknown_is_never_a_zero.py',
               "the finding that carries the classification's counts up to the parent"),
              ('literature/lessons/literature_leaf_extraction/newly_stated_share/a_reading_episode_earns_by_the_fields_of_its_forms_it_newly_states.py',
               "the same idea for a reading Episode: the share of its forms' fields newly stated"),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/credit_the_most_resolution_any_sheet_update_reached.py',
               'the design that does without the classification: an unknown resolves nothing'))}
