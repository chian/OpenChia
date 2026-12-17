LESSON = {'topic': 'A binding constant read in real time from a sensor surface is judged three ways: whether its '
          "concentration series suits the fit that gave it, whether the paper's own numbers agree with each "
          'other, and whether the signal and the surface pass limits made relative to what the paper states; '
          'three instruments adjust each of the three',
 'use_when': 'grading a binding constant with its on- and off-rates that a paper reports from an instrument '
             'where one partner is fixed on a surface and the other is brought to it while the response is '
             'read in real time; or building the judge of any measured constant that may come from two '
             'analyses needing different evidence, whose reported numbers can be cross-checked against each '
             'other, and whose right limits depend on something the paper may or may not state (its own '
             'noise, the masses of the partners)',
 'files': ('task.py', 'credit.py'),
 'seen_in': (('literature/literature_spr_converter.py',
              'the plain case: _judge_series with _occupancy (the zero end of the count chosen by the '
              "paper's account of the fit), _judge_fit (chi-squared over Rmax, and over the noise squared "
              'when the noise is stated), _judge_rmax, _judge_kinetic and _judge_steady_kinetic, every '
              'judging value a named constant'),
             ('literature/literature_spr_grader.py',
              '_concentration_series records the count, the two ends over the KD and kd_analysis; _fit_model '
              'works out chi2_over_rmax and chi2_over_noise_squared and supports a stated model on stated '
              'residuals alone; _rmax_consistency the theoretical Rmax from five stated values; '
              '_mass_transport reads a three-word fact'),
             ('literature/literature_spr_criteria.py',
              'SPR_CRITERIA: ten questions; mass transport not checked is unknown, because an unchecked '
              'experiment is not shown to be limited; injections of one sample are not replicates'),
             ('literature/literature_spr_record.py',
              'the fact kd_analysis (kinetic_fit, steady_state_fit), mass_transport with three answers, '
              'baseline_noise in RU; point, unavailable and fact, the constructors the BLI, GCI and ITC '
              'records import'),
             ('literature/literature_spr_extraction.py',
              "MEANING: 'equilibrium dissociation constant' names the constant and does not state the "
              'method; the baseline noise is not the chi-squared'),
             ('literature/literature_bli_converter.py',
              'the variation by fit model: KINETIC_FIT_MODELS, a concave count with zero ends 0 and 1, a '
              'kinetic lowest end judged by the free fraction and never conflicting, ends linear in C/KD; '
              "_loading_ends and _noise_ends make the loading relative to the partner's mass and the "
              'response to the stated noise; _judge_dissociation adds the decayed signal'),
             ('literature/literature_bli_grader.py',
              'records the loading and response in nm with partner_mass_kda and baseline_noise_nm beside '
              'them, the decayed fraction of the dissociation step, R-squared; a loading step stated as not '
              'documented is conflicting; avidity or mass transport considered, either is enough'),
             ('literature/literature_bli_criteria.py',
              "BLI_CRITERIA: twelve questions, and the docstring's account of what a tip in a shaken well "
              'cannot be asked (a mass-calibrated maximum response, chi-squared, a flow-cell mass-transport '
              'test)'),
             ('literature/literature_bli_record.py',
              'response and loading in nm, dissociation_time, partner_mass, baseline_noise, sensor_ref as '
              'the surface key, biosensor_type kept for the reviewer only'),
             ('literature/literature_bli_extraction.py',
              'MEANING: the partner mass is of the protein on the sensor; reference sensor apart from buffer '
              "reference; 'each sensor used once' states no regeneration; R-squared refused above 1"),
             ('literature/literature_gci_converter.py',
              "the hybrid: occupancy ends as SPR, the concave count as BLI's isotherm, the pulsed mode "
              'judged on its top alone; _judge_surface keeps the immobilized level from ever conflicting '
              "while the response at the noise conflicts; _judge_rmax with SPR's values"),
             ('literature/literature_gci_grader.py',
              'reads every quantity once into nM, pg/mm2 and seconds (RU read as 1 pg/mm2, ng/mm2 times '
              '1000, pM allowed); records pulse_kinetics; decides the fit model itself, with no fit number'),
             ('literature/literature_gci_criteria.py',
              'GCI_CRITERIA: fourteen questions taken from both relatives plus a bulk and solvent '
              'correction; mass transport one yes/no; the unit factors and PG_MM2_PER_RU'),
             ('literature/literature_gci_record.py',
              'surface mass in pg/mm2, ng/mm2 or RU, the masses and stoichiometry, dissociation_time, the '
              'fact repeated_pulse_kinetics_used, chip_ref as the surface key, chip_type kept for the '
              'reviewer only'),
             ('literature/literature_gci_extraction.py',
              'MEANING: the stoichiometry only when the ratio itself is stated, a 1:1 model name is not it; '
              'the spread belongs to the kd field alone; a positive control with another complex does not '
              'show this partner active; the pulsed mode is no only when said not used'),
             ('literature/literature_leaf_extraction.py',
              'SPR_INSTRUCTIONS, BLI_INSTRUCTIONS and GCI_INSTRUCTIONS: the instruction text of each kind; '
              "GCI's says a mass or a ratio is never computed from other numbers, the dissociation time is "
              'not the association or the whole cycle, and a range with a first and a last concentration is '
              'not a list')),
 'leads_to': (('literature/lessons/literature_populated_grader/literature_populated_grader/the_judge_of_a_kind_makes_researched_values_gradual.py',
               'why every value here is a ramp between a researched good value and a point of no agreement, '
               'and the questions asked of each'),
              ('literature/lessons/literature_populated_grader/literature_populated_grader/a_grader_for_each_kind_records_facts_and_judges_no_number.py',
               'the pattern the three graders follow: record what the paper states, decide only what it '
               'answers, hand every comparison with a limit to the sheet'),
              ('literature/lessons/experimental_activity_evidence_literature_assay_grading/grade_assay/a_converter_puts_one_kind_onto_the_common_sheet_of_its_class.py',
               'what the three converters do alike: the combining rule, the smallest degree, the effect and '
               'its variance, the null reasons'),
              ('literature/lessons/literature_itc_criteria/literature_itc_criteria/one_readable_declaration_of_what_a_grader_asks.py',
               'the format of the three criteria files'),
              ('literature/lessons/literature_leaf_extraction/answer_schema/the_form_a_model_fills_for_a_kind_is_that_kinds_grader_input.py',
               'how the three forms are derived from their records'),
              ('literature/lessons/literature_leaf_extraction/leaf_record/the_record_of_one_experiment_keeps_what_was_reported_and_judges_nothing.py',
               'what every record keeps, including the stated or unavailable operand that point and '
               'unavailable build'),
              ('literature/lessons/literature_spr_record/fact/the_experiments_stated_result_as_a_yes_or_no_fact.py',
               'binding_detected, which stands as the result when no KD is stated'),
              ('literature/lessons/literature_row_contract/weight_unknown/how_much_an_unstated_check_counts_is_set_per_kind.py',
               "how much an unstated check still counts in a result's weight, and why a surface binding "
               'constant, trusted even when the paper states little, sits at the top at 0.90'),
              ('literature/lessons/literature_resolution/criterion_resolution/one_verdict_read_as_weight_for_the_score_and_as_resolution_for_credit.py',
               'how the verdicts and degrees given here are read further up'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/from_a_raw_result_to_a_score_grader_subscoring_sheet_scoring_sheet.py',
               'the whole path from a raw result to a score, in which these three converters are the '
               "subscoring step that judges a grader's facts on one scale")),
 'says': 'Three methods are one piece built three times: surface plasmon resonance (SPR, a flow cell, '
         'response in RU), bio-layer interferometry (BLI, a sensor tip dipped in shaken wells, response a '
         'wavelength shift in nm) and grating-coupled interferometry (GCI, a waveguide chip in flow, '
         'response a surface mass in pg/mm2, with a pulsed single-concentration mode). In each the result is '
         'the kinetic KD in nM (the steady-state KD is never the result, only set against it), the grader '
         'works out by exact arithmetic the numbers below and records them with the quotes they rest on, and '
         'the converter judges each on a ramp. What they judge is three things: (1) whether the series of '
         "concentrations suits the analysis that gave the constant; (2) whether the paper's own numbers "
         'agree with each other: the KD with koff/kon from the same fit, the steady-state with the kinetic '
         'KD from two analyses, and, where the masses are stated, the observed maximum response with the one '
         'the masses predict; (3) whether the signal stands above the noise and the surface is not crowded, '
         'judged against the noise and the partner mass the paper states where the method records them, and '
         'against fixed ends where it does not. What each instrument does differently decides what was '
         'adjusted, and each adjustment below says when a designer wants it.\n'
         'Alike in all three. Reference subtraction is supported by either of two stated controls (reference '
         'surface or double referencing; reference sensor or buffer reference; reference channel or double '
         'referencing); baseline stability needs clean regeneration as well. A 1:1 model stated for an '
         'analyte stated bivalent or oligomeric is conflicting, and a 1:1 model whose bivalence is not '
         'answered no stays unknown however well it fits. The KD from the rates is worked out only when the '
         'KD, kon and koff are all stated. The steady-state question is not_applicable only when an estimate '
         'is missing and the paper says a single method was used. Replicates stated as not on independent '
         'surfaces are conflicting; the surface is the dependence key (the surface for SPR, the sensor or '
         'sensor lot for BLI because each tip is its own object, the chip or chip lot for GCI because the '
         'channels of one chip share it). The questions feed the same sheet criteria in all three; what '
         'differs is calibration_applicability, which is the maximum-response ratio in SPR, the loading and '
         'response in BLI and both the surface and the ratio in GCI, and what BLI and GCI add to '
         "binding_controls (non-specific binding, and GCI's solvent correction) and to binding_regime (the "
         'dissociation window). The shared values: the highest concentration full at 5 times the KD (10 '
         'times is the practice, with a factor of 2 of slack) and none, conflicting, at 1 times, where the '
         'plateau is never reached; the lowest full at 0.2 times; at least 5 concentrations. The KD against '
         'koff/kon is the fold either way, full to 1.2, none at 1.8, linear in the log of the fold: both '
         'come from one fit, so only rounding of the reported numbers and averaging over replicates separate '
         'them, and a factor off in either direction is the same inconsistency. The steady-state against the '
         'kinetic KD is full to a 2-fold gap and none at 10-fold, linear in the log of the fold (3-fold '
         '0.75, 6-fold 0.32): more lenient, because these are two separate analyses, and on the log scale '
         'because the KD is read on one, so each doubling of the gap costs the same.\n'
         'The series: what decides whether the constant came from the rates or from the plateau. A kinetic '
         'fit gets kon and koff from one association and dissociation pair (kobs = kon x C + koff, koff from '
         'the dissociation alone), so one concentration already gives a KD, untested, and a series lying '
         'wholly above the KD, the usual design for tight binders, still measures both rates. An equilibrium '
         'fit has two unknowns, the KD and the maximum response, and needs both arms of the curve. The three '
         'answer this differently.\n'
         "- SPR reads the paper's own account: the fact kd_analysis (kinetic_fit or steady_state_fit) as the "
         'paper states it; only when the paper is silent do stated rates stand for a kinetic fit. A stated '
         'account is better evidence than an inference from the presence of rates, and the form keeps the '
         'account apart from the name of the constant. The count rises linearly from a zero end of 1 for a '
         'kinetic KD (each concentration after the first is one check that the same rates describe it: 2, 3 '
         'and 4 give 0.25, 0.5 and 0.75) and of 2 for a steady-state KD, or one with neither an account nor '
         "stated rates (two concentrations use up the isotherm's two parameters: 3 and 4 give 0.33 and "
         '0.67). Both ends are judged on the occupancy c / (c + KD), the share of the 1:1 curve covered, on '
         'which 0.2 and 5 times are mirror images (1/6 and 5/6): a top of 3 times gets 0.75, a lowest of 0.6 '
         'times 0.375. The ends are judged alike whatever the fit. A single concentration has no lower end '
         'distinct from its top, so only the top is judged: it is a short series, not a badly placed one.\n'
         '- BLI reads the fit model, a plain choice of its record: 1:1, 2:1 bivalent analyte and '
         'heterogeneous ligand are kinetic; steady state, other and a model not stated are judged as an '
         'isotherm, the stricter way, because the KD may then come from the plateau. The count is concave, 1 '
         '- ((5 - n) / (5 - z))^2, with z the count that gives no KD at all: 0 for a kinetic fit (1, 2, 3 '
         'and 4 give 0.36, 0.64, 0.84 and 0.96) and 1 for an isotherm (2, 3 and 4 give 0.44, 0.75 and 0.94), '
         'because the second concentration gives the concentration dependence and the third the first check '
         'of the 1:1 model while the fourth and fifth mostly add redundancy against one bad tip. For a '
         'kinetic fit the lowest concentration is judged by the free fraction relative to that at 0.2 times, '
         '(1 + 0.2) / (1 + low): 0.6 at 1 times, 0.3 at 3 times, none only at saturation, so never '
         'conflicting; for an isotherm it falls linearly to none, conflicting, at 1 times. The ends are '
         'linear in C/KD, which is linear in kobs/koff, the kinetic information itself (a top of 3 times '
         "gets 0.5 here, 0.75 on SPR's scale).\n"
         "- GCI does not tell the fits apart: occupancy ends as SPR's, the concave count with its zero at "
         "one concentration as BLI's isotherm, because its titrations are fitted globally like BLI's. Its "
         'own adjustment is the pulsed mode: where the paper states that repeated short pulses of one '
         'concentration were used, one concentration is the design, so only the highest over the KD is '
         "judged (with the titration's 5 times, not a value researched for pulses) and neither the lowest "
         'nor the count is asked. In a titration a single concentration is judged on both ends.\n'
         'On the same made-up inputs, one concentration at 10 times the KD is supported with degree 0 in SPR '
         '(kinetic) and 0.11 in BLI (kinetic), conflicting in BLI (isotherm) and in a GCI titration, and '
         "judged on its top alone in GCI's pulsed mode; a five-point kinetic series from 2 to 20 times the "
         'KD is supported at 0.4 in BLI and conflicting in SPR. So: where a constant can come from two '
         "analyses that need different evidence, record the paper's own account as a fact and let it choose "
         'the evidence required, falling back on a sign in the data only when the account is silent (SPR); '
         "where only the model's name is at hand, read it as BLI does; put the zero end of the count at the "
         'count that gives no number at all, or no checked one; relax the low end for a kinetic fit, as BLI '
         'does, where tight binders are measured with series above the KD; judge the ends on the occupancy '
         'where what a missing end costs is the share of the curve left unsampled; and where a mode of the '
         "method removes what a check counts, drop that check and keep the one that still bears (GCI's "
         'pulses).\n'
         'The fit. SPR judges chi-squared over Rmax, full to 0.10, none at 0.30, linear (the '
         'instrument-software rule of thumb; in RU squared against RU it is lenient for a large Rmax and '
         'strict for a small one), and, when the paper states its baseline noise, chi-squared over the noise '
         'squared, full to 2 (a residual about 1.4 times the noise), none at 10, linear in the log of the '
         'ratio because chi-squared is a variance; the weaker counts, and an unstated noise leaves the Rmax '
         'scale alone, because unknown is not opposition. With no number, residuals stated as reported '
         'support a stated model; with no stated model the question is unknown, and a chi-squared is then '
         'recorded but not judged. BLI judges R-squared, full from 0.95, none at 0.80, linear (linear in the '
         'unexplained share of the variance); chi-squared is not asked because its value depends on the '
         'software and its normalisation, and with no R-squared the question is unknown. GCI asks no fit '
         "number: the instrument's software reports none in a paper's text, so the field would nearly always "
         'be unavailable, and the concave count and the two KD agreements already guard the fit; a stated '
         'model outside the 1:1 cases above is supported.\n'
         'The surface and the signal.\n'
         '- SPR and GCI check the observed over the theoretical maximum response, theoretical = analyte mass '
         '/ ligand mass x immobilized level x stoichiometry, all five stated or the question is unknown: '
         'full from 0.3 to 1.2, none at 0.1 and at 2.0, conflicting beyond. Below 0.3 the surface is mostly '
         'inactive or the stoichiometry other than assumed; above 1.2 non-specific binding, aggregation or a '
         'wrong stoichiometry puts signal into the fit that is not the 1:1 binding. The high side is the '
         'steeper because a high ratio corrupts the KD where a low one mostly loses signal; 1.2 leaves room '
         "for the partners' different refractive-index increments. GCI keeps SPR's values because its "
         'response is also a surface mass, one RU read as about 1 pg/mm2. A paper that states no masses '
         'leaves calibration_applicability unknown in both, in GCI even with a level and a response (unless '
         'the response is at the noise, which conflicts).\n'
         '- BLI has no theoretical response: a response in nm has no reported mass calibration, and the '
         'stoichiometry and active fraction it would need are seldom stated, so a low ratio would read an '
         'inactive partner, which the activity question already asks, as poor quality. In its place: the '
         'loading full to 2 nm, none at 4 nm (a crowded tip makes rebinding and avidity slow the apparent '
         'koff and tighten the KD), both ends multiplied by the stated partner mass over 50 kDa when it is '
         "above 50 and never scaled down (the coating, not the shift, limits a small partner's density); the "
         'maximum response full from 0.05 nm and none at 0.01 nm (about the noise of the smaller '
         'instruments; quieter ones reach a few picometres, where 0.02 nm is a real signal), or, when the '
         'paper states its baseline noise N, none at N and full at 5 N (5 is 0.05 / 0.01, no new number: '
         "koff's precision is about noise over signal, and 5 times the noise is about the 20 percent of the "
         'kinetic tolerance). The verdict is unknown unless the loading, the response and a documented '
         'loading step are all given, a value already at or past its zero end is conflicting even so, and a '
         "loading step stated as not documented is the grader's conflicting. Without a stated mass the fixed "
         'loading ends do conflict; they suit protein analytes, and a small-molecule experiment loaded '
         'densely on purpose, where 4 nm is normal, is called conflicting.\n'
         '- GCI judges the immobilized level full to 2000 pg/mm2 and none at 4000, and at and beyond 4000 it '
         'gives degree 0 but never conflicts: the limit is a protein-protein default standing in for the '
         "masses, small-molecule and fragment surfaces are routinely denser because the analyte's response "
         'scales with its mass, and without the masses the level cannot show the paper against the standard. '
         'The response is full from 1.0 pg/mm2 (ten times a conservatively read noise, the '
         'limit-of-quantitation convention) and none, conflicting, at 0.1, even with the level missing, '
         'because a response that small is suspicious for any analyte; otherwise both are needed. GCI '
         'collects no stated noise: papers almost never state it, so a relative scale would nearly always be '
         'unknown and the conservative absolute noise is the better scale.\n'
         'So: where the paper may state what a limit depends on, record it with its quotes and make the '
         "limit relative to it when stated (BLI's noise and mass, SPR's noise for chi-squared), keeping "
         'fixed ends for the papers that do not; where a limit stands in for something the paper does not '
         "state, let it lower the degree and not refuse (GCI's level); where a check compares the paper's "
         'own numbers with each other, let it refuse (the maximum-response ratio, the two KD folds).\n'
         'The dissociation window (BLI and GCI, whose dissociation is a window whose length decides whether '
         'koff was measured). The decayed fraction 1 - exp(-koff x time), the time in seconds, is full from '
         '0.05 and none, conflicting, at 0.01 (below a few percent koff is extrapolated, not measured, and '
         'its error goes inversely with the decay); when the maximum response is stated, the decayed signal, '
         "fraction times response, is also judged on the response ramp (BLI's, relative to the stated noise "
         "when given; GCI's fixed pg/mm2 ends), the weaker counting, because 5 percent of a 0.1 nm response "
         'is below the noise. It needs koff and a stated time, so a paper giving only a KD leaves it '
         'unknown. SPR does not ask it.\n'
         'Questions particular to an instrument. SPR, with a flow cell, asks mass transport as a three-word '
         'fact: checked and not limited is supported, checked and limited conflicting, not checked unknown, '
         'because an unchecked experiment is not shown to be limited. GCI, also in flow, asks it as one yes '
         "or no, 'checked or considered', and keeps nothing of what the check found, so a stated not-checked "
         'is a control not done and conflicting. BLI has no flow: avidity or rebinding considered, or mass '
         'transport considered, either is enough. BLI and GCI add non-specific binding to a blank surface; '
         'GCI adds the bulk and solvent (for example DMSO) correction, since its signal is usable only once '
         'that effect is corrected with a reference channel and solvent-correction injections.\n'
         'The records and forms keep what the instrument makes different. SPR: responses in RU, chi-squared '
         'in RU squared, the baseline noise and the five values of the maximum-response check, and the fact '
         'of how the KD was obtained. BLI: response and loading in nm, the dissociation time (s or min), '
         "R-squared (refused above 1), the partner's mass and the baseline noise, the sensor as surface key "
         "and a biosensor type kept for the reviewer and the sensor's identity, judged by nothing. GCI: a "
         'surface mass in pg/mm2, ng/mm2 or RU, concentrations down to pM, the masses and stoichiometry, the '
         'dissociation time, the fact of the pulsed mode, the chip as surface key and a chip type kept for '
         'the reviewer. The GCI grader reads each quantity once into the unit the sheet judges on (nM, '
         'pg/mm2, seconds); do the same wherever a method reports one quantity in several units, so the '
         "sheet judges one scale. The form's field descriptions, with the instruction text each kind's model "
         'is given, keep look-alikes apart. In all three the KD is the kinetic one, or the one KD given when '
         'the paper does not say how, and the steady-state KD is asked only when a kinetic one is also '
         "reported. SPR: the baseline noise is the stated noise, not the chi-squared or one fit's residual, "
         "because the sheet reads chi-squared against its square. BLI: the partner's mass is of the protein "
         'on the sensor, not the analyte; a reference sensor is a different fact from a buffer reference. '
         'BLI and GCI: regeneration is yes only when said clean and no only when said incomplete, and a '
         'paper that says each sensor or surface was used once states neither; the single-method fact is not '
         'implied by a paper reporting one KD. GCI: the stoichiometry is stated only when the paper gives '
         'the ratio itself (the name of a 1:1 model is not it), a mass or a ratio is never computed, the '
         'spread belongs to the kd field alone, the dissociation time is the dissociation phase only, a '
         "range is not a list, the partner is active only when this experiment's partner was shown so (a "
         'positive control with another complex is not it), and the pulsed mode is no only when the paper '
         "says it was not used. SPR's form deliberately asks neither whether the stoichiometry was measured "
         "or assumed nor the analyte's refractive-index increment: a model cannot tell assumed from measured "
         'without judging, and the 1.2 slack and the ratio already cover the effect.\n'
         "The kinds' other settings sit in the row contract: an unstated check counts 0.90 for SPR, 0.85 for "
         'BLI (0.80 for binding_controls) and 0.85 for GCI; the strength of a stated result on the evidence '
         'scale is 1.5 for SPR and 1.4 for the other two (more prone to non-specific shifts for BLI, less '
         'often controlled for GCI), of which a result stated in words with no constant carries a quarter; a '
         'measured KD is graded from 1 mM (none) to 1 nM (full) for SPR and GCI and from 100 uM for BLI. '
         'Every judging number above is a named EXPERT_REVIEW setting inside automatic scoring code: it '
         'trades how strictly a method is graded, and no choice of an Episode turns on it. The criteria '
         'files hold only exact unit factors (molar to nM, minutes to seconds, pM and ng/mm2) and one '
         'reading of a unit, an RU as about 1 pg/mm2, which judges nothing.',
 'shows': 'from function_library.literature import literature_bli_grader, literature_bli_record, '
          'literature_gci_grader, literature_gci_record, literature_spr_grader, literature_spr_record\n'
          '\n'
          '\n'
          "def record(module, kind, choices, facts, quantities, series, unit='nM'):\n"
          '    # one experiment with nothing stated but what is given here\n'
          "    r = {'version': 'v', 'experiment_type': kind, 'experiment_ref': 'e1', 'source_ref': 's1', "
          "'assertion_ref': 'a1',\n"
          "         'preparations': dict.fromkeys(module.PREPARATION_KEYS),\n"
          "         'quantities': {n: module.unavailable(module.UNITS[n][0], n, 'not_stated_in_passage') for "
          'n in module.QUANTITIES},\n'
          "         'concentration_series': module.point(series, unit, 'concentration_series', "
          "['span_series']),\n"
          "         'spread_kind': None, 'choice_support': dict.fromkeys(['spread_kind', *choices]), "
          "'spans': {},\n"
          "         'facts': {n: module.fact('unknown') for n in module.FACTS}, **choices}\n"
          "    r['quantities'].update({n: module.point(v, u, n, ['span_' + n]) for n, (v, u) in "
          'quantities.items()})\n'
          "    r['facts'].update({n: module.fact(a, ['span_' + n]) for n, a in facts.items()})\n"
          '    return r\n'
          '\n'
          '\n'
          "rates = {'kd': (2, 'nM'), 'kon': (1e6, 'M^-1 s^-1'), 'koff': (2e-3, 's^-1')}\n"
          '# the same tight binder, a kinetic series wholly above its KD, read by three instruments\n'
          "spr = literature_spr_grader.grade_spr(record(literature_spr_record, 'spr', {'fit_model': "
          "'1:1_langmuir'}, {'kd_analysis': 'kinetic_fit', 'mass_transport': 'not_checked'}, rates, [4, 8, "
          '16, 32, 64]))\n'
          "bli = literature_bli_grader.grade_bli(record(literature_bli_record, 'bli', {'fit_model': '1:1', "
          "'biosensor_type': None}, {}, {**rates, 'dissociation_time': (10, 'min'), 'response_max': (0.4, "
          "'nm'), 'baseline_noise': (0.005, 'nm'), 'partner_mass': (150, 'kDa')}, [4, 8, 16, 32, 64]))\n"
          "gci = literature_gci_grader.grade_gci(record(literature_gci_record, 'gci', {'fit_model': '1:1', "
          "'chip_type': None}, {'repeated_pulse_kinetics_used': 'yes', 'mass_transport_checked': 'no'},\n"
          "                                             {**rates, 'response_max': (30, 'RU'), "
          "'immobilization_level': (0.6, 'ng/mm2'), 'analyte_mass': (15, 'kDa'), 'ligand_mass': (60, 'kDa'), "
          "'stoichiometry': (1, 'dimensionless')}, [20]))\n"
          "# what decides how the series is judged: the paper's account (SPR), the fit model (BLI), the "
          'pulsed mode (GCI)\n'
          "assert spr['native']['kd_analysis'] == 'kinetic_fit' and bli['native']['fit_model'] == '1:1' and "
          "gci['native']['pulse_kinetics'] is True\n"
          "assert spr['native']['concentration_low_over_kd'] == 2.0 and gci['native']['concentration_count'] "
          '== 1\n'
          "# the paper's own numbers set against each other: koff/kon against the KD, the observed response "
          'against the masses (GCI reads RU as pg/mm2, ng/mm2 x 1000)\n'
          "assert abs(spr['native']['kd_from_rates_nM'] - 2.0) < 1e-9 and abs(gci['native']['rmax_ratio'] - "
          '0.2) < 1e-9\n'
          '# what makes a limit relative, recorded beside the number it judges (BLI): the stated noise and '
          "the loaded partner's mass\n"
          "assert bli['native']['baseline_noise_nm'] == 0.005 and bli['native']['partner_mass_kda'] == 150 "
          "and bli['native']['dissociation_decay'] > 0.6\n"
          "# mass transport not checked: unknown where the answer keeps 'not checked' apart from 'found "
          "limited' (SPR), a control not done where it is one yes or no (GCI)\n"
          "print(spr['criteria']['mass_transport']['status'], gci['criteria']['mass_transport']['status'])\n",
 'runs': 'python'}
