LESSON = {'topic': "A method whose own result is that something was seen fills no effect: the paper's statement "
          "travels beside the sheet and gives the direction at the method's full value, its signal over the "
          "paper's own negative control is judged on a scale of ratios, and its questions are the other ways "
          'the same signal can appear without the claimed interaction; adjusted where the method can also '
          'report a constant, where it sits in a class of measuring methods, and where its ratio is noisy or '
          'has a background of its own',
 'use_when': 'putting a method whose result is a seen or not seen observation (a partner found with a bait, '
             'growth or a reporter in a host cell, puncta, two labelled proteins found together, a candidate '
             'enriched near a bait, an energy transfer, a reconstituted reporter, a band of activity in a '
             'gel) onto a common sheet whose effect is a number, so that nothing is invented for the number, '
             "the stated result still pushes the score up or down, a fold over the method's own control is "
             'judged as a ratio, and the quality questions are aimed at the ways the signal arises without '
             'the claim',
 'files': ('task.py', 'credit.py'),
 'seen_in': (('literature/literature_pulldown_converter.py',
              "the plainest case: the docstring paragraph 'The effect is QUALITATIVE', STATEMENTS, "
              'NULL_REASONS, the qualitative_effect convert_pulldown returns (statement, support_refs, '
              'fold_enrichment), direction_field_support from prey_in_eluate; _judge_enrichment (fold over '
              'the control capture, full at 3, conflicting at or below 1, linear in the log, also limited by '
              '(fold - 1) over its standard error over SPREAD_Z_FULL 2); _judge_wash (salt linear in the '
              'square root from 50 to 150 mM, detergent linear from 0 to 0.05 percent, the weaker of the '
              'two, never conflicting); _judge_wash_count (linear from 0 to 3, a stated none conflicting); '
              '_judge_replicates'),
             ('literature/literature_pulldown_grader.py',
              "INTERACTION turns the fact prey_detected_in_eluate into native 'interaction' with "
              "'interaction_refs'; the fold with its SD and SEM kept apart and recorded only when a fold is "
              'stated; _negative_control reads two facts: a prey stated present in the control, or a control '
              'stated not done, conflicts, a prey stated absent is supported, and a control done with no '
              'result stated is unknown'),
             ('literature/literature_pulldown_criteria.py',
              'seventeen questions: a prey stuck to beads or tag (negative_control, bait_minus_control), a '
              'failed assay (positive_control, input_lane), a tag, nucleic acid or antibody artefact '
              '(reciprocal, competition, nuclease, specificity), the wash and incubation, the protein state '
              '(expression_level, direct_interaction), the fold, quantification, replicates; three rules '
              "named as open to an expert's other choice (overexpression conflicts expression_level, a prey "
              'in the negative control conflicts, loss after nuclease conflicts); the percent of the input '
              'is kept and judged by nothing, since true partners are often recovered at well under one '
              'percent'),
             ('literature/literature_pulldown_record.py',
              'the stated-result fact prey_detected_in_eluate among fourteen facts; no constant field'),
             ('literature/literature_pulldown_extraction.py',
              'the form of that record; no constant is asked'),
             ('literature/literature_y2h_converter.py',
              'the same placement with reporter_fold beside the statement; _judge_fold: activity of the pair '
              'over the negative control, full at 10, conflicting at or below 2 (the zero end set at the '
              "twofold variation of the empty-vector background, where a pull-down's is 1), linear in the "
              "log, not rescaled by the positive control's window (that measures the reporter's sensitivity, "
              'not whether the pair stands out of the noise), limited by its standard error from the two '
              "activities' relative errors in quadrature; _judge_growth_titre: dilution factor of the most "
              "dilute growing spot over the control's, full at 100, conflicting at or below 1, log because "
              "dilution is geometric; each read-out not applicable when the other is the paper's; "
              "_judge_bait_alone_three_at: scoring 3-AT over the test's 3-AT when the test was stricter"),
             ('literature/literature_y2h_grader.py',
              "native 'interaction' from interaction_detected; the fold recorded with every stated SD and "
              'SEM of the two activities, only when both activities are stated'),
             ('literature/literature_y2h_criteria.py',
              'twelve questions: bait or prey activating alone, a sticky or unrelated partner, a failed '
              'system (positive_control, nonselective_growth, expression_verified), one orientation, one '
              'reporter, the fold or the titre, replicates; the claim judged is that the two proteins '
              "interact in yeast, and the positive control's activity, the incubation and the hybrid system "
              'are kept and judged by nothing'),
             ('literature/literature_y2h_record.py',
              'the stated-result fact interaction_detected; the activities of pair, negative and positive '
              'control as three fields'),
             ('literature/literature_y2h_extraction.py', 'the form of that record; no constant field at all'),
             ('literature/literature_pla_converter.py',
              'the placement with puncta_fold_over_control beside the statement; _judge_enrichment: puncta '
              'per cell of the test over the control, full at 3, conflicting at or below 1, linear in the '
              'log; a control of 0 with a test above 0 is full; limited by the difference of the two means '
              'over its standard error over 2; _judge_specificity: the fall of the SPECIFIC puncta (test - '
              'knockdown) / (test - control), full at 70 and conflicting at or below 20 percent, linear in '
              'the percent, both ends multiplied by the stated depletion over 100, and the total fall (never '
              'larger) used when the control is not stated or the test is not above it; _judge_cells min(1, '
              'sqrt(n / 50)); a p-value is not used, because a test over cells is pseudoreplicated (many '
              'cells give a small p for a small effect)'),
             ('literature/literature_pla_grader.py',
              "native 'interaction' from proximity_signal_detected; records the counts, their quotient (None "
              'when the control is 0), the total fall and the depletion'),
             ('literature/literature_pla_criteria.py',
              'thirteen questions: one antibody alone, no primary antibody, a cross-reactive antibody (the '
              'knockdown), crowding in a small compartment, two species of antibody, validation, blind '
              "counting, a named test, cells and replicates; the amplification time (it changes a punctum's "
              'size, not the count), cell system, fixation and software are kept and judged by nothing'),
             ('literature/literature_pla_record.py',
              'the stated-result fact proximity_signal_detected; three counts of puncta per cell in one '
              'unit'),
             ('literature/literature_pla_extraction.py',
              'the form of that record; a control of 0 puncta may be stated, every other number above 0'),
             ('literature/literature_colocalization_converter.py',
              'the placement with enrichment_ratio beside the statement; _judge_readout: three numbers as '
              'three views of one result (fraction 80 to 10 percent and Pearson 0.7 to 0.2 linear, '
              'enrichment 3 to 1 linear in the log), the BEST degree counts and it conflicts only when every '
              'stated number is at its zero end, because a coefficient reads low for a small focus in a '
              'large cell; the sheet criterion above it keeps the weakest member, so that a weak member is '
              'not averaged away; objects counted min(1, sqrt(n / 100))'),
             ('literature/literature_colocalization_grader.py',
              "native 'interaction' from colocalization_observed; every readout number recorded and none "
              'judged; for purified proteins the expression fact is taken as not applicable, since purified '
              'proteins have no expression level'),
             ('literature/literature_colocalization_criteria.py',
              'seven questions: an unrelated protein recruited, the site kept without the partner, a native '
              'third protein bridging the two (binding-region mutant, following a moved partner, a '
              'heterologous host or purified proteins), expression level and tag, objects and replicates; '
              'nearness within about 250 nm, not contact'),
             ('literature/literature_colocalization_record.py',
              'the stated-result fact colocalization_observed; the system as two facts so a check can cite '
              'it'),
             ('literature/literature_colocalization_extraction.py',
              'the form of that record; each readout number of the test condition only, with its own range'),
             ('literature/literature_proximity_converter.py',
              'the placement with fold_enrichment beside the statement; _judge_fold: full at 4 (a log2 fold '
              'of 2) and conflicting at or below 1, linear in the log, the full end raised to 8 '
              '(FOLD_FULL_AGREEMENT_UNMATCHED) when the paper says the control does not match the bait (free '
              "enzyme, no biotin or peroxide), since a candidate that only shares the bait's compartment is "
              'enriched over such a control: a limit chosen by a stated fact about how the number was made; '
              '_judge_fdr 1 to 10 percent linear (already a calibrated fraction of false calls); '
              '_judge_expression 2 to 10 linear in the log, low expression not penalised (it costs '
              'sensitivity, a missed neighbour, not a false proximity); a stated rate that may be the '
              'cut-off of the whole hit list, and a fold from isobaric labelling that understates the true '
              'one, are judged as stated, since both err on the strict side and a correction would need a '
              'number with no standard value'),
             ('literature/literature_proximity_grader.py',
              "native 'interaction' from candidate_enriched; the fold recorded as a ratio (a log2 value "
              'converted) beside fold_over_matched_control, which the grader records and does not judge'),
             ('literature/literature_proximity_criteria.py',
              'twelve questions: the free enzyme (ligase-only control, unrelated or mislocalised bait), no '
              'labelling, biotinylation and capture, expression and localisation of the fusion, an '
              'independent validation; nearness within about 10 to 20 nm; the labelling time is not asked, '
              'since the harm of a long labelling is what the controls and the fold already measure'),
             ('literature/literature_proximity_record.py',
              'the stated-result fact candidate_enriched and the fact fold_over_matched_control beside the '
              'number it qualifies'),
             ('literature/literature_proximity_extraction.py',
              'the form of that record; the model is told to state whether the enrichment is over a matched '
              'control'),
             ('literature/literature_bret_converter.py',
              'two cases: with an apparent KD or Ki (taken in that order) the effect is filled under its own '
              'measurement key and no statement is carried; without, qualitative_effect with '
              'signal_over_control; _judge_signal: pair over control, full at 3, conflicting at or below 1, '
              'LINEAR in the quotient (the net signal relative to the control), taken NET of the donor-only '
              'ratio, (pair - donor) / (control - donor), when the ratios are stated raw; a separate '
              "significance, the difference over its standard error, 3 to 1; bret50 specificity, control's "
              "BRET50 over the pair's, 3 to 1 linear in the quotient, convex on the log scale, so a gap "
              'within the twofold scatter of BRET50s gets little; titration points, range on the share of '
              'the plateau x / (1 + x); R squared 0.95 to 0.50, gentle because a poor fit widens BRET50 and '
              'invents no binding (R squared cannot tell random collision apart, which is why the direct '
              'tests are asked); tracer over its KD 1 to 10; the expression level as a number is not '
              'collected, because luminescence and fluorescence units are instrument-specific and no value '
              'compares between papers, so only the fact that expression was measured is asked'),
             ('literature/literature_bret_grader.py',
              "native 'interaction' from interaction_detected; the BRET50s, ratios and their spreads "
              'recorded for the sheet'),
             ('literature/literature_bret_criteria.py',
              'seventeen questions built around random collision of over-expressed proteins in one membrane '
              '(bystander BRET), which rises in a straight line with the acceptor-to-donor ratio: donor and '
              'acceptor alone, a non-interacting pair, both orientations, saturation, enough ratios on both '
              'sides of BRET50, expression in the same cells, a direct bystander test; two questions not '
              'applicable without a BRET50 or a Ki'),
             ('literature/literature_bret_record.py',
              'the stated-result fact interaction_detected; ratios kept apart from the few concentration '
              'fields'),
             ('literature/literature_bret_extraction.py', 'the form of that record; a BRET50 is never a KD'),
             ('literature/literature_split_reporter_converter.py',
              'two cases as in BRET: with an apparent KD (measurement key split_reporter_kd) the effect and '
              'its variance are filled and no statement is carried; without, qualitative_effect with '
              'signal_over_negative_control; _judge_signal_to_background full at 10, conflicting at or below '
              '2, linear in the log (10 parts split luciferase from split fluorescent proteins, 2 is the '
              'scatter of a transfected-cell readout); _judge_negative_control_ratio full at 5, conflicting '
              'at or below 1.5 (expression differences alone give about 1.5); a partner held fixed raises '
              'the apparent constant by (1 + 0.5 x held / constant), judged on the log of that bias, full '
              'with the held partner at or below the constant and conflicting at ten times it; the '
              'expression ratio of the tested and control fusions is not collected (rarely stated, and a '
              'scale for it would be a number with no research behind it), only whether the paper says '
              'expression was not comparable'),
             ('literature/literature_split_reporter_grader.py',
              "native 'interaction' from interaction_detected; titration_series and titration_range not "
              'applicable (no_apparent_kd_reported) for a record with no constant'),
             ('literature/literature_split_reporter_criteria.py',
              'fifteen questions, each another way the two halves meet: halves alone, an unrelated pair, a '
              'non-binding mutant, crowding or expression (ratio over the negative pair with comparable '
              'expression), one fusion geometry, a dead assay; titration_series and titration_range exist '
              'only when a constant is reported, while saturable_titration and reversible_reporter are plain '
              'facts asked of every record'),
             ('literature/literature_split_reporter_record.py',
              'the stated-result fact interaction_detected; kd and kd_spread mostly unavailable'),
             ('literature/literature_split_reporter_extraction.py',
              'the form of that record; a constant cited from another method is not stated'),
             ('literature/literature_zymogram_converter.py',
              "the same placement in the activity_rate class: quantity kind 'rate' with no effect "
              '(KIND_WITHOUT_EFFECT), reason qualitative_assay_reports_no_rate_or_constant, '
              'qualitative_effect with no number beside it, the same three statement words read as activity '
              'detected, not detected, not stated; _judge_band_position: band mass over expected mass on the '
              'absolute natural log of the ratio, full within 1.2, conflicting at 3 or beyond (another '
              'species), the same above and below; between them a dimer or a processed form stays possible, '
              'and which it is is left to the band assignment question; a band at the expected mass is weak '
              'support only'),
             ('literature/literature_zymogram_grader.py',
              "native 'activity' with its references and its support from activity_band_detected, which is "
              'no criterion; _band_position records the ratio, and a missing mass is unknown, never '
              'conflicting'),
             ('literature/literature_zymogram_criteria.py',
              'nine questions: a stain artefact or non-enzymatic reaction (no substrate, inactive sample), a '
              "stain that could not show activity (positive control), another enzyme's band (position, "
              'assignment, inhibitor), not the native substrate, not a purified enzyme'),
             ('literature/literature_zymogram_record.py',
              'the stated-result fact activity_band_detected; no field for an intensity, a cleared area or a '
              'rate, so none can later be taken for one'),
             ('literature/literature_zymogram_extraction.py',
              'the form of that record; no number read from a picture goes into any field'),
             ('literature/literature_row_contract.py',
              'QUALITATIVE_LOG_RATIO (pulldown 0.7, zymogram 0.6, pla, colocalization, proximity and bret '
              '0.5, y2h and split_reporter 0.4); QUANTITATIVE_STRENGTH_ANCHORS hold bret and split_reporter '
              "only; STATED_ONLY_STRENGTH 0.25, OBSERVATION_RESULT_TYPES ('zymogram',) and stated_strength; "
              'WEIGHT_UNKNOWN_BY_TYPE and WEIGHT_UNKNOWN_BY_CRITERION for each of the eight'),
             ('literature/literature_direction.py',
              '_qualitative reads only the statement: detected supports, not detected opposes, not stated is '
              'unknown'),
             ('literature/literature_page_update.py',
              '_results_of_grader reads the statement and support_refs of qualitative_effect and nothing '
              'else of it')),
 'says': 'A method whose own result is that something was seen (a prey in the eluate, growth on selective '
         'medium, puncta, two proteins found together, a candidate enriched near a bait, an energy transfer, '
         'a reconstituted reporter, a band of activity) gives no number on the scale a common sheet pools. '
         'Its converter fills no effect and no variance and invents nothing: a fold, a count of puncta, a '
         'coefficient or a band intensity is not on the nM scale (or a rate) and is never put in as the '
         "effect. The paper's stated result is carried beside the sheet as the experiment's qualitative "
         "effect, and it alone gives the claim its direction; the sheet's questions only weigh how far the "
         'seen signal can be trusted. Eight methods do this; what they share is said once here, and what was '
         'adjusted in some of them after it.\n'
         'How it works. The record holds one stated-result fact (prey_detected_in_eluate, '
         'interaction_detected, proximity_signal_detected, colocalization_observed, candidate_enriched, '
         "activity_band_detected). The grader turns it into native 'interaction' (the zymogram's "
         "'activity'): 'detected' for yes, 'not_detected' for no, None for silence, with the references of "
         'its quote. The converter maps that through STATEMENTS to interaction_detected, '
         'interaction_not_detected or interaction_not_stated, leaves effect and effect_variance empty with '
         'the reason qualitative_assay_reports_no_binding_constant (the zymogram: '
         "qualitative_assay_reports_no_rate_or_constant, with the class's quantity kind that has no effect), "
         'and hands up direction_field_support, the support word of that one fact, None when it is not '
         'stated. The scoring reads the statement and its references and nothing else of the qualitative '
         'effect: detected supports, not detected opposes, not stated is unknown, and a missing result never '
         'opposes. The fold or ratio carried beside the statement (fold_enrichment, reporter_fold, '
         'puncta_fold_over_control, enrichment_ratio, signal_over_control, signal_over_negative_control) is '
         'there for a reader; no scoring code reads it. So no number of the record and no judgement of the '
         'sheet can turn the direction: a wrong researched value moves a degree and never the sign.\n'
         'Full value. A method whose own result is the observation has no measurement the sentence could '
         "stand in for, so its statement counts at the method's whole QUALITATIVE_LOG_RATIO (stated_strength "
         'gives 1.0 to a binding kind with no strength anchors): pull-down 0.7, zymogram 0.6, proximity '
         'ligation, co-localization and proximity labelling 0.5, two-hybrid 0.4. The value is lower the more '
         'ways the signal can arise without binding (nearness within 10 to 250 nm is not contact; a reporter '
         'read in a heterologous nucleus has high false-positive and false-negative rates).\n'
         'Adjustment one: the method can also report a constant (BRET, the split reporter). Their converters '
         'have two cases. With an apparent KD (or, for BRET, a Ki from a displaced tracer) the effect is '
         'that constant in nM under a measurement key of its own (bret_kd or bret_ki, split_reporter_kd), so '
         'it is not taken for a constant of purified proteins, the quantity kind is binding_parameter, the '
         'variance comes from the stated spread, and no statement is carried, so the result is not counted '
         'twice. With none, the statement is carried as above, but these two kinds have strength anchors, so '
         'stated_strength gives the bare statement a quarter of the value (BRET 0.125, split reporter 0.1), '
         "and the questions that exist only for a constant drop out as not applicable (the split reporter's "
         'titration_series and titration_range with no_apparent_kd_reported, while its saturable_titration '
         "and reversible_reporter are asked of every record; BRET's tracer_regime with no_ki_reported, and "
         'its ratio_range only when no BRET50 is reported, a BRET50 being no constant). A designer wants '
         'this when some experiments of the method fit a titration and most do not: the constant is then the '
         "better evidence, and a bare 'seen' is a sentence a measurement could have replaced.\n"
         'Adjustment two: an observation method inside a class of measuring methods (the zymogram, in the '
         'activity class). stated_strength gives every type of a measuring class a quarter by its class, so '
         'the zymogram is listed in OBSERVATION_RESULT_TYPES to keep its full value. A designer who adds an '
         'observation method to such a class lists it there, or its result counts a quarter. Its result fact '
         'is also no criterion at all (the other half of this family says why that matters).\n'
         "The signal over the paper's own control. Where the method gives a fold, it is judged against the "
         "paper's own negative control: full agreement at a researched fold, degree 0 and conflicting at the "
         "zero end, where the paper's own signal is no larger than its own control, and linear in the LOG of "
         'the fold in between, because a ratio of two intensities or counts has a multiplicative error, so '
         'equal ratio steps count equally (pull-down and proximity ligation 3 to 1, proximity labelling 4 to '
         '1, the co-localization enrichment 3 to 1, two-hybrid 10 to 2, split reporter 10 to 2 over the '
         'background and 5 to 1.5 over a negative pair). When the paper states a spread (pull-down, '
         'two-hybrid, proximity ligation), the degree is also limited by the distance above the zero end in '
         "standard errors over 2 (about the 95 percent interval), the weaker counting, so the paper's own "
         'uncertainty is used in addition to the researched values and never instead; a stated SD becomes a '
         "standard error over the square root of n only when n is stated. Adjusted: the two-hybrid's zero "
         'end is 2, not 1, because the empty-vector background itself varies about twofold; the proximity '
         "labelling's full end moves from 4 to 8 when the paper says the control does not match the bait, "
         "because a free enzyme labels a whole compartment; the proximity ligation's control of 0 puncta "
         'with a test above 0 is full agreement, since no ratio exists; BRET judges its two quotients '
         "LINEARLY from 3 to 1: its control's BRET50 over the pair's (convex on the log scale, so a gap "
         'inside the twofold scatter of BRET50s gets little), and its signal over the control as the net '
         "signal relative to the control, taken net of the donor's own bleed-through, (pair - donor) / "
         '(control - donor), when the ratios are raw; the co-localization fold is one of three readouts of '
         'one result (with the fraction and the Pearson coefficient) and the best of their degrees counts, '
         'while the members of a sheet criterion keep the weakest, so that none is averaged away. The '
         "zymogram has no fold: its one judged number is the band's apparent mass over the expected mass, on "
         'the absolute log of the ratio, full within 1.2 and conflicting at 3, the same above and below.\n'
         'The questions are the other ways the same signal appears without the claimed interaction, one '
         'control for each: a prey stuck to beads or tag, a tag, nucleic-acid or antibody artefact, an '
         'overexpressed protein (pull-down); a bait or prey that activates alone, a sticky partner, a failed '
         'system, one orientation or one reporter (two-hybrid); one antibody alone, a cross-reactive '
         'antibody, crowding in a small compartment (proximity ligation, whose knockdown is judged by the '
         'fall of the specific puncta, (test - knockdown) / (test - control), 70 to 20 percent, scaled by '
         'the stated depletion); an unrelated protein recruited, a native third protein bridging the two '
         '(co-localization); a free enzyme that labels everything near it, bystanders of an over-expressed '
         'fusion (proximity labelling); random collision of over-expressed proteins in one membrane (BRET, '
         'asked directly by two tests, either enough, because a fit statistic cannot tell it apart); halves '
         'that assemble alone, crowding, expression, one fusion geometry (split reporter); a stain artefact, '
         "another enzyme's band (zymogram). A designer facing a new observation method asks the same: what "
         'else makes this signal, which control rules that out, and which recorded value has no safe limit '
         'and so is kept for a reviewer and judged by nothing (the percent of the input of a pull-down; the '
         'amplification time of a proximity ligation; the labelling time of proximity labelling), and which '
         'number is not collected at all because no value of it compares between papers or none is '
         'researched (the expression level of a BRET, in instrument-specific units; the expression ratio of '
         "a split reporter's fusions, where only a stated 'not comparable' is asked).\n"
         'Fixed numbers. Every value above, the magnitudes and the quarter are settings inside automatic '
         'scoring code, marked for expert review with their reasons beside them; each trades how strictly '
         "one method's quality or one sentence is weighed, and no choice of an Episode turns on any of them.",
 'shows': 'from function_library.literature.literature_direction import direction_and_ratio\n'
          'from function_library.literature import literature_pulldown_record as R\n'
          'from function_library.literature.literature_pulldown_grader import grade_pulldown\n'
          '\n'
          '# the grader turns the one stated-result fact into the statement the converter carries beside the '
          'sheet\n'
          "record = {'version': R.VERSION, 'experiment_type': 'pulldown', 'experiment_ref': 'e1', "
          "'source_ref': 's1', 'assertion_ref': 'a1',\n"
          "          'preparations': dict.fromkeys(R.PREPARATION_KEYS),\n"
          "          'quantities': {n: R.unavailable(R.UNITS[n][0], n, 'not_stated_in_passage') for n in "
          'R.QUANTITIES},\n'
          "          'detection_method': None, 'capture_format': None, 'protein_source': None, "
          "'nuclease_treatment': None, 'crosslinker': None,\n"
          "          'choice_support': dict.fromkeys(['detection_method', 'capture_format', "
          "'protein_source', 'nuclease_treatment', 'crosslinker']),\n"
          "          'facts': {n: R.fact('unknown') for n in R.FACTS}, 'spans': {}}\n"
          "record['facts']['prey_detected_in_eluate'] = R.fact('no', ['span_prey'])\n"
          "native = grade_pulldown(record)['native']\n"
          "assert native['interaction'] == 'not_detected' and native['interaction_refs'] == ['span_prey']\n"
          '\n'
          '# with no effect, the statement alone gives the direction: full value for an observation method,\n'
          '# a quarter for a method that could have reported a constant\n'
          'def stated(kind, statement):\n'
          "    return direction_and_ratio({'experiment_type': kind, 'extraction': {'quantities': {'effect': "
          "None, 'effect_variance': None}},\n"
          "                                'qualitative_effect': {'statement': statement}, "
          "'direction_field_support': 'direct'})\n"
          "assert stated('pulldown', 'interaction_not_detected') == {'direction': 'opposes', 'log_ratio': "
          "0.7, 'effect_support': 1.0}\n"
          "assert stated('zymogram', 'interaction_detected')['log_ratio'] == 0.6\n"
          "assert stated('bret', 'interaction_detected')['log_ratio'] == 0.5 * 0.25\n"
          "assert stated('split_reporter', 'interaction_detected')['log_ratio'] == 0.4 * 0.25\n"
          "assert direction_and_ratio({'experiment_type': 'pulldown', 'extraction': {'quantities': "
          "{'effect': None, 'effect_variance': None}},\n"
          "                            'qualitative_effect': {'statement': 'interaction_not_stated'}, "
          "'direction_field_support': None})['direction'] == 'unknown'",
 'runs': 'python',
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_assay_grading/grade_assay/a_converter_puts_one_kind_onto_the_common_sheet_of_its_class.py',
               'the assembly every converter shares, of which this is the case with no effect'),
              ('literature/lessons/literature_direction/direction_and_ratio/a_measured_result_supports_by_where_its_best_determined_quantity_sits_on_its_own_scale_and_only_a_stated_non_detection_opposes.py',
               'how the statement becomes a direction and a size, and why a sentence counts less where a '
               'number was possible'),
              ('literature/lessons/literature_pulldown_converter/convert_pulldown/a_check_that_can_only_lose_a_signal_weighs_on_a_negative_result_and_never_on_a_positive_one.py',
               'the other half of this family: which result each check of such a method weighs on, and how a '
               'stated negative is kept from counting twice'),
              ('literature/lessons/literature_populated_grader/literature_populated_grader/the_judge_of_a_kind_makes_researched_values_gradual.py',
               'why every value named here is researched and made gradual'),
              ('literature/lessons/literature_spr_record/fact/the_experiments_stated_result_as_a_yes_or_no_fact.py',
               'the stated-result fact each of these records holds'),
              ('literature/lessons/literature_row_contract/weight_unknown/how_much_an_unstated_check_counts_is_set_per_kind.py',
               "how much each of these methods' unstated checks still counts"),
              ('literature/lessons/literature_sec_converter/convert_sec/a_complex_seen_as_its_own_shifted_species_is_judged_against_the_partners_alone_and_the_papers_own_apparatus.py',
               'a method outside this family that is mostly a stated shift and sometimes has a constant, as '
               'BRET and the split reporter are'))}
