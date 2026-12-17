LESSON = {'topic': 'A complex seen as its own shifted species (a slower band on a gel, an earlier peak on a column, a '
          'faster species in a centrifuge) is mostly an observation and only sometimes a constant: the shift '
          "and the mass are judged against each partner alone and the paper's own apparatus, every question "
          'about a constant drops out when none is reported, and the three methods differ in what they ask '
          'and how each limit is scaled',
 'use_when': 'judging an experiment whose result is a new band, peak or species of the mixture set against '
             'each part run alone (a migration, a separation, a sedimentation), which mostly reports that '
             'observation and only sometimes a binding constant from a titration; where a limit on the size '
             'of the shift or the mass depends on the size of the partners or of the apparatus; and where '
             'the quality questions about a constant must not count against a result that never had one',
 'files': ('task.py', 'credit.py'),
 'seen_in': (('literature/literature_sec_converter.py',
              "the plainest case: _judge_shift reads the shift against the component's own elution volume, "
              'else the stated column volume, else the absolute 0.3 mL; _dilution and _judge_load scale the '
              'dilution by the stated injected and column volumes; _judge_mass takes its zero end from the '
              "smaller partner's own mass; with no KD no effect is filled and qualitative_effect carries "
              'elution_shift_ml'),
             ('literature/literature_sec_grader.py',
              '_elution_shift works the shift out from the two stated volumes when it is not stated and '
              'records the column volume beside it; _complex_stable_on_column records the load over the KD '
              'with the injected and column volumes beside it; _fact_unless_no_kd and _stoichiometry give '
              'no_apparent_kd_reported; _resin_interaction reads the salt only when the fact is unknown'),
             ('literature/literature_sec_criteria.py',
              'SEC_CRITERIA, thirteen questions; the docstring names the two that wait for a constant and '
              'why a complex that is seen has survived the dilution'),
             ('literature/literature_sec_record.py',
              'the elution volumes of the complex and of each component alone, the MALS masses, the column '
              'volume and the injected volume kept so the sheet can scale its limits; point, unavailable and '
              "fact wrap the SPR record's constructors with a support word"),
             ('literature/literature_sec_extraction.py',
              'MEANING: three elution volumes kept apart, a shift the passage gives never worked out by the '
              'model, the MALS mass apart from a mass read off standards, a column volume never taken from a '
              "column's name, a detector quoted with words that occur once"),
             ('literature/literature_auc_converter.py',
              "the variant scaled to the partner's size: _shift_full lowers the full-credit shift when both "
              'partner masses are stated (s grows as mass to the power 2/3); _judge_shift is concave from a '
              '2 percent noise floor; _judge_mass moves both ends with the smaller partner and keeps no '
              "floor; _judge_fit reads the rmsd against the optics' own noise; _judge_range on the "
              'fractional saturation of each end'),
             ('literature/literature_auc_grader.py',
              "_sedimentation_shift takes the shift as a percent of the larger component's own s and records "
              'the partner masses beside it; _equilibrium_fact answers the two equilibrium questions not '
              'applicable for a run stated as velocity when their fact is unknown; _fit_quality reads a '
              "stated 'no' first, then the rmsd, then the fact; _concentration_series records a stated 'no "
              "series' as a series of one"),
             ('literature/literature_auc_criteria.py',
              'AUC_CRITERIA, fifteen questions; _equilibrium_fact declares '
              'velocity_run_has_no_equilibrium_criterion, the one use of a plain choice, which can only make '
              'a question not applicable'),
             ('literature/literature_auc_record.py',
              'the s of the complex and of each component alone, the partner masses (calculated from the '
              "sequence or measured alone) that the sheet reads as the partner's size, the loading series, "
              "the fit's rmsd, and the run mode"),
             ('literature/literature_auc_extraction.py',
              "MEANING: the complex's s never a component's or an unbound species'; larger and smaller told "
              'apart by mass; measured, expected and component masses as separate fields; the equilibrium '
              "facts left unavailable for a velocity run; a program's name alone does not state the analysis "
              'model'),
             ('literature/literature_emsa_converter.py',
              'the variant whose shift is only a fact: no judge reads the size of the shift; the controls '
              "decide; the titration judges read every concentration against the paper's own KD; "
              '_judge_single_complex can itself answer not applicable, and this converter drops not '
              'applicable members after judging; qualitative_effect carries fraction_shifted'),
             ('literature/literature_emsa_grader.py',
              'seventeen questions; _protein_identity is met by either of two facts; _fact_unless_no_kd for '
              'the probe and the protein range; lanes, plateau and fit model not applicable with no KD; '
              "_fit_model reads a plain choice and takes the KD's span as its support; the same choice rides "
              "in native for the converter's _judge_probe and _judge_single_complex"),
             ('literature/literature_emsa_criteria.py',
              'EMSA_CRITERIA; the docstring on the controls that show the band belongs to this protein and '
              'this sequence, the caveats of an apparent KD made into questions of their own, and what is '
              'kept for the reviewer'),
             ('literature/literature_emsa_record.py',
              'the shift as the fact shift_detected, the KD mostly unavailable, the titration as its lowest '
              'and highest protein concentration and a count of lanes, the protein of the competition '
              'reactions kept apart from the competitor and from the titration'),
             ('literature/literature_emsa_extraction.py',
              'MEANING: percent shifted at the top apart from the fitted plateau, the carrier nucleic acid '
              "apart from the competitor, the binding buffer apart from the gel's, a probe type stated only "
              'by explicit words'),
             ('literature/literature_row_contract.py',
              'the settings of the three kinds: WEIGHT_UNKNOWN_BY_TYPE and _BY_CRITERION, '
              'QUALITATIVE_LOG_RATIO, QUANTITATIVE_STRENGTH_ANCHORS, and stated_strength, which counts a '
              'statement in words at a quarter for a kind that can report a constant'),
             ('literature/literature_direction.py',
              'reads only the statement and the references of qualitative_effect; the size of the shift '
              'carried beside it is read by nothing downstream')),
 'says': 'When a complex is seen as a species of its own, moved from where each partner alone sits, judge '
         'the shift and the mass against what the paper itself ran and states, drop the questions about a '
         'constant when none is reported, and carry the bare observation beside the sheet, never on the '
         "constant's scale. Three methods show that two molecules form a complex the same way: the complex "
         'appears as a species of its own, moved from where each partner alone sits. In a gel shift a '
         'labelled nucleic acid runs as a slower band when a protein binds it; on a size-exclusion column '
         'the mixture elutes as a peak earlier than either protein alone; in an analytical ultracentrifuge '
         'the complex sediments at a larger coefficient s than either protein alone. Such an experiment '
         'mostly reports the observation (with the size of the shift and, on the column and in the '
         'centrifuge, often a mass and a composition); only a titration or a concentration series turns it '
         'into an apparent KD. Built for that, the three share three habits. First, the shift and the mass '
         "are judged against what the paper itself ran and states: each partner alone, the partners' own "
         "masses, the paper's own column, the paper's own constant; an absolute researched value is kept "
         'only as the fallback when the paper states nothing to scale it by. Second, the questions that only '
         'make sense against a constant are not_applicable, with the reason no_apparent_kd_reported, when no '
         'KD is reported, and drop out of their sheet criterion: with no constant there is nothing for them '
         'to bias, and an unanswered question is read neither as met nor as unmet. Third, nothing is put on '
         "the KD's scale for the bare observation: the effect and its variance stay empty, and the stated "
         'result goes beside the sheet as qualitative_effect together with the size of the shift '
         '(fraction_shifted for the gel, elution_shift_ml for the column, sedimentation_shift_percent for '
         'the centrifuge), which nothing downstream reads; the direction is read from the statement alone. '
         'Because each of the three can also report a constant, a statement in words counts a quarter of the '
         "kind's evidence value: 0.7 becomes 0.175 for a gel shift, 0.8 becomes 0.2 for a column, 1.2 "
         'becomes 0.3 for the centrifuge, while a pull-down, whose result is the observation itself, keeps '
         "its full 0.7. The three values themselves say what each method's positive is worth: 0.7 for the "
         'gel, which stabilises a complex and whose competitor controls help only when stated; 0.8 for the '
         'column, since co-elution depends on the affinity and the dilution; 1.2 for the centrifuge, since a '
         'sedimentation shift is direct evidence of a complex, with less precision on the affinity. A '
         'measured KD is graded between a noise end and a strong end: 10 uM to 1 nM for the gel (weak '
         'complexes dissociate in it), 10 uM to 10 nM for the column (its dilution dissociates weak '
         'complexes), 100 uM to 10 nM for the centrifuge.\n'
         'When a designer meets a result that is a new band, peak or species against the parts alone, there '
         "are three choices. What to read the shift against: the paper's own run of the partner alone, never "
         'an absolute position. On what scale: relative to the size the paper states, because an absolute '
         'value is right for one apparatus only (0.3 mL is a resolved shift on a 24 mL analytical column, a '
         'large one on a 2.4 mL column and a fifth of what a 120 mL column resolves); for that the grader '
         'records beside the number the quantity the scale depends on (the column volume, the injected '
         'volume, the partner masses), and the record carries those fields for that reason. Which questions '
         'wait for a constant: those that ask whether the observed species is this complex (the controls) '
         'are asked of every experiment; those that ask whether a constant can be trusted are not applicable '
         'without one.\n'
         'Size-exclusion chromatography (literature_sec_*). Thirteen questions. The controls that the early '
         'peak is these two proteins and not a part alone, an aggregate or an effect of the resin make '
         'binding_controls: each component alone on the same column, the gel of the peak showing both, a '
         'non-binding partner, a buffer against interaction with the resin, and a monodisperse peak. The '
         "shift is the stated one, or the earlier component's elution volume minus the complex's when both "
         'are stated; a shift of zero or less is conflicting, and full credit comes at 0.3 mL times the '
         "earlier component's own elution volume over 13 mL (about 2.3 percent of it: by plate theory a "
         "peak's width is its elution volume over the root of the plate count), or times the stated column "
         'volume over 24 mL when only that is stated, or the absolute 0.3 mL. In between the degree is a '
         'smoothstep, x^2 (3 - 2x), flat at the start because a very small shift is within the '
         'reproducibility of the elution volume and barely moves the maximum of two overlapping peaks, and '
         'flat into full credit because peaks already apart gain little. The MALS mass is full within 10 '
         'percent of the expected mass and falls linearly to a zero end, conflicting from it: 50 percent, '
         "or, when the smaller component's own measured mass is stated, that mass as a percent of the "
         'complex (one partner more or less is the next species), at most 50 and never below 20, twice the '
         "method's accuracy, because below that the mass cannot tell the complex from the larger partner "
         'alone and the shift and the gel carry that question. Two questions wait for a constant: the '
         'stoichiometry always, and the survival of the complex on the column when its fact is not stated. '
         'With a KD and an injected concentration, survival is the share of an equimolar 1:1 complex left in '
         'the peak after the dilution, relative to that share at ten times the KD diluted tenfold; the '
         'dilution is tenfold unless the injected volume is stated, and then sqrt(peak^2 + sample^2) / '
         'sample with the peak a tenth of the stated column volume (of 24 mL when none is stated), so a '
         'small sample on a large column is diluted more; it is never conflicting, since two numbers do not '
         'state that the complex fell apart. The rate of dissociation and the run time are not collected: a '
         'slowly dissociating complex survives regardless, and a rate is rarely stated for this method. The '
         'salt of the running buffer is read only when the paper says nothing on the resin: full from 100 '
         'mM, linear in the square root of the salt (screening grows with the inverse Debye length), '
         'conflicting at or below 50 mM so that a stated poor buffer never weighs more than a stated better '
         "one. The salt stays on an absolute scale although the right one would be the whole buffer's ionic "
         "strength against the protein's charge: a passage does not give the protein's pI, the buffer's own "
         'ions add little to 100 to 150 mM of salt, and the pH alone would move no verdict. The '
         'polydispersity Mw/Mn is turned back into the weight share of a dimer and the degree falls with '
         'that share: full up to 1.05, conflicting from 1.125, the Mw/Mn of equal masses of a species and '
         'its dimer and the most any monomer-dimer mixture reaches. The stoichiometry is judged as the fold '
         'max(r, 1/r), since which partner is named first is arbitrary: full within 1.1, then linear in the '
         'share of 1:1 complexes in a 1:1 and 2:1 population, conflicting at 2:1. No question reads a plain '
         'choice. An unstated check counts 0.75, 0.60 for binding_regime and 0.90 for the calibration.\n'
         "Analytical ultracentrifugation (literature_auc_*): adjusted to scale by the partner's size and the "
         "instrument's noise. Fifteen questions; the controls are each component alone, each homogeneous "
         "alone, and a non-binding partner. The shift is a percent of the larger component's own s. Its zero "
         'end is 2 percent, the reproducibility of s, conflicting at or below; full credit is at 10 percent, '
         'or, when both partner masses are stated, at half the shift a compact 1:1 complex would show (s '
         'grows as mass to the power 2/3, so a partner a tenth of the mass raises s by about 6.6 percent; '
         'half, because a complex is usually less compact than a sphere of its mass), never below 4 or above '
         '10 percent: a small partner cannot be asked for a big shift. The shape is concave, 1 - (1 - '
         "share)^2, steep at the noise floor and flat into full credit. The mass has the column's 10 and 50 "
         "percent, but when the smaller partner's mass is stated both ends move with it and no floor is "
         "kept: the zero end is that mass's share of the complex and the full end a fifth of it, so a "
         'partner a tenth of the mass gives zero at about 9 percent and full at 1.8, which a c(s) mass '
         'cannot reach, and the credit stays partial, as that method deserves. Two questions wait for a '
         'constant, the stoichiometry and the range of the loading series against the KD. The stoichiometry '
         'is the same fold, full within 1.1, but conflicting already at 1.5, halfway in counts between 1:1 '
         'and 2:1. The range is judged on the fractional saturation c / (c + KD) each end reaches (low end '
         'full at 0.2 times the KD, high end at 5 times, both zero at the KD; the weaker end decides; the '
         'titrated partner is assumed in excess). The series counts over 3 (one concentration gives an s or '
         "a mass, two a slope, three show curvature and a plateau) and never conflicts, and a stated 'no "
         "series' with no count is recorded as a series of one, a third. The fit's rmsd is judged against "
         "the optics' own noise, absolute: full at 0.005 AU or 0.003 fringes, zero at four times that, since "
         'the noise belongs to the instrument and a paper rarely states the loading signal a relative scale '
         'would need. And a run stated as sedimentation velocity is not asked whether equilibrium was '
         'reached or several speeds were used (velocity_run_has_no_equilibrium_criterion, when the fact is '
         'unknown; a stated yes or no still decides): a question can be made not applicable by the mode of '
         'the experiment as well as by a missing constant, and that is the one use of a plain choice here, '
         'which never gives supported or conflicting. An unstated check counts 0.85, 0.75 for '
         'binding_regime.\n'
         'Gel shift (literature_emsa_*): adjusted so that the shift is only a fact and the controls carry '
         'the weight. Seventeen questions. The size of the shift is not judged; what decides how much the '
         'band means is whether it belongs to this protein and this sequence: an excess of unlabelled '
         'specific probe abolishes it, an unrelated nucleic acid leaves it, a mutated probe fails to shift, '
         "a lane of probe alone, a non-specific protein fails to shift, and the protein's identity, met by "
         'either a purified protein or a supershift whatever the other fact says. Every concentration is '
         "read against the paper's own KD, and the competitor against the protein it must outnumber (see the "
         'lessons this one leads to). The questions that wait for a constant are the lanes of the titration, '
         'the plateau and the fit model always; the probe concentration and the protein range when the paper '
         'states no fact about them; and the number of shifted species when several are seen, which the '
         'sheet side itself answers not applicable, so this converter drops not applicable members after '
         'judging rather than before. The equilibrium of the binding is asked of every gel shift; without a '
         'KD a stated incubation has no scale and stays unknown. The fit model is a plain choice that three '
         'questions read: the fit model itself, the probe concentration (a quadratic fit, which solves for '
         'the depletion of the probe, is supported with no degree) and the number of shifted species '
         '(several species fitted with a one-site model conflict). Having no span of its own, it rests on '
         'the span of the KD and of the numbers it is read with. An unstated check counts 0.75, 0.60 for '
         'binding_controls.\n'
         'When to take which adjustment. A smoothstep that is flat at the start suits a shift whose zero end '
         'is no shift at all, so the noise sits inside the ramp; a concave shape suits a zero end already '
         "placed at the noise floor. A floor under the mass's zero end suits a method where another question "
         '(the shift, the gel of the peak) already tells the complex from the partner alone; following the '
         'partner all the way down suits a method whose credit should stay partial when its mass cannot '
         "resolve the partner. In both the mass falls linearly because the method's error band and the "
         'distance to the next species overlap, so no part of the ramp is flatter. A number that only stands '
         'in for what a fact states (the salt for the resin, the incubation for equilibrium) is read only '
         'when the paper is silent, since a stated yes or no already answers; a number that is the '
         'measurement itself (a mass, a polydispersity, a load over the KD, the probe or the protein range '
         'over the KD, a count of loading concentrations) is read first and its fact is the fallback. The '
         "centrifuge's fit mixes the two: a stated 'no' about the residuals decides first, then the rmsd, "
         'then a stated yes.\n'
         "The forms keep the complex's own value apart from its look-alikes, because each passage gives many "
         "nearby numbers: each partner's value alone, the expected value, a value from another method, one "
         "cited as known. The KD is stated only from this experiment's own titration or series; a spread "
         'given as two limits is unavailable; a unit the form does not offer (a mass per volume, an '
         'absorbance, a retention time in minutes, a length in kilobases) is unavailable with '
         'unit_not_in_vocabulary and never converted, and an amount of probe in counts or femtomoles is '
         "likewise not offered as its concentration; 'room temperature' states no temperature. Column: the "
         "complex's, the earlier and the later component's elution volumes are three fields; the shift is a "
         'number the passage gives, never one the model works out; the MALS mass is not a mass read from '
         "standards; the column volume is never taken from a column's name; the detector is quoted with "
         "words that occur once. Centrifuge: the complex's s is never a component's or an unbound species'; "
         'the larger and smaller component are told apart by mass; measured, expected and component masses '
         'are separate, and an expected mass the reader would have to add up is not stated; the equilibrium '
         "facts are left unavailable for a velocity run; a program's name alone does not state the analysis "
         'model. Gel: the percent shifted at the top and the fitted plateau are two fields; the protein of '
         'the competition reactions, of the titration lanes and the competitor itself are three; the carrier '
         'nucleic acid that absorbs non-specific binding is not the unrelated competitor; salt, magnesium '
         'and glycerol count only in the binding buffer; the probe type is stated only by explicit words; a '
         "crude extract, a lysate or an in vitro translation mixture is a 'no' for the protein's purity, so "
         "only a supershift can then show its identity. The records' point, unavailable and fact are the SPR "
         "record's with a support word added, defaulted to direct only for records built by hand.\n"
         'Every number here is an expert-review setting inside automatic scoring code that trades how '
         'strictly a quality is graded, and the unit factors are exact; no choice of an Episode turns on any '
         'of them.',
 'shows': 'from function_library.literature import literature_auc_record as auc, literature_emsa_record as '
          'emsa, literature_sec_record as sec\n'
          'from function_library.literature.literature_auc_grader import grade_auc\n'
          'from function_library.literature.literature_emsa_grader import grade_emsa\n'
          'from function_library.literature.literature_sec_grader import grade_sec\n'
          '\n'
          'def record(kind, stated, fact_name, **choices):\n'
          "    quantities = {n: kind.unavailable(kind.UNITS[n][0], n, 'not_stated_in_passage') for n in "
          'kind.QUANTITIES}\n'
          '    for name, (value, unit) in stated.items():\n'
          "        quantities[name] = kind.point(value, unit, name, ['span_' + name])\n"
          "    facts = {n: kind.fact('unknown') for n in kind.FACTS}\n"
          "    facts[fact_name] = kind.fact('yes', ['span_seen'])\n"
          "    return {'experiment_ref': 'e1', 'source_ref': 's1', 'assertion_ref': 'a1', 'preparations': "
          'dict.fromkeys(kind.PREPARATION_KEYS),\n'
          "            'quantities': quantities, 'facts': facts, 'choice_support': {}, **choices}\n"
          '\n'
          '# Column: an earlier peak and no constant. The shift is taken against the component alone on the '
          'same column,\n'
          "# the column's own volume rides beside it for the sheet to scale by, and the questions about a "
          'constant drop out.\n'
          "g = grade_sec(record(sec, {'component_elution_volume_earlier': (13.0, 'mL'), "
          "'complex_elution_volume': (12.8, 'mL'), 'column_volume': (24.0, 'mL')},\n"
          "                     'complex_peak_detected', column_type=None, detection=None, "
          'spread_kind=None))\n'
          "assert abs(g['native']['shift_ml'] - 0.2) < 1e-9 and g['native']['column_mL'] == 24.0\n"
          "assert g['reasons']['stoichiometry'] == g['reasons']['complex_stable_on_column'] == "
          "'no_apparent_kd_reported'\n"
          "assert g['native']['interaction'] == 'detected'\n"
          '\n'
          "# Centrifuge: a faster species. The shift is a percent of the larger component's own s, the "
          'partner masses ride\n'
          '# beside it, and a velocity run is not asked about equilibrium.\n'
          "g = grade_auc(record(auc, {'complex_sedimentation_coefficient': (4.16, 'S'), "
          "'component_sedimentation_coefficient_larger': (4.0, 'S'),\n"
          "                           'component_mass_larger': (100.0, 'kDa'), 'component_mass_smaller': "
          "(10.0, 'kDa')},\n"
          "                     'complex_detected', run_mode='sedimentation_velocity', analysis_model=None, "
          'detection=None, spread_kind=None))\n'
          "assert abs(g['native']['shift_percent'] - 4.0) < 1e-9 and g['native']['component_mass_smaller'] "
          '== 10.0\n'
          "assert g['reasons']['concentration_range'] == 'no_apparent_kd_reported'\n"
          "assert g['reasons']['equilibrium_reached'] == 'velocity_run_has_no_equilibrium_criterion'\n"
          '\n'
          '# Gel: a slower band stated in words. The titration questions drop out; the controls are still '
          'asked.\n'
          "g = grade_emsa(record(emsa, {}, 'shift_detected', version='v', experiment_type='emsa', spans={}, "
          'probe_type=None, probe_label=None,\n'
          '                      gel_type=None, nonspecific_competitor_type=None, spread_kind=None, '
          'fit_model=None))\n'
          "assert {g['reasons'][n] for n in ('titration_points', 'saturation', 'fit_model', "
          "'probe_concentration')} == {'no_apparent_kd_reported'}\n"
          "assert g['criteria']['mutant_probe']['status'] == 'unknown'\n"
          "assert g['native']['interaction'] == 'detected'",
 'runs': 'python',
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_assay_grading/grade_assay/a_converter_puts_one_kind_onto_the_common_sheet_of_its_class.py',
               'the two paths every converter shares (an effect only when honestly stated, otherwise the '
               'statement beside the sheet) and how members combine'),
              ('literature/lessons/literature_populated_grader/literature_populated_grader/the_judge_of_a_kind_makes_researched_values_gradual.py',
               'the questions asked of every researched value, among them whether its scale should be '
               'absolute or relative to something the paper states'),
              ('literature/lessons/literature_emsa_converter/convert_emsa/the_values_that_judge_a_gel_shift_titration_are_read_against_the_constant_the_paper_reports.py',
               'the judges of a titration when there is a constant: probe over the KD, the range on the '
               "occupancy scale that the centrifuge's loading range also uses, lanes, plateau, species"),
              ('literature/lessons/literature_emsa_converter/convert_emsa/a_time_and_an_excess_are_judged_against_what_the_paper_never_states.py',
               "the gel shift's incubation and competitor, judged against a rate and a protein amount the "
               'paper does not report'),
              ('literature/lessons/literature_pulldown_converter/convert_pulldown/a_result_that_is_an_observation_fills_no_effect_and_travels_beside_the_sheet_at_its_full_value.py',
               'a method whose result is only the observation, which keeps its full evidence value'),
              ('literature/lessons/literature_direction/direction_and_ratio/a_measured_result_supports_by_where_its_best_determined_quantity_sits_on_its_own_scale_and_only_a_stated_non_detection_opposes.py',
               'how the statement carried beside the sheet becomes a direction and a strength'),
              ('literature/lessons/literature_row_contract/weight_unknown/how_much_an_unstated_check_counts_is_set_per_kind.py',
               "how the unstated-check weights given here for the three kinds are read into a result's "
               "weight, and the questions each kind's value is set by"),
              ('literature/lessons/literature_leaf_extraction/answer_schema/the_form_a_model_fills_for_a_kind_is_that_kinds_grader_input.py',
               'the form derived from the record, which all three forms follow'),
              ('literature/lessons/literature_spr_record/fact/the_experiments_stated_result_as_a_yes_or_no_fact.py',
               'the stated-result fact (shift_detected, complex_peak_detected, complex_detected) that '
               'carries a complex seen with no number'),
              ('literature/lessons/literature_page_update/page_update/from_finalized_graders_to_scores_in_one_awaited_call.py',
               "where each kind's grader and converter are reached through one table keyed by the kind, so a "
               'new kind is scored once it adds its grader, its converter and their two entries'))}
