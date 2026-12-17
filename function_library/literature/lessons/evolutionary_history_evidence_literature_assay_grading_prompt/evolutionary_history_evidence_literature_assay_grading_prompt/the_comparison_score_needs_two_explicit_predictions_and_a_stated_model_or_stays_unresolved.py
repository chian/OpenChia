LESSON = {'topic': 'The comparison score of an experiment is worked out only from two explicit predictions that the '
          'experiment did not supply and a stated measurement model; where one is missing the score stays '
          'unresolved with its reason and the other cells still stand',
 'use_when': 'asking a model for the inputs of a likelihood-style comparison between an assertion and an '
             'alternative from one measurement; deciding what the model may choose (the model, the '
             'predictions, the variance) and what it may not supply or infer; reporting a score that cannot '
             'be calculated',
 'files': ('task.py',),
 'says': 'The overall experimental-evidence score of a grading is the signed log likelihood ratio of two '
         'fixed predictions under a measurement model: for a point effect with known variance it is ((effect '
         '- alternative)^2 - (effect - assertion)^2) / (2 * variance), positive when the measurement '
         'supports the assertion over the alternative; the estimated-variance normal model uses the same '
         'formula, and the Student-t model uses the log of the ratio of the two Student-t densities at the '
         'standardized residuals. The instruction says this score is required, and tells the model what it '
         'may select for it.\n'
         "Predictions: the assertion's and the alternative's predictions are chosen only from explicit "
         'predictions for the same quantity, units, assertion and conditions. Neither the observed effect '
         'nor a desirable result supplies one. The grader backs this: a prediction that rests on a '
         'measurement the effect also rests on is refused for the score '
         '(prediction_reuses_observed_measurement), and each prediction error is calculated only for the '
         'same unit.\n'
         'Variance and model: the variance is that of the exact estimate selected, on the squared unit '
         'scale, with its corrections and shared inputs kept, and the grader needs the '
         'variance-correspondence question answered supported. The model is one of three, each with what it '
         'needs. Known-variance normal needs the variance declared known. A normal approximation with '
         'estimated variance needs the variance declared estimated and supporting passages, and is a plug-in '
         'approximation that does not integrate the uncertainty of the estimate. Student-t needs the '
         'variance declared estimated and degrees of freedom that belong to that estimator, as a count above '
         'zero; a sample count shown in the paper does not supply them. A reported standard deviation is not '
         'automatically the variance of the selected estimate, and an estimated variance is never relabelled '
         'known. The model needs supporting passages.\n'
         'Censoring: an observation below detection, or otherwise bounded, is kept with its actual limits, '
         'units and assay context. It enters the comparison as the probability of the observed event under '
         'each prediction, log(P(event | assertion) / P(event | alternative)), and never as zero or as the '
         'value of the limit. A confidence interval, an error bar, a range read off a graph or a range over '
         'ambiguous readings is not a censored observation; where no numeric limit or reporting model is '
         'established, that unresolved limit is kept as it is.\n'
         'When something is missing the grader does not make it up: the score cell has no value, status '
         'unavailable, and reasons that name what is missing (prediction_model_not_selected, '
         'normal_model_requires_known_variance, degrees_of_freedom_unit_mismatch and so on), while the '
         'measured effect, the variance and the other cells that can be worked out are still returned. The '
         'instruction tells the model to report the score as unresolved with its actual reason and not to '
         'describe the limit as an optional requirement. A score that is worked out is always marked '
         'conditional, and it is not a probability of the function, a weight for transferring the result to '
         "a target or an annotation credit: the sheet's annotation_credit is null.\n"
         'A designer takes from it: where a comparison needs inputs that the data themselves cannot honestly '
         'give (a prediction made before seeing the value, a variance of the right estimate), let the model '
         'select them only from what the source states, name each condition the model must meet, and let an '
         'unmet condition give an unresolved score with its reason.\n'
         'Fixed numbers: none. The positivity and unit checks (variance not negative, degrees of freedom '
         'above zero, units that match) are rules of the calculation and take no decision from an Episode.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_assay_grading.py',
              'grade_assay and _evidence_comparison: the formula, the three models, the censored case and '
              'the reasons the score stays unavailable'),
             ('literature/experimental_activity_evidence_literature_assay_grading.py',
              'the same calculation for the other kind of evidence')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_assay_grading_inputs/read_assay_grading_inputs/a_held_cell_or_printed_number_enters_the_common_sheet_as_one_operand_routed_by_its_quantity_keeping_its_limits_origin_and_measurements.py',
               'how a limit or an approximate cell reaches the grader without being made a point'),
              ('literature/lessons/evolutionary_history_evidence_literature_assay_grading/grade_experimental_measurement/one_experiment_on_a_common_sheet_of_nine_cells_each_from_what_it_names_with_a_log_evidence_ratio_only_under_a_declared_model.py',
               'the whole grading sheet this score is one cell of: its formula under each model, how a '
               'printed limit enters it, and which other cells stand when it is empty'),
              ('literature/lessons/literature_grading_instructions/grading_section/the_grading_instruction_is_built_from_the_graders_own_declaration_so_the_kinds_and_questions_it_shows_are_the_ones_the_form_takes.py',
               "how this instruction is joined with lists made from the grader's own tables into the text "
               'the Episode reads, so the questions it shows are the ones the form takes'))}
