LESSON = {'topic': 'A measured rate corrected for what else contributes to it (a blank, a contaminant, the recovery '
          'of the measurement, the amount of molecule, a condition control, a second species in the same '
          'signal, a different reported endpoint) by one formula, each correction applied only when the '
          'meanings stated from the source make it apply, a correction the source already made run as its '
          'neutral value, and only the corrected value routed on',
 'use_when': 'making a reported rate comparable before it is judged: removing a background or contaminating '
             'contribution, dividing by a recovery or an amount, scaling by a control condition, taking out '
             'an interfering species that adds to the same readout, or putting two reports on one scale, '
             'where whether each correction may be applied at all depends on what the paper says about the '
             'numbers, and where papers report their numbers at different stages of correction',
 'files': ('task.py',),
 'shows': 'from function_library.literature.evolutionary_history_evidence_literature_activity_calculations '
          'import populate_corrected_activity\n'
          'from function_library.literature.evolutionary_history_evidence_literature_optical_calculations '
          'import calculate_nadh_optical_rate\n'
          '\n'
          'def corrected(**values):\n'
          "    inputs = {'values': values, 'covariance': None, 'variance_status': 'unknown',\n"
          "              'distinct_residual_variance': None, 'observation_model': 'none'}\n"
          "    return populate_corrected_activity(inputs)['cells']['corrected_activity']\n"
          '\n'
          '# every correction measured: (q - g) * v / (k * E * u)\n'
          "assert corrected(q=12.0, g=2.0, k=0.5, E=4.0, u=2.0, v=1.0)['value'] == 2.5\n"
          '# contaminant, recovery and condition already corrected by the source: their neutral values leave '
          'q / E\n'
          "assert corrected(q=12.0, g=0, k=1, E=4.0, u=1, v=1)['value'] == 3.0\n"
          '# an operand not supplied empties the cell with a reason; nothing is filled in\n'
          "assert corrected(q=12.0, g=None, k=1, E=4.0, u=1, v=1)['unavailable_reason'] == "
          "'correction_inputs_not_supplied'\n"
          '\n'
          'def optical(blank_role):\n'
          "    operands = {'version': 'a105_nadh_optical_rate_operands', 'sample_slope': -0.062, "
          "'blank_slope': -0.002,\n"
          "                'epsilon': 6.22, 'path_length': 1.0, 'covariance': None, 'covariance_status': "
          "'unknown',\n"
          "                'relation': 'applicable_extinction_relation', 'blank_role': blank_role,\n"
          "                'same_endpoint': 'same', 'matched_window': 'same',\n"
          "                'rate_window': 'source_supported_rate_interval', 'primitive_observation_refs': "
          '[None] * 4}\n'
          "    return calculate_nadh_optical_rate(operands)['net_depletion_rate']\n"
          '\n'
          '# the blank is subtracted only when the stated meanings make it a matched no-reaction background\n'
          "assert round(optical('matched_no_reaction_background')['value'], 6) == round(1000 * 0.06 / 6.22, "
          '6)\n'
          "assert optical('condition_reference')['unavailable_reason'] == 'blank_role_not_background'\n",
 'runs': 'python',
 'says': 'Point: a reported rate is made comparable by code that removes, with one written formula, what '
         'else contributes to it, and every correction in that formula is applied only when the meanings the '
         "Episode stated from the source's own passages make it apply. When one does not hold, the cell is "
         'empty and its reason names what failed; nothing is subtracted, divided or scaled on a guess, and a '
         'missing operand is never taken as zero. A correction the source has already made is not skipped or '
         "done twice: it is the same formula run at that correction's neutral value, recorded as an identity "
         'and not as a measurement. Where code routes a cell on by name, only a rate goes as a measured '
         'quantity; its variance travels beside it unrouted.\n'
         'What all of them share. The calculator is pure arithmetic on numbers a reader took from the '
         "source's bytes; the meanings (what a blank is, whether an endpoint is the same, whether a "
         'coefficient applies) are values of closed lists that the model chose, each with its supporting '
         'passages, and code tests those values. A variance is first-order propagation, J C J-transpose, of '
         'a covariance supplied for exactly these operands; with none supplied there is no variance, never '
         'one built on independence, and no matrix entry is clipped or repaired. A value that is not a '
         'finite float, or a nonzero exact value that rounds to zero, is empty with numerical_model_range. A '
         'malformed input raises with a code and a field; an unmet scientific premise never raises, it '
         'empties exactly the cells that need it.\n'
         'Three variants, and what was adjusted in each.\n'
         '1. The corrected rate (populate_corrected_activity). a = (q - g) * v / (k * E * u), per minute: q '
         'the net rate of the preparation (sample minus blank, uM/min), g a contaminating contribution '
         'measured on its own, k the recovery of the measurement, E the amount of the molecule (uM), u and v '
         'the test and reference response of a same-endpoint control that excludes the variable deliberately '
         'tested. k, E, u and v are physical denominators and must be positive (else it raises); q and g may '
         'be negative, since a noisy net rate below zero stays visible. Adjusted: the gate on meanings '
         'stands outside the calculator, whose docstring says the relationships must be established before '
         'it receives operands. It is called by three stores that settle the meanings in different ways. The '
         'store of an assay read straight from a source prefixes every cell with the condition '
         'source_role_assignments, adds the attributed rate q - g and the condition response u / v, empties '
         'every cell of the correction with endpoint_requires_different_model when the endpoint is growth, '
         "abundance, ligand binding or another measured endpoint (the code's comment: a phenotype, a static "
         'amount or an affinity is a different model even if the numbers look alike), and empties only the '
         'presence score and its index when the molecule is unresolved or the endpoint unknown or '
         'conflicting. The compiled sheet, which joins cells other readers saved, takes from the Episode a '
         'state for each correction stage and runs a stage already applied at its neutral value (g = 0, k = '
         '1, u = v = 1); a stage unknown or conflicting empties its operands (<stage>_stage_<state>); q is '
         'kept only when the background stage is already applied, so this path never subtracts a blank; a '
         'rate the source already divided by the amount is not passed as q, and is itself the corrected '
         'activity (formula source_already_corrected_amount_normalized_value) only when the other stages are '
         'all already applied; and a covariance is dropped '
         '(covariance_for_bypassed_correction_stages_unimplemented) once any neutral value stands in it; a '
         'distinct residual variance is added only when the Episode states it is additional variance on the '
         'corrected scale (else residual_variance_relationship_<state>). The store of one reported quantity '
         'calls the calculator with every operand empty, so a printed specific activity carries the '
         "correction's cells empty with their reasons. The arithmetic is in floats, and the propagated sum "
         'is taken with math.fsum so signed cross terms are not lost; the variance also adds a distinct '
         'residual variance of the corrected activity, and is formed whatever the stated variance status '
         '(the status gates only the presence score; the compiled sheet drops a covariance whose status is '
         'unknown before calling, the direct assay store does not).\n'
         '2. The optical rate (calculate_nadh_optical_rate). r = -1000 * (sample slope - blank slope) / '
         '(epsilon * path length) in uM/min, so a falling absorbance gives a positive depletion rate. '
         'Adjusted: the meanings are operands of the calculator and it names the first unmet one, in this '
         'order: a missing operand (missing_sample_slope, missing_blank_slope, missing_epsilon, '
         "missing_path_length), the extinction relation not applicable, unknown or conflicting, the blank's "
         'role unresolved or not a background (blank_role_not_background for a condition reference or an '
         'omitted component), the endpoint not the same or unknown, the window not matched or unknown, the '
         'rate window not a source-supported rate interval. Only matched_no_reaction_background is '
         'subtracted, once. The reader has already emptied a slope whose signal is not an absorbance slope, '
         'and its own reasons stay with the sheet as input_unavailable_reasons. Every cell carries the five '
         'meanings as stated (relation=..., blank_role=..., and so on). There is no neutral value for the '
         'blank: with no blank slope the cell is empty; a rate the source printed already net of its blank '
         'is the q of the corrected-rate reader. Epsilon and the path length are conversion operands of the '
         'signal, not the recovery k. The arithmetic is on exact fractions (the docstring: this avoids '
         'intermediate overflow and keeps signed covariance cross terms), symmetry of the covariance is '
         'compared on the numbers as written before they become floats (the comment: distinct large integers '
         'must not round to the same float), a covariance whose status is unknown gives no variance '
         '(covariance_status_unknown), a known or estimated one does and the cell says which '
         '(covariance_status=...), and operands that share one observation must agree in dimension, value '
         'and covariance rows, which the calculator checks again rather than trusting the reader. Neither a '
         'positive rate nor a covariance establishes that the trace was linear or an initial rate.\n'
         '3. The comparison of two reports (populate_measurement_comparison). Two corrections. To a common '
         'scale: converted = c * the canonical value, where c is the common coefficient over the detected '
         'coefficient, both printed in the source (or the stated unit coefficient one), for a conversion '
         'supported in the same direction; the identity conversion is the neutral value, multiplier one, and '
         'may carry no coefficient; the quantity kind must be one of the four rate kinds and its canonical '
         'unit the common unit; a bound or a range is not converted, an approximate point is converted and '
         'marked approximate. For a second species in the same signal: the reading is modelled as y = h + s '
         '* alpha * f, with alpha = epsilon_nuisance / epsilon_signal, f the measured amount of the '
         'interfering species and s plus or minus one; observed_interference = s * alpha * f and '
         'corrected_estimate = y - s * alpha * f. It needs both coefficients as points, a nonzero signal '
         'coefficient, a measured nuisance amount (else nuisance_quantity_unmeasured), the same unit and '
         'normalization for signal and nuisance, and four separate declarations: that the raw signal is such '
         'a mixture, that the coefficients apply to this assay, that the mixture applies on the scale of the '
         'selected estimate (a fitted asymptote or a mean is not the raw reading), and that the nuisance '
         "amount belongs to this measurement; the code's comment keeps the optical physics and the "
         'fitted-estimate applicability as separate declarations. Adjusted: a meaning here has a third '
         'level. Unknown or conflicting empties the cell; supported fills it; a stipulated sensitivity fills '
         'only the conditional fields and sets the status to conditional_scenario, so a correction made on a '
         'stipulation is never read as established. Two cells turn the question around and are always '
         'scenarios: the interference y - H the signal report would have to contain for its true value to '
         "equal the other report's H, and the nuisance amount (y - H) / (s * alpha) that would be. They take "
         "the other report as the anchor, converted back to the signal report's scale, and need two "
         'stipulations, each supported or stipulated: that the common rate is equal and that the mixture is '
         'linear on the estimate scale. The corrected estimate is never put in place of the reported value '
         'in the comparison (a fixed remaining limit of the sheet says so); a side may instead be declared '
         'corrected_endpoint_supported. These cells carry a contribution key of their own, apart from the '
         "comparison's. The arithmetic is exact on fractions, symmetry is compared exactly and positive "
         'semidefiniteness is decided by exact elimination with no tolerance, and a covariance document '
         'whose status is unknown is an unavailable block.\n'
         'Which adjustment a designer wants. Put the gate on meanings inside the calculator, as the optical '
         'rate does, where one reader states every meaning the arithmetic turns on; keep the calculator '
         'plain and let each caller empty cells, as the corrected rate does, where several callers settle '
         'the meanings differently. Run an already applied correction at its neutral value wherever sources '
         'report numbers at different stages of correction, so one formula serves them all and the sheet '
         'says which stage was an identity. Give the meanings a stipulated level, as the comparison does, '
         'where a designer wants to ask what a correction would change without it counting as established. '
         'Work on exact fractions where operands are printed decimals and large values or cancelling cross '
         'terms could lose the result in floats; floats with an exact summation of the cross terms serve '
         'where the operands are already floats.\n'
         'Where the cells go. Of the optical cells only the net rate is routed: the compiled sheet may take '
         'it as q, and the grading inputs send it to the activity-rate grader as a rate or a rate '
         'difference, whose instruction says an optical NADH-depletion rate stays its measured reporter '
         'endpoint unless coupling and attribution evidence establishes the claimed reaction. Of the '
         'corrected-rate cells the compiled sheet may take the net rate or the corrected activity as q and '
         'the operand cells for their own roles, never a variance, precision or presence cell. The comment '
         'beside the routes gives the reason: variance, error bars and earlier evidence scores are not '
         "measured effects. The grader's routes do not name the corrected-rate sheet's cells, so for those "
         'cells this restriction holds only in the compiled sheet.\n'
         'Fixed numbers: 1000 converts millimolar to micromolar; 0 and 1 are the identities of the formula '
         "(nothing subtracted, nothing scaled); s is plus or minus one by the model's definition; the "
         'allowance of 64 machine epsilons times the matrix size on the smallest eigenvalue of the scaled '
         'covariance (6 for the corrected rate, 4 for the optical rate) only lets the test for positive '
         'semidefiniteness ignore eigensolver rounding and changes no entry. No decision of an Episode turns '
         'on any of them.',
 'seen_in': (('literature/experimental_activity_evidence_literature_activity_calculations.py',
              'the same corrected-rate calculator in the other kind of evidence, without the comments'),
             ('literature/evolutionary_history_evidence_literature_assay_inputs.py',
              'read_assay_inputs: the six operands read from the source, the endpoint as a listed meaning '
              'with passages, and the variance status stated by the Episode with a supporting passage (the '
              'covariance document itself carries no status, unlike the optical and comparison documents)'),
             ('literature/experimental_activity_evidence_literature_assay_inputs.py',
              'the same reader in the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_optical_calculations.py',
              'calculate_nadh_optical_rate and _rate_reason: the gate on the five meanings inside the '
              'calculator, in a fixed order; exact fractions; no variance with an unknown covariance status'),
             ('literature/experimental_activity_evidence_literature_optical_calculations.py',
              'the same optical calculator in the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_optical_inputs.py',
              'read_optical_rate_operands: the signal-kind gate on the two slopes and the calculation_inputs '
              'that hand the five meanings to the calculator; the covariance document states its own status'),
             ('literature/experimental_activity_evidence_literature_optical_inputs.py',
              'the same optical reader in the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_measurement_comparison_calculations.py',
              'populate_measurement_comparison: converted_left and converted_right (the common scale), the '
              'spectral multiplier, observed interference, corrected estimate and the two scenario cells; '
              'the stipulated level and the separate contribution key'),
             ('literature/experimental_activity_evidence_literature_measurement_comparison_calculations.py',
              'the same comparison calculator in the other kind of evidence, without '
              'measurement_comparison_cell_schema'),
             ('literature/evolutionary_history_evidence_literature_measurement_comparison_inputs.py',
              '_quantity: the two extinction coefficients are read against their own unit table, and one '
              'whose stated quantity kind is not an extinction coefficient is emptied '
              '(source_semantics_unknown); _conversion: the identity conversion as multiplier one and a '
              'fixed reaction scale as the ratio of two printed coefficients, each only when supported in '
              'the same direction'),
             ('literature/experimental_activity_evidence_literature_measurement_comparison_inputs.py',
              'the same comparison reader in the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_assay_storage.py',
              'LiteratureAssayRepository.populate: the endpoint and scope gates applied around the '
              'corrected-rate calculator, the attributed rate and the condition response'),
             ('literature/evolutionary_history_evidence_literature_compiled_assay_calculations.py',
              'populate_compiled_assay: the correction stages turned into neutral operands before the '
              'calculator is called, and the covariance dropped where a neutral value stands'),
             ('literature/evolutionary_history_evidence_literature_quantity_storage.py',
              'calls the corrected-rate calculator with every operand empty beside a printed specific '
              'activity'),
             ('literature/evolutionary_history_evidence_literature_compiled_assay_inputs.py',
              "ALLOWLIST: the optical net rate and the assay's net rate or corrected activity may stand as "
              'q; no uncertainty cell stands for any role'),
             ('literature/evolutionary_history_evidence_literature_assay_grading_inputs.py',
              'EFFECT_ROUTES: only net_rate of the optical cells goes to the activity-rate grader, with the '
              'comment that variances are not measured effects')),
 'leads_to': (('literature/lessons/literature_perturbation_calculations/populate_source_restoration/the_calculator_of_a_family_fills_cells_and_judges_nothing.py',
               'the pattern every calculator of a family follows: cells with a formula, an origin and a '
               'reason, and no judging'),
              ('literature/lessons/evolutionary_history_evidence_literature_compiled_assay_calculations/populate_compiled_assay/a_correction_a_measurement_already_carries_is_an_identity_and_every_part_that_can_be_formed_is_kept.py',
               'the neutral values in full, with every partial quantity the compiled sheet keeps'),
              ('literature/lessons/evolutionary_history_evidence_literature_assay_storage/LiteratureAssayRepository/what_fills_a_cell_and_what_empties_it_in_the_corrected_rate_sheet.py',
               'the gates the store puts around the corrected-rate calculator, cell by cell'),
              ('literature/lessons/evolutionary_history_evidence_literature_activity_calculations/populate_corrected_activity/the_uncertainty_of_a_corrected_rate_comes_only_from_a_supplied_covariance.py',
               'the variance, standard uncertainty and precision of the corrected rate and what they refuse'),
              ('literature/lessons/evolutionary_history_evidence_literature_activity_calculations/populate_corrected_activity/a_presence_score_is_given_only_under_a_declared_model_and_stays_a_proposed_index.py',
               'the two cells of the corrected rate that need a declared observation model'),
              ('literature/lessons/evolutionary_history_evidence_literature_optical_inputs/read_optical_rate_operands/one_printed_number_read_for_two_operands_is_one_observation_and_the_covariance_of_the_four_comes_from_a_document_that_names_them.py',
               'where the optical operands that share an observation and their covariance come from'),
              ('literature/lessons/evolutionary_history_evidence_literature_measurement_comparison_calculations/populate_measurement_comparison/two_reports_of_one_quantity_are_put_on_one_scale_and_compared_in_steps_each_open_only_under_what_it_needs.py',
               'what is done with two reports once they stand on one scale'),
              ('literature/lessons/evolutionary_history_evidence_literature_assay_grading_inputs/read_assay_grading_inputs/a_held_cell_or_printed_number_enters_the_common_sheet_as_one_operand_routed_by_its_quantity_keeping_its_limits_origin_and_measurements.py',
               'how a grader takes a cell by the quantity it measures, and why a variance, an error bar or '
               'an earlier score never stands as a measured effect'))}
