LESSON = {'topic': 'The common grading sheet of one experiment: nine cells, each the plain arithmetic of the operands '
          'and verdicts it names or empty with the reasons why, none of them a grade or a weight, and a '
          'signed log evidence ratio between two fixed predictions made only under a measurement model the '
          'input declares; two copies differ in their tables of kinds and in whether a verdict carries a '
          'degree',
 'use_when': 'putting the results of differently measured experiments (rates, conversions, product shares, '
             'binding, transport, signals, amounts) onto one sheet of numbers that later code adds up across '
             'experiments, where each number must say what it is, what it rests on and why it is missing, a '
             'correction already made upstream must not be made again, a diagnostic must stay a diagnostic, '
             'and the comparison of two explanations must not assume a noise model nobody declared; also '
             'adding one more kind of measurement to such a sheet, or letting a verdict say that it holds '
             'only partly',
 'files': ('task.py', 'messages/final_to_parent.py'),
 'with': ('grade_assay',
          'assay_grading_input_schema',
          'assay_grading_cell_schema',
          'assay_grading_sheet_schema',
          'operand_schema',
          'bound_schema',
          'interpretation_schema',
          'prediction_model_schema'),
 'says': 'grade_assay(extraction) takes one experiment as a closed form and gives back one sheet of nine '
         'cells. Each cell is worked out only from the operands and the verdicts it names; when one of them '
         "is missing, not a point, or not answered 'supported', the cell is empty (value null, never zero) "
         'and its reasons name each one. No cell is a grade, a weight or a credit: the sheet carries '
         "annotation_credit null. The reason is the function's own: the variance must describe the exact "
         'selected effect with whatever corrections were already applied upstream, none of recovery, '
         'attribution or condition response is multiplied into that effect a second time, and the verdicts '
         'decide which uses of a number are warranted but are never turned into numerical quality weights. '
         'So a cell is the arithmetic of its operands, or empty with its reasons, and what combines '
         'experiments is later code that adds these cells (the aggregation: a sum for reliability, validity '
         'and the overall ratio, a maximum for relevance and attribution).\n'
         'The form. It names the kind of experiment (assay_type), the claim (assertion_ref) and a quantity '
         'kind that the kind admits, and holds operands on fixed roles: the effect, its variance, a '
         "recovery, an attributed and a total signal, a nuisance condition's test and reference responses, "
         "the claim's prediction and the named alternative's prediction, and, for one model only, the "
         "effect's degrees of freedom. A role the method cannot fill is null, never left out. Every operand "
         'has the same shape (operand_schema): value, unit, status (point, bounded by a printed limit, or '
         'unavailable), the reason when not a point, the measurement keys of the physical measurements under '
         'it, its source references, its origin (reported, derived, graph_derived, synthetic, proposed), the '
         'native component it came from, its qualifications in words, and a bound when bounded. Beside them '
         "go the verdicts on the kind's questions (supported, unknown, conflicting, not_applicable, each "
         'with its supporting references) and the prediction model, or null.\n'
         'The cells, each with its dimension and what it needs. measured_effect (measurement): the effect as '
         'given, or its printed limit carried as a bound. effect_variance and effect_precision '
         '(reliability): the variance of that very estimate, in the squared unit of the effect and not '
         'negative, and one over it (empty at zero), under the question whether the variance is of this '
         'exact estimate; the precision is scale dependent and no probability. recovery_deviation '
         '(validity): recovery minus one, a calibration diagnostic, under the calibration question. '
         'attributed_fraction (attribution): attributed over total signal in the same unit, under the '
         'identity and attribution questions; a value outside 0 to 1 is kept and flagged, never clamped. '
         'condition_response (comparability): test over reference response of a nuisance condition, under '
         'the identity and condition questions. assertion_prediction_error and alternative_prediction_error '
         '(relevance): the effect minus each prediction, under every question of the kind except the two '
         "about variance and sampling; the effect's unit must be one its quantity kind admits (else "
         'quantity_kind_unit_unsupported empties both errors, and with them the ratio, while the effect cell '
         "keeps its value: the unit table is checked here and nowhere else) and the prediction's unit the "
         'same; a printed limit is shifted, not made a point; and a prediction that shares a measurement key '
         'with the observed effect leaves its error empty (prediction_reuses_observed_measurement), because '
         'the predictions are fixed and not inferred from this observation. source_log_evidence_ratio '
         '(experimental_evidence): below. Each cell is filled from its own operands and questions whatever '
         'the other cells hold; only the precision rests on the variance, and the ratio on the precision and '
         'both prediction errors. Every cell carries its value, unit, status (populated, conditional, '
         'bounded, unavailable), reasons, formula, meaning, the measurement keys and source references it '
         'rests on (the supporting references of its questions included), the origins of its operands, and '
         'conditions that say what the number is not (diagnostic_not_a_validity_multiplier, '
         'do_not_reapply_calibration, do_not_reapply_attribution, do_not_reapply_condition_correction), with '
         'every qualification of its operands carried along as words, so it can be read alone. A cell is '
         'marked conditional where its meaning hangs on something the sheet can see: a precision whose '
         'variance is not declared known or whose operands carry an uncertainty qualification, a prediction '
         'error resting on a proposed operand, and always the ratio.\n'
         'Which questions are asked depends on the quantity. Some questions are optional for a quantity '
         'kind, and only then may their verdict be not_applicable; an optional question is not asked at all: '
         'the kinetic model only for a kinetic parameter, a turnover or an efficiency; the rate regime and '
         'the normalization basis not for a kinetic parameter; the partner perturbation only for a partner '
         'quantity; the conversion denominator not for an endpoint amount or a completion time; the '
         'equilibrium state only for an equilibrium quantity; the transport response model only for a '
         'transport parameter or a substrate saturation or response; the active-site stoichiometry only for '
         "sites per monomer or an active fraction; the definition of a binding parameter not for a band's "
         'display fraction, since a controlled band shift addresses binding without fitting one; the '
         "product's identity not for an endpoint conversion, except that an endpoint amount must state it "
         'explicitly, because a loss of substrate is not a chemically identified product.\n'
         "The ratio. It is the log of how likely the observed effect is under the claim's prediction over "
         "the alternative's; positive favours the claim. It is filled only when the effect, its variance and "
         'both predictions are in place (the effect alone may be a printed limit), every question the kind '
         'requires is supported, the variance and both prediction errors have no reasons of their own, a '
         'model is declared with supporting references, and the model fits the variance: known normal asks '
         'for a variance declared known, estimated normal and Student t for one declared estimated, and '
         'Student t also for positive degrees of freedom. Under known normal with effect e, predictions a '
         'and b and variance V it is (a - b)(e - (a + b)/2)/V, the difference of the two squared residuals '
         'over 2V; under estimated normal the same with the estimate plugged in, and the cell says the '
         'uncertainty of the estimate is not integrated; under Student t the log ratio of two t densities at '
         'the residuals over the square root of V, and the cell says the t model is the one selected, never '
         'inferred from a reported standard deviation. A printed limit gives the log ratio of the '
         'probabilities of the reported event (below, above, or inside an interval) under each prediction, '
         'not a density at the limit and not zero; it is taken from the nearer tail in logarithms, with '
         'expm1 for the difference of two tails, so two cumulative values rounded to one are never '
         'subtracted. The qualifications the operands carry are read here as words: one that says unknown, '
         'unresolved or conflicting empties the ratio under any model; one that says only that a variance or '
         'covariance is estimated empties it under known normal and not under an estimating model; '
         'physical_measurement_identity_unknown is kept in the row and does not empty it, since one saved '
         'component can support one comparison without proving it independent of every other experiment. The '
         'cell always says it is a conditional log likelihood, not a probability of the claim, that one '
         'observation is not independent of the diagnostics made from it, and that it carries nothing about '
         'the target or about adding experiments.\n'
         'Empty and refused are kept apart. What the evidence lacks leaves cells empty with reasons. What '
         'makes the form itself wrong is refused before any cell is made: a number that is not finite, a '
         'point without a value or with a reason, an operand without source references, a point or a bound '
         'without measurement keys, a bound whose limits do not fit its relation, a supported or '
         'not_applicable verdict without references, a question of another kind, not_applicable on a '
         'question the kind requires. The sheet is checked against its closed form before it is returned.\n'
         'One arithmetic, tables per kind. grade_experimental_measurement is the arithmetic and takes the '
         'tables as arguments (the input and sheet forms, which questions are required and optional for a '
         'kind and quantity, which units a quantity admits), so another axis could call it with its own '
         'while the formulas, the uncertainty rules and the treatment of limits stay the same; grade_assay '
         'is its one caller in each copy. A kind is a row in ASSAY_TYPES, QUANTITY_KINDS, CRITERIA_BY_TYPE '
         '(the nine common questions, then its own, each worded in CRITERION_QUESTIONS), the unit table and '
         'the optional questions; it is added by adding rows, never by changing the calculation, and the '
         'forms are built from the same tables, so a quantity or question not in them cannot be entered. No '
         'kind is relabelled as another.\n'
         'The variation. The two copies hold grade_experimental_measurement line for line and differ only in '
         'their tables and in the form of a verdict. This copy has eight kinds: the six of the other copy '
         "and protein_signal (a ratio, difference or log ratio of signals, a band's display fraction or "
         'darkness; questions of assignment, response range, normalization and representation) and '
         'protein_amount (an amount, its difference or ratio, sites per monomer, an active fraction; '
         'questions of amount basis, preparation relationship, amount calibration and active-site '
         'stoichiometry, the last optional unless the quantity is sites per monomer or an active fraction). '
         'Here a verdict is a status with its references and nothing more. The other copy has six kinds, '
         "also admits the unit 'fold' for a rate ratio (the rate over the paper's own control), and lets a "
         'verdict carry a degree from 0 to 1 for how far its status holds. No cell reads the degree: cells '
         "open and close on the status alone, and the degree rides in the sheet's verdicts for what reads "
         'them further up, where a supported verdict counts for its degree in the weight of the result in '
         "the claim's score and in the resolution that credit reads. Its converters set the degree (the "
         'smallest of the members of a question, after the quote support has lowered it), and since the form '
         'a model fills there is built from the same input form, that form admits a degree too. A designer '
         'adds kinds as rows when supporting measurements (signals, amounts) are to feed the same dimensions '
         'as direct ones without being relabelled as them; and takes the degree where a verdict is made from '
         'a number that varies continuously (a measured value judged against a researched one, so a result '
         'just short of full agreement is not thrown out as a failure); a verdict that is a plain fact of '
         'the source needs none.\n'
         'Fixed numbers: none takes a decision. The unit tables and squared-unit spellings, the 2 in 2V, and '
         'the bounds 0 and 1 of the degree are definitions; a value that overflows leaves its cell empty as '
         'numerical_model_range.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_assay_grading.py',
              'grade_experimental_measurement: the nine cells, the guards and _evidence_comparison, and '
              'explicit_applicability, which still asks the product identity of an endpoint amount; the '
              'tables of eight kinds; _required_criteria, the optional questions of each quantity; '
              'interpretation_schema without a degree'),
             ('literature/experimental_activity_evidence_literature_assay_grading.py',
              'the same arithmetic line for line with six kinds; interpretation_schema with the optional '
              "degree; _quantity_unit_supported admitting 'fold' for a rate ratio"),
             ('literature/evolutionary_history_evidence_literature_assay_grading_inputs.py',
              'read_assay_grading_inputs: where each operand of the form comes from before this arithmetic '
              'runs'),
             ('literature/experimental_activity_evidence_literature_assay_grading_inputs.py',
              'the same reader for the six-kind copy'),
             ('literature/evolutionary_history_evidence_literature_assay_grading_storage.py',
              'populate runs grade_assay once and saves the sheet; _rows cuts each cell with only the '
              'verdicts its guard used'),
             ('literature/experimental_activity_evidence_literature_assay_grading_storage.py',
              'the same store for the six-kind copy'),
             ('literature/literature_perturbation_operands.py',
              'cells_schema uses operand_schema: a family of measurement hands its saved cells over in this '
              'operand shape'),
             ('literature/literature_*_converter.py',
              "convert_<kind> builds the six-kind copy's input for one kind of experiment and runs "
              'grade_assay on it'),
             ('literature/experimental_activity_evidence_literature_aggregation.py',
              'aggregate_a105 takes one chosen cell per experiment and dimension, refuses one whose '
              "dimension is not the metric's (DIMENSIONS of the sheet), and reduces across experiments by "
              'REDUCERS'),
             ('literature/evolutionary_history_evidence_literature_aggregation.py',
              'the same reduction for the eight-kind copy; annotation_scalar takes the overall total only '
              'when it is made of source_log_evidence_ratio cells and is dimensionless'),
             ('literature/*_evidence_literature_assay_grading_prompt.py',
              "the instruction lists, for each kind, the nine common questions and the kind's own in the "
              'words of CRITERION_QUESTIONS, so a kind added as rows is also described to the model'),
             ('literature/literature_unknown_classification.py',
              'field_question imports CRITERION_QUESTIONS from the six-kind copy: the same wording is what a '
              'question the sheet leaves unknown is checked against the source with'),
             ('literature/literature_credit_policy.py',
              'the commission to grade experiments names, for each experiment, one kind of ASSAY_TYPES')),
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_assay_grading/grade_assay/a_converter_puts_one_kind_onto_the_common_sheet_of_its_class.py',
               'who fills this input for each kind of experiment, and when one method needs no common sheet '
               'at all'),
              ('literature/lessons/evolutionary_history_evidence_literature_assay_grading_inputs/read_assay_grading_inputs/a_held_cell_or_printed_number_enters_the_common_sheet_as_one_operand_routed_by_its_quantity_keeping_its_limits_origin_and_measurements.py',
               'where the operands come from, and how their limits, origins, keys and qualifications are '
               'made'),
              ('literature/lessons/experimental_activity_evidence_literature_assay_grading_storage/LiteratureAssayGradingRepository/the_grading_store_saves_each_sheet_once_keeps_one_current_sheet_per_experiment_effect_and_hands_up_only_the_cells_asked_for.py',
               'how the sheet is saved, which sheet is current, and which verdicts travel with each cell'),
              ('literature/lessons/experimental_activity_evidence_literature_aggregation/aggregate_a105/a_total_across_graded_experiments_is_declared_arithmetic_over_the_one_cell_the_parent_chose_for_each.py',
               'what is done with these cells across experiments'),
              ('literature/lessons/literature_populated_grader/literature_populated_grader/the_judge_of_a_kind_makes_researched_values_gradual.py',
               'where a degree is made: a measured value judged on a scale against a researched one'),
              ('literature/lessons/literature_resolution/criterion_resolution/one_verdict_read_as_weight_for_the_score_and_as_resolution_for_credit.py',
               'where the degree is read, as weight for the score and as resolution for credit'),
              ('literature/lessons/literature_grading_instructions/grading_section/the_grading_instruction_is_built_from_the_graders_own_declaration_so_the_kinds_and_questions_it_shows_are_the_ones_the_form_takes.py',
               'how the instruction an Episode reads to grade is built from these same tables, so the kinds '
               'and questions it is shown are the ones the form takes'))}
