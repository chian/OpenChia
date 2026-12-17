LESSON = {'topic': 'The model writes records of the experiment inside its own Episode, and what goes up to the parent '
          "is read by code from the saved grading sheet as controlled fields, never from the model's words",
 'use_when': 'deciding what a model writes while grading and what its parent receives: how a finding about '
             'an experiment reaches the Episode above as evidence type and strength rather than as prose; '
             'designing the records a grading Episode keeps',
 'files': ('task.py', 'messages/final_to_parent.py'),
 'says': 'Inside the one action that grades an experiment the model makes records, each tied to the next: a '
         'reference of type assay with a literal label and an exact source anchor that identifies the '
         'experiment; the proposed molecular function, kept at its real functional resolution; an '
         'observation of what the source reports about that experiment, linked to the assay; and an '
         "assessment of that observation's relation to the hypothesis. Each assessment includes a typed "
         'investigation finding (the source claim subjects, predicate and value, the qualification kind and '
         'the retained or withdrawn status). The grading call names the experiment, the assertion and the '
         'chosen grader; records made in the same action are referred to by alias and records already saved '
         'by their identifiers, and an unchanged experiment or hypothesis is not made again. The model '
         'chooses the passage and its meaning by naming the source, the artifact and the byte span; the host '
         'fetches and stores the exact quotation from those bytes within the same action, so the model never '
         'transcribes a quote.\n'
         'What goes up is something else. The investigation finding the model wrote stays a record inside '
         'the Episode. What the parent consumes is the finding that code reads from the saved grading sheet: '
         'the evidence type (the kind of grading), the quantity kind, the value, status and unit of the '
         'measured effect, the effect variance, the signed log evidence ratio and its status, the prediction '
         'model, the status of each question the kind asks, the origins of the inputs, and the reference of '
         'the sheet. No prose of the model is returned. Where the source states an unknown or different '
         'relationship between the measured thing and the target, that is kept as unknown answers; the model '
         'does not make up a claim about the input molecule or a correspondence to the target in order to '
         'earn credit. Preparatory entities, contexts and candidate hypotheses stay metadata and are not '
         'assessments of evidence.\n'
         'Why: what a parent needs from an experiment is what kind of evidence it is and how strong, and '
         'these are fields that a sheet already holds and code can read exactly. Words written by the model '
         'that went up would let free text, and whatever a source put into it, reach the Episode that '
         'decides next.\n'
         'A designer takes from it: let the model make the records that tie a finding to its source, and let '
         'the controlled fields that go up be read from what code saved, so that the upward report cannot '
         'differ from the sheet it comes from.\n'
         'Fixed numbers: none.',
 'seen_in': (('literature/literature_assay_grading_features.py',
              'the investigation finding read by code from a saved grading sheet: which fields, and that '
              'none is model-written text'),
             ('literature/evolutionary_history_evidence_literature_assay_grading_storage.py',
              'the cells and the sheet the features are read from; the host saves them with the source '
              'records'),
             ('literature/evolutionary_history_evidence_literature_assay_grading_inputs.py',
              'how the anchors the model names are authenticated before any number is taken')),
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_assay_grading_storage/LiteratureAssayGradingRepository/the_grading_store_saves_each_sheet_once_keeps_one_current_sheet_per_experiment_effect_and_hands_up_only_the_cells_asked_for.py',
               'the closed cell a parent receives'),
              ('literature/lessons/evolutionary_history_evidence_literature_assay_grading/grade_experimental_measurement/one_experiment_on_a_common_sheet_of_nine_cells_each_from_what_it_names_with_a_log_evidence_ratio_only_under_a_declared_model.py',
               'the saved sheet the controlled fields are read from: nine cells, the verdict on each '
               'question and the signed log evidence ratio, each saying what it rests on'))}
