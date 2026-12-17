LESSON = {'topic': 'A comparison of a test arm with a reference arm carries a named alternative explanation worked '
          'out beside it on a model the Episode declared, and every number that rests on an assumption '
          'rather than on what was measured is kept in conditional_value, never in value, from the '
          'calculator through the store to the grader',
 'use_when': 'assessing whether a test construct or condition does more than a reference when a simpler '
             'explanation could produce the same difference (here: it only binds the substrate better and so '
             'is more occupied), so that the result says both what differs and how much of it the '
             'explanation leaves; and any time arithmetic can be done whose meaning rests on a stipulated '
             'scenario, a proposed value or a premise the source does not state, and that number must not '
             'reach a later reader looking like a measurement',
 'files': ('task.py', 'messages/final_to_parent.py'),
 'says': 'Point: populate_common_assessment contrasts two arms and, beside the contrast, computes the named '
         'alternative on a model the Episode declared, so one sheet says what differs and how much of the '
         'difference the alternative leaves. A cell whose number rests on a stipulated sensitivity scenario, '
         'a model declared only as a conditional sensitivity, or a free substrate concentration that was '
         'proposed and not reported, holds its number in conditional_value with the status '
         'conditional_scenario and an empty value. The same protection holds at every step after: the store '
         'hands the row up unchanged, and a grader that takes the cell takes its number only from value, so '
         'a scenario arrives there as unavailable. It judges nothing: no probability, no grade, and '
         'annotation_credit is null.\n'
         "Circumstance. Use it for a question of the form 'does the test do more than the reference, and is "
         "that only because of X', where X has a physical model. Where the question is the absolute "
         'corrected activity of one assay built from partly corrected operands, the within-assay compilation '
         'of the same store is the design; the two are two views of one store and one operation, told apart '
         "by the request's population version, and a request for one view is never answered with the sheets "
         'of the other.\n'
         'The estimates. For each arm the form names ten quantities (product, reporter, kcat, Km, Kd, free '
         'substrate, background, recovery, active fraction, nuisance response), each null or one selection, '
         'with no field for a number. The product, the reporter, kcat and Km can only be received '
         'components, cells another family saved (a product-coupling activity, a kinetic parameter), taken '
         'as the lesson on operands from saved sheets teaches; a received product, reporter, kcat or Km must '
         "name the arm's own construct, and is refused when it names another and left unavailable when its "
         'construct is unresolved. The recovery may be a received recovery cell, but such a cell is always '
         "unavailable here (correction_conversion_unimplemented), because it does not say which arm's "
         'measured population it belongs to. The other six are read straight from a source (the recovery may '
         "also be the received cell above): a row label that must be the arm's own construct (except for a "
         'free substrate), a quantity label, a unit and the numeral, in one table cell with its row label to '
         'the left in the same row, or inside one record that holds no other number once those passages are '
         "blanked; a Kd's label must read Kd and it needs a method passage; a printed spread must sit in the "
         'same cell and is kept as a reported spread, never as a covariance. A value is an exact fraction; '
         'an estimate is a point only with no reasons, and its reasons are kept in two lists, what the '
         'source does not give and what the code does not yet do, so missing evidence and unbuilt arithmetic '
         "are never confused. A value from a supplied model has the origin 'proposed'.\n"
         'The contrasts: the product ratio, the reporter ratio, productive use (product over reporter, test '
         "over reference), the kcat ratio and the kcat/Km ratio. Each cell's meaning says what it does not "
         'establish (the product ratio is not isolation of a molecular effect, reporter consumption alone '
         'does not establish product formation, the fitted turnover and efficiency hold under the '
         "constructs' stated protocols, the low-substrate efficiency is not an observed physiological rate). "
         'Each is emptied with its reason when the stated endpoint or normalization of its group is unknown, '
         'incompatible or conflicting, or the two arms are not the same construct or an intended variant; '
         'productive use also needs the product and the reporter to be an author-assigned pair. Each '
         "estimate is also returned as its own native cell with the source's report, so a non-detection "
         'stays a non-detection and is never made a zero: the printed number stays in value and '
         'native_semantics says it is a non-detection.\n'
         'The alternative, on the declared model (kind one_site_equilibrium; scope supported_physical or '
         "conditional_sensitivity; the two arms' substrate as one owner or two; its uncertainty a fixed "
         'scenario or a selected estimate; each assumption supported, stipulated, unknown or conflicting): '
         'occupancy theta = S / (S + Kd) in each arm, their ratio, the binding-only prediction error '
         '(product ratio minus occupancy ratio), the post-binding residual ratio (product ratio over '
         'occupancy ratio, the activity left after the modelled occupancy difference, whose cause is not '
         'identified) and its logarithm, and a fully corrected contrast that also removes background, '
         'recovery, active fraction and nuisance response and needs a supported factorization and supported '
         'correction relationships. An absent model, or a needed assumption unknown or conflicting, empties '
         'what rests on it. A model declared supported_physical with a stipulated assumption contradicts '
         'itself and is refused (common_supported_model_has_stipulated_assumptions).\n'
         'The uncertainty of the log residual. A first-order variance with the exact gradient; gradient '
         'entries of roles that share an owner key are added before the quadratic form, so a substrate '
         'concentration shared by both arms is one variable and its correlation is not counted twice. The '
         'covariance is the first document whose owners include every needed owner, read and multiplied as '
         'fractions (joint_covariance_not_selected, joint_covariance_incomplete, covariance_status_unknown, '
         'positive_variance_required otherwise). From it come a standardized residual and its square, which '
         'assume no reference distribution and are not a p-value. When the substrate is a fixed scenario the '
         'variance excludes that uncertainty, so these cells are conditional too.\n'
         'Dependence is listed, not assumed away: estimates with one owner key are a shared primitive, the '
         'sampling relationship of all estimates is stated (sampling_unknown when unknown), and a product '
         'and a binding constant are complementary endpoints, which do not by themselves give independent '
         'replication.\n'
         'One list of cells. The request holds requested_cells and the store refuses it unless it equals the '
         'list the parent assigned (common_assessment_requested_subset_mismatch). The calculator works out '
         'every cell and the sheet keeps only the requested ones; reading the sheet back checks that its '
         'cells are exactly that list. An estimate whose exact value and float disagree refuses the call '
         'even if no requested cell uses it.\n'
         "Handed up and taken. Each requested row goes up with the sheet's relationship and model meanings, "
         'the owner, population and assay identity of each estimate, a formula code (the component with '
         '_common_assessment) and the identity of the covariance document (roles, owner keys, units, '
         'dependency keys, status, origin, basis) but not its matrix. A grader may name a saved '
         'common-assessment cell as a received component; it takes a value only from a row whose status is a '
         'point or populated and whose native meaning is not a non-detection, a negligible value, unknown or '
         'conflicting, so a conditional scenario is taken as unavailable (native_component_unavailable) and '
         'a non-detection as native_reported_nondetection_is_not_point.\n'
         'The same device elsewhere. The measurement validation puts its plug-in deviation in '
         "conditional_value, status 'conditional', interpretation conditional_plugin, whenever one of three "
         'readings of the source is not the one the arithmetic needs (the mean and the precision of one '
         'population, the CV divided by that displayed mean, the recovery in the same standard context); the '
         'arithmetic is the same either way, only where the number sits changes. There the premise is a '
         'reading of what the source states; here it is an assumption of a declared model. A designer uses '
         'the device whenever a number can be computed but what it means rests on something not established, '
         'so that it stays visible and cannot be taken as measured.\n'
         'Fixed numbers: the positivity of S, Kd, recovery, active fraction and nuisance response, a '
         'background not negative and an active fraction at most one are the physical domains of those '
         'quantities. The logarithm of the residual is taken through log1p when the ratio is within one half '
         'of one, which only keeps a small contrast from rounding away. No decision of an Episode turns on '
         'any of them.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_compiled_assay_calculations.py',
              'populate_common_assessment: model_reasons decides conditional, cell puts the number in '
              'conditional_value, the contrasts, the alternative, the pooled gradient and the dependence '
              'list; common_assessment_sheet_schema'),
             ('literature/experimental_activity_evidence_literature_compiled_assay_calculations.py',
              'the same code for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_compiled_assay_inputs.py',
              'common_assessment_population_schema (requested_cells, the model, the relationships); '
              'read_common_assessment_inputs; _common_source_estimate: how a table cell or a record becomes '
              'an estimate; _common_received_estimate; _common_covariance: the exact reading of a document'),
             ('literature/experimental_activity_evidence_literature_compiled_assay_inputs.py',
              'the same code for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_compiled_assay_storage.py',
              '_populate_common: requested_cells compared with the assignment; _read_common_bound: the cells '
              'are the requested list and a conditional cell has no value; _project_common_saved and '
              'common_assessment_cells_schema: the row that goes up, the matrix left out; fact_cells hands a '
              'reader only the cells that were requested when the sheet was made and are requested now'),
             ('literature/experimental_activity_evidence_literature_compiled_assay_storage.py',
              'the same view in the copy that keeps its own custody'),
             ('literature/literature_compiled_assay_prompt.py',
              'COMMON_ASSESSMENT_TASK: distinguish supported assumptions from stipulated scenarios and keep '
              'conditional calculations from being presented as measured corrections'),
             ('literature/literature_task_families.py',
              'ROWS: literature_common_assessment_cells on the same store and operation as the compiled '
              'sheet'),
             ('literature/evolutionary_history_evidence_literature_assay_grading_inputs.py',
              "_component: how a received cell's status, value and native meaning are read"),
             ('literature/evolutionary_history_evidence_literature_measurement_validation_calculations.py',
              'cell and the plug-in loop: the same conditional_value when a stated reading is not the one '
              'the arithmetic needs'),
             ('literature/experimental_activity_evidence_literature_measurement_validation_calculations.py',
              'the same code for the other kind of evidence')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_compiled_assay_storage/LiteratureCompiledAssayRepository/an_operand_from_another_familys_sheet_is_named_by_sheet_and_component_kept_as_received_and_known_by_where_it_was_read.py',
               'how the received estimates are taken, kept and known by owner'),
              ('literature/lessons/literature_perturbation_calculations/populate_source_restoration/the_calculator_of_a_family_fills_cells_and_judges_nothing.py',
               'the pattern: cells with a formula, an origin and a reason, and no judging'),
              ('literature/lessons/evolutionary_history_evidence_literature_compiled_assay_calculations/populate_compiled_assay/a_correction_a_measurement_already_carries_is_an_identity_and_every_part_that_can_be_formed_is_kept.py',
               'the other view of the same store: the absolute corrected activity of one assay'),
              ('literature/lessons/experimental_activity_evidence_literature_compiled_assay_inputs/read_compiled_assay_inputs/a_covariance_document_is_checked_on_floats_with_an_allowance_or_on_fractions_with_none.py',
               'why this view reads its covariance as exact fractions with no allowance'),
              ('literature/lessons/evolutionary_history_evidence_literature_compiled_assay_calculations/common_assessment_sheet_schema/numbers_nobody_asked_for_are_masked_in_the_context_a_sheet_hands_up_and_the_sources_stay_with_the_host.py',
               'the context the sheet hands up beside its cells'),
              ('literature/lessons/evolutionary_history_evidence_literature_measurement_validation_calculations/populate_measurement_validation/a_squared_deviation_from_a_cv_and_a_recovery_pair_is_a_supported_estimate_only_when_three_stated_links_hold.py',
               'the same device where the premise is a stated reading of the source'),
              ('literature/lessons/evolutionary_history_evidence_literature_assay_grading_inputs/read_assay_grading_inputs/a_held_cell_or_printed_number_enters_the_common_sheet_as_one_operand_routed_by_its_quantity_keeping_its_limits_origin_and_measurements.py',
               'what the grader does with a received cell'))}
