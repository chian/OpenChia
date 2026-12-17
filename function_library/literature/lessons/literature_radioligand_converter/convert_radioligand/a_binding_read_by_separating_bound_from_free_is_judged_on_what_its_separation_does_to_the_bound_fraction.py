LESSON = {'topic': 'A binding constant read by separating bound from free ligand (filtration, washes, a membrane) or '
          'by beads that count only what is bound near them: each method is asked what its separation can do '
          'to the bound fraction, and its incubation, series and competition are judged as for any '
          'titration, adjusted where the method adds a time or a limit of its own',
 'use_when': 'building the form, the questions or the judges for a binding method that tells the bound '
             'ligand from the free by a physical step (filtration, centrifugation, washes of a coated plate, '
             'a dialysis membrane, ultrafiltration) or by a readout that sees only what is bound near a '
             'bead, where what that step can do to the bound fraction (ligand depletion, non-specific '
             'binding and the excess of its displacer, losses to the device, dissociation during a wash, a '
             'fraction within the noise of two measurements) decides what to ask and on what scale, and '
             'where a method close to one already built needs its ends moved rather than a new design',
 'files': ('task.py', 'credit.py'),
 'seen_in': (('literature/literature_radioligand_converter.py',
              'the plain case: JUDGES with _depletion_bias (the log of the KD bias), _nonspecific_odds, the '
              'log of the excess, _judge_equilibrium (off-rate, else 30 minutes scaled by 1 nM / KD), the '
              'occupancy ends of the series and of the competition level, Hill 0.5 to 1.5, Cheng-Prusoff on '
              'the log; _variance with SINGLE_EXPERIMENT and the replicates degree carried into '
              'variance_correspondence; quote support applied once to the combined sheet criterion'),
             ('literature/literature_radioligand_grader.py',
              '_ligand_depletion records the percent with the fact depletion_corrected; _nonspecific_excess, '
              "the three-step ladder to the displacer's own Kd; _filter_binding and _wash_dissociation, "
              'switched off by NO_FILTER and scintillation proximity; _cheng_prusoff works the Ki out by '
              'exact arithmetic'),
             ('literature/literature_radioligand_criteria.py',
              'fifteen questions; the Terms paragraph (the IC50 is no dissociation constant) and what a '
              'counting assay does not ask'),
             ('literature/literature_radioligand_record.py',
              'the fields the separation needs: percent_bound, nonspecific_fraction, nonspecific_ligand_kd, '
              'dissociation_rate, the facts depletion_corrected and '
              'nonspecific_ligand_is_unlabelled_radioligand; SEPARATION_METHODS includes '
              'scintillation_proximity; point and fact refuse a support word outside SUPPORTS'),
             ('literature/literature_radioligand_extraction.py',
              "MEANING: four constants four fields, a KD cited as known is not stated, the displacer's own "
              'Kd, percents of different totals, the off-rate as a rate and never a half-life'),
             ('literature/literature_spa_converter.py',
              'the far ends moved in because the free ligand is never counted: percent bound to 30 and '
              'non-specific to 80, both linear; excess to 10-fold on the occupancy; _judge_bead_only; '
              '_judge_equilibrium_half_times and _judge_equilibrium (1e8 to 1e5 per M per s, a 30-minute '
              'floor for settling and capture); Hill to 2.0; Cheng-Prusoff linear; SD_MIN_EXPERIMENTS; '
              'support applied to each member'),
             ('literature/literature_spa_grader.py',
              '_percent_else_fact for the bound percent and the bead-only percent; the excess ladder with '
              'excess_reference_not_given; the four bead questions as facts; the association half-time '
              'recorded beside the incubation'),
             ('literature/literature_spa_criteria.py',
              'eighteen questions: the radioligand ones less filter and wash, plus the no-wash format, the '
              'bead-only control, the non-proximity signal, colour quench and bead settling'),
             ('literature/literature_spa_record.py',
              'bead_only_fraction, association_half_time, settling_time and the bead and capture choices; no '
              'correction fact; point and fact do not check the support word'),
             ('literature/literature_spa_extraction.py',
              'MEANING: the bead and the molecule that captures the target as two choices; bead-only percent '
              'of the total signal; three kinds of time'),
             ('literature/literature_elisa_converter.py',
              'what washes and a plate reader do: _judge_wash_loss (exp(-koff t)), _judge_signal_window (log '
              "of the fold over the blank), _judge_plateau (10 to the OD, the paper's own linear limit), "
              '_judge_estimates (two folds, the weaker counts), _judge_equilibrium (1e6 to 1e4 per M per s, '
              "a floor for diffusion to the well), the count's zero end by FIT_FREE_PARAMETERS_BY_MODEL; no "
              'count limit on the SD variance'),
             ('literature/literature_elisa_grader.py',
              'a stated fact outranks the numbers for the linear range, the wash and the equilibrium; '
              'CONSTANTS, the order KD, Ki, EC50, IC50; _direct_vs_competition works the Cheng-Prusoff Ki '
              "out from the tracer's concentration and KD, and is not applicable when there is no fold and "
              'the paper says one method alone gave the constant (single_estimate_method, read by no other '
              "kind's grader)"),
             ('literature/literature_elisa_criteria.py',
              "fourteen questions: six facts of the plate's own artefacts, three fact-then-number, four "
              'numbers, the fit model from two choices'),
             ('literature/literature_elisa_record.py',
              'signal_maximum, signal_background, detector_linear_limit, koff, wash_duration, '
              'tracer_concentration, tracer_kd, readout_signal'),
             ('literature/literature_elisa_extraction.py',
              'MEANING: the apparent KD, the EC50 as its own field, the wash count against the total wash '
              "time, the plateau against the reader's limit; the KD field does not exclude a cited KD"),
             ('literature/literature_dialysis_converter.py',
              "what a membrane does: _judge_binding_observed (5 to 15 percent, read against the paper's "
              "stated spread), _judge_free_fraction (the detector's LLOQ), _judge_recovery (both sides), "
              '_judge_adsorption (the ultrafiltration share, the correction residual), _judge_volume_shift '
              'and _judge_salt, _judge_depletion with _sites_per_protein, _judge_protein_level, '
              '_judge_equilibrium (4 hours absolute); the qualitative path and _interaction; the SD variance '
              'only at full replicates'),
             ('literature/literature_dialysis_grader.py',
              'BOUND_FROM and UNBOUND_FROM, four forms of one fraction; NOT_EQUILIBRIUM; _recorded_or_fact '
              'for recovery and adsorption; the free concentration and the bound worked out only from stated '
              'values; interaction left empty when a fraction decides'),
             ('literature/literature_dialysis_criteria.py',
              'fifteen questions by the sheet criterion they feed; which can be not applicable for a '
              'qualitative result'),
             ('literature/literature_dialysis_record.py',
              'every form of the fraction its own field; recovery, membrane_adsorption, volume_shift, '
              'salt_concentration, detection_lloq, percent_bound_spread; no IC50; point and fact do not '
              'check the support word'),
             ('literature/literature_dialysis_extraction.py',
              'MEANING: a KD from another method or a simulation is not stated, a fraction never worked out '
              'from another, an intention is not a fact (a time, a cutoff, a low-binding device)'),
             ('literature/literature_row_contract.py',
              'the settings of the four kinds: WEIGHT_UNKNOWN_BY_TYPE and _BY_CRITERION, '
              'QUALITATIVE_LOG_RATIO, QUANTITATIVE_STRENGTH_ANCHORS, each with its reason')),
 'says': 'Four kinds read a binding constant by telling the bound ligand from the free by a physical step, '
         'and that step is what can make the bound fraction wrong: a radioligand counted after filtration or '
         'centrifugation (the plain case, this converter); a radioligand on scintillant beads that give '
         'light only for what is bound to the target captured on them, with no separation at all; a partner '
         'coated on a plate and read after washes; a ligand partitioned across a membrane or separated by '
         'force (equilibrium dialysis, ultrafiltration, ultracentrifugation). So each kind asks its own '
         'questions of its separation, its record keeps the numbers those questions need, its grader hands '
         'them on, and its converter judges each on the scale on which its error reaches the constant. The '
         'regime of the titration (equilibrium, a series that brackets the constant, the level of a '
         'competition, a Ki from an IC50) is asked as of any binding curve and adjusted only where the '
         'method adds a time or a limit of its own. A designer of a kind for another method that separates '
         'bound from free starts from one question: what can this separation do to the bound fraction, and '
         'which number would a paper give that shows it.\n'
         'What the separation can falsify, by method. After a filtration the free radioligand is taken to be '
         'the added one, so a large bound fraction biases the constant: the percent bound is judged on the '
         'log of the bias of the apparent KD, 1 + f / (2 (1 - f)), full at 10 percent and conflicting at 50 '
         '(20 percent 0.82, 30 0.60, 40 0.34), and a paper that says it corrected the depletion (measured '
         'the free radioligand, or fitted a model that takes the bound ligand into account) gets 1.0 '
         'whatever the percent, because the bias is removed. The specific signal is the total minus the '
         'non-specific: the non-specific share is judged on the log of its odds p / (1 - p), the factor by '
         'which an error of the non-specific measurement reaches the specific binding, full at 50 percent '
         'and conflicting at 90 (70 is 0.61). The displacer that defines non-specific binding must fill the '
         'sites, so its excess is over its OWN Kd, found by a ladder: the fold the paper states; else its '
         'concentration over its own stated Kd; else, only when the paper says it is the unlabelled '
         "radioligand, over the radioligand's KD; else none, since another ligand has another affinity. It "
         'is judged on the log of the excess, full at 100-fold and conflicting at 1 (10-fold is 0.5), '
         'because the specific binding left in the non-specific tubes falls tenfold per tenfold of excess. '
         'Binding to the filter and dissociation during the wash are stated facts, and when the paper states '
         'nothing of them the separation method the record names switches each off where the method has no '
         'such step (no filter for scintillation proximity or centrifugation, no wash for scintillation '
         'proximity); a stated no still conflicts.\n'
         'On beads the same questions are asked with the far ends moved in, because nothing is separated: '
         'the free radioligand is never counted, the counts are relative to an unknown counting efficiency, '
         'so depletion cannot be corrected in the analysis (the form has no correction fact), and with low '
         'counts per well a small difference of two counts is lost earlier. The percent bound conflicts at '
         '30 and the non-specific share at 80, both linear in the percent (20 percent bound is 0.5); the '
         "excess conflicts at 10-fold and is judged on the occupancy x / (1 + x) of the displacer's sites, "
         'since the specific binding left is 1 / (1 + x) (20-fold is 0.53). Four questions only beads have: '
         'the control without the captured target, because the radioligand can stick to the bead (its '
         'percent of the total signal, full at 20 and conflicting at 50, linear; else the fact), the light '
         'of free radioligand near a bead it is not bound to, colour quench and bead settling. The no-wash '
         'format is a question itself; a filter and a wash are not asked.\n'
         'On a washed plate a complex that dissociates during the washes is lost from the signal, so the '
         'constant is apparent, an upper bound of the equilibrium KD. When the paper does not say the loss '
         'was considered but gives the off-rate and the total time of the washes, the share kept is '
         'exp(-koff t) and the degree is linear in koff t: full while 90 percent is kept (inside the '
         'well-to-well variation), conflicting at 10 percent kept. The reader brings two limits: the plateau '
         "over the blank wells, on the log of the fold, full at 5 (a Z' of 0.55 at a ten percent well "
         'variation) and conflicting at 1 (2 is 0.43); and, for an absorbance readout only, the plateau '
         "against the reader's linear range, full at or below 2 OD or the limit the paper states (taken at "
         'most to 4), linear in 10 to the power of the absorbance and conflicting at 4 OD (3 OD is 0.91), '
         'because a compressed top makes the apparent constant read tighter. Blank subtraction, a '
         'specificity control, avidity excluded, an active coated protein, a detection reagent that does not '
         'interfere and a reached saturation are stated facts. Two estimates must agree: a saturation KD '
         'with a competition Ki (the reported one, else one worked out from an IC50 with the stated '
         'concentration and KD of the displaced ligand), and a reported Ki with the one worked out; the '
         'weaker fold counts, on the log, full to 3-fold and conflicting at 10.\n'
         'Across a membrane the fraction bound is the difference of two measured concentrations, so it is '
         'judged against the noise of measuring. It is read from the first stated of four forms (percent '
         'bound, percent unbound, fraction bound, fraction unbound). Below 5 percent bound the criterion '
         'conflicts and the statement is not detected; above it the degree rises from 0 at 5 to 1 at 15 '
         '(three times, the ratio of the limits of quantification and of detection), so the weight does not '
         'jump where the statement flips; when the paper states the spread of its percent bound, the ramp '
         'runs from the larger of 5 and 3.3 spreads to the larger of 15 and 10 spreads, and the direction '
         'stays decided at 5. The free fraction must be measurable: the percent unbound is full at 1 '
         "percent, and the free concentration over the detector's stated limit of quantification is full at "
         '3 and conflicting at 1; the weaker counts. Losses and shifts bias the free concentration: the '
         'recovery from both chambers is judged on both sides of 80 to 120 percent (conflicting at 50 and at '
         '150), since an excess biases as much as a loss; the adsorption to the device is full at 15 percent '
         'and conflicting at 40, and for an ultrafiltration, whose filter takes free ligand out of the '
         'filtrate, also the share of the stated binding the loss could account for (adsorption x percent '
         'unbound / percent bound, full at 0.2, conflicting at 1); a stated correction leaves 0.15 of the '
         'adsorption as bias. A stated volume shift is full at 10 percent and conflicting at 30; with none, '
         'the salt is read against 100 mM scaled by the protein over plasma level (600 uM), never '
         'conflicting, because a low salt fails to rule a Donnan shift out but never shows one. The bound '
         'ligand over the protein (stated, else total minus free) is full at 1 and conflicting at 3, both '
         "multiplied by the paper's own sites per protein when its Bmax states more than one; the protein "
         'over the KD is full at 0.2 and conflicting at 0.05 (about 17 and 5 percent of a trace ligand '
         'bound). A buffer-only control equal on both sides, the protein retained, a stable ligand and a '
         'free ligand measured directly are stated facts.\n'
         'Fact or number first. In all four kinds the stated equilibrium fact decides first and only an '
         'unknown fact hands the incubation on; an incubation time alone, or what an incubation was meant to '
         'achieve, is never that fact. Elsewhere the order is set question by question: the number comes '
         'first for the bound percent after a filtration (recorded with the correction fact, whatever the '
         'fact that depletion was checked says) and on beads, for the bead-only percent, for the dialysis '
         'recovery, adsorption (with the correction fact) and protein level, and for Cheng-Prusoff once all '
         "four values are given (a stated no still conflicts first); the fact comes first for the plate's "
         'linear range and wash, and for the dialysis binding observed and volume shift.\n'
         "The regime, as for a titration in solution, and its adjustments. Equilibrium with the paper's own "
         'kinetics: the incubation is counted in its half-lives and the degree is the share of a first-order '
         'approach reached, 1 - 0.5^h, over the share at five half-lives, never conflicting; after a '
         'filtration the half-life is ln 2 / koff, the slowest the approach can be, and on beads it is a '
         'stated association half-time. Without kinetics the time needed scales as one over the constant. '
         'After a filtration it is 30 minutes x max(1, 1 nM / KD) on the same approach, never conflicting, '
         'and 30 minutes when no KD is given (0.1 nM asks 300 minutes; 60 minutes of it is 0.52). On beads '
         'and on the plate it is the log share of the plausible association rates for which the time covers '
         'five half-lives, conflicting where even the fastest has not equilibrated, and the smaller of that '
         'and a proportional floor min(1, t / 30 minutes) for what no rate shortens (beads settling and '
         'capturing the target; diffusion to a coated well); beads span 1e8 to 1e5 per M per s (a small '
         'radioligand onto its captured target) and read the KD only, the plate 1e6 to 1e4 (protein '
         'partners, and slower still onto a coated well) and scales by an EC50 or IC50 when no KD or Ki is '
         'given; with no constant both are unknown. A dialysis has no binding kinetics to read, since the '
         'membrane sets the time: 4 hours stands for five half-lives (the usual protocol of the rapid '
         'device, lenient for a slow cell; no half-time is set per device although the device is recorded), '
         'rescaled to 0 and conflicting at 1 hour (3 hours 0.89, 2 hours 0.63), and an ultrafiltration or '
         'ultracentrifugation, which is no equilibrium, is not asked when no time course is stated. So a '
         "designer takes the paper's kinetics when stated, the 1 / KD scale when only a constant is, a floor "
         'when the support adds a time of its own, an absolute time when the apparatus and not the binding '
         'sets it, and no question for a method that is no equilibrium. A stated off-rate is read for one '
         'question only: the incubation after a filtration, the wash loss on the plate.\n'
         'The series: its count is linear in the residual degrees of freedom of the fit, full at 8 with 2 '
         'fitted parameters after a filtration and on beads, full at 8 with the parameters of the model the '
         'paper states on the plate (1:1 2, Hill 3, competition 3, four-parameter or unstated 4; plate wells '
         'scatter and the read is not at equilibrium), full at 6 with 2 for dialysis (each point is a '
         'separate cell). The ends are judged on the occupancy x / (1 + x) and conflict at the KD itself: '
         'lowest 0.25 and highest 5 times the KD after a filtration and on beads, 0.2 and 10 times the '
         'reported constant on the plate (the top of a plate titration is where non-specific adsorption '
         'rises), 0.5 and 4 for dialysis. A count with no span to read is unknown everywhere. The '
         "competition's radioligand concentration (filtration, beads) is on the same occupancy, full at the "
         'KD and conflicting at 10 times it (2 times is 0.59). The Hill slope (filtration, beads) is full '
         'from 0.8 to 1.2 and conflicts at 0.5 below and at 1.5 above after a filtration, 2.0 on beads; its '
         'spread is not collected. For Cheng-Prusoff the grader works the Ki out as IC50 / (1 + L / KD) from '
         'four stated numbers, which is arithmetic and not a judgement, and records the fold; after a '
         'filtration it is judged on the log of the fold, on beads linearly (a log would differ by at most '
         '0.15), both full to 1.5 and conflicting from 5. The fit model rests on the quoted spans of the '
         'reported constants; a competition model for a saturation conflicts after a filtration, on beads '
         'and on the plate, on the plate also a one-site or Hill model for a competition, and dialysis '
         'checks no format.\n'
         'What is carried. The effect is the KD, else the Ki, in nM; an IC50 or EC50 is a half-maximal '
         'concentration that depends on the ligand it competes with, the coating or the detection, so it is '
         'never the effect, and neither is a Bmax. With no constant, filtration, beads and plate carry the '
         "experiment's stated result. Dialysis has a qualitative path of its own, since its usual result is "
         'a fraction at one concentration: no effect, the quantity kind relative_binding_response, and '
         'beside the sheet a statement with the percent bound; when no fact states binding, the statement is '
         "the sheet's reading of the fraction (the grader leaves it empty). The scoring reads that statement "
         "as it reads a stated result, a quarter of the kind's value, so a fraction below 5 percent bound "
         'opposes the binding although no sentence of the paper says it was not seen. A standard deviation '
         'becomes a variance only with the replicates supported and enough independent experiments: more '
         'than one after a filtration and at least two on beads (one experiment has no spread between '
         'experiments), three for dialysis (a deviation from one or two degrees of freedom is too unstable '
         'to set the precision of a pooled effect); the plate sets no count beyond the supported verdict. '
         'The filtration converter also carries the replicates degree into the variance check. The '
         'dependence keys are the labelled ligand, titrant or ligand as the analyte and the receptor, '
         'captured target, coated partner or protein as the other partner, with no surface: a filter, bead, '
         'plate or membrane is no surface reference. Quote support is applied once to each combined sheet '
         'criterion after filtration and on the plate, and to each member before the smallest degree is '
         'taken on beads and in dialysis.\n'
         'Settings of each kind, in the row contract. An unstated check counts 0.85 after a filtration (0.90 '
         'for the controls, defining non-specific binding being universal; 0.80 for the regime and the '
         'calibration, where depletion and equilibrium are the usual unstated failures), 0.80 on beads (0.75 '
         'for the calibration), 0.70 on the plate (0.65 for controls and regime: after the washes the read '
         'is not at equilibrium and the coating and avidity are particular to a laboratory), 0.85 for '
         'dialysis (0.80 for the calibration). A bare stated detection is worth 1.4 after a filtration, 1.2 '
         'on beads and in dialysis, 0.8 on the plate, whose washed endpoint avidity and adsorption inflate. '
         'The strength of a constant runs from 0.1 nM to 10 uM after a filtration, which loses '
         'fast-dissociating weak binders; to 100 uM on beads, where with no wash weaker binders stay; from 1 '
         'nM to 10 uM on the plate; from 10 nM to 100 uM for dialysis, a partition direct but coarse at both '
         'ends.\n'
         'The form keeps what these questions read and keeps look-alike numbers apart. The constants are '
         'separate fields filled only under the name the text uses (KD, Ki, IC50 and Bmax; the plate has an '
         'EC50 and no Bmax; dialysis has no IC50), and a KD the text cites as already known is not stated '
         "(the plate's KD field does not say this). Each spread belongs to its own constant, and an interval "
         'given as two limits is left unavailable. Concentrations are kept apart: the radioligand of a '
         "competition (never the competitor's), the ends of a series against a listed series, the displacer "
         "and the displacer's own constant (on the plate the tracer and its KD; in dialysis the total, free "
         'and bound of a reading). Percents of different totals are separate: bound of the added ligand, '
         'non-specific of the total binding, bead-only of the total signal, and in dialysis the four forms '
         'of the fraction, none worked out from another. Times are separate: the incubation before '
         'separation or counting; the half-time of an association course and the settling time on beads; one '
         'total wash time on the plate; the time a dialysis cell was kept. Wells or cells of one experiment '
         'and independent experiments are two counts. A fact is yes or no only when the text says it, and an '
         "intention is not a result: a time meant to reach equilibrium, a named excess ligand, a supplier's "
         'purity, a stated wash, named beads, a membrane cutoff, a low-binding device, a prepared buffer '
         'control. The fit model is only what the text names in words, never worked out from an equation; '
         'the dialysis form adds that a linearised plot (Scatchard, double-reciprocal) is no model name, '
         'while the filtration and bead forms read constants taken from a Scatchard plot as a no to whether '
         "a non-linear fit was used (the plate's form says neither). The assay format is not stated by a "
         'passage that describes several formats without saying which gave the constant, and a competition '
         'reported beside a saturation is one experiment (filtration, beads and plate). A unit the field '
         'does not offer is unavailable with unit_not_in_vocabulary and never converted. The filtration and '
         'plate records refuse a support word outside the vocabulary; the bead and dialysis records leave '
         "that to the form's own list. The filtration form's separation methods include scintillation "
         'proximity, so a bead experiment can also come as a filtration record: its filter and wash '
         'questions are then switched off, but its bound fraction and non-specific share are judged at the '
         'filtration ends.\n'
         'Fixed numbers. Every value above is a setting inside scoring code, named with its reason in the '
         'converter; it trades how strictly one failure of a method is graded, and no choice of an Episode '
         'turns on it. The researched far end of a range is where the number stops meaning anything, not a '
         'pass mark. The unit factors to nM, minutes, hours and rates are exact.',
 'shows': 'from function_library.literature import literature_dialysis_extraction as dialysis_form\n'
          'from function_library.literature import literature_dialysis_record as dialysis\n'
          'from function_library.literature import literature_elisa_extraction as elisa_form\n'
          'from function_library.literature import literature_elisa_record as elisa\n'
          'from function_library.literature import literature_radioligand_extraction as radioligand_form\n'
          'from function_library.literature import literature_radioligand_record as radioligand\n'
          'from function_library.literature import literature_spa_extraction as spa_form\n'
          'from function_library.literature import literature_spa_record as spa\n'
          'from function_library.literature.literature_dialysis_grader import grade_dialysis\n'
          'from function_library.literature.literature_elisa_grader import grade_elisa\n'
          'from function_library.literature.literature_radioligand_grader import grade_radioligand\n'
          'from function_library.literature.literature_spa_grader import grade_spa\n'
          '\n'
          'def empty(record, form, kind):\n'
          '    # one experiment that states nothing: every quantity unavailable, every fact unknown, no '
          'choice made\n'
          "    return {'version': record.VERSION, 'experiment_type': kind, 'experiment_ref': 'e1', "
          "'source_ref': 's1', 'assertion_ref': 'a1',\n"
          "            'preparations': dict.fromkeys(record.PREPARATION_KEYS),\n"
          "            'quantities': {n: record.unavailable(record.UNITS[n][0], n, 'not_stated_in_passage') "
          'for n in record.QUANTITIES},\n'
          "            'concentration_series': record.unavailable('nM', 'concentration_series', "
          "'not_stated_in_passage'),\n"
          "            **dict.fromkeys(form.CHOICES), 'choice_support': dict.fromkeys(form.CHOICES),\n"
          "            'facts': {n: record.fact('unknown') for n in record.FACTS}, 'spans': {}}\n"
          '\n'
          '# after a filtration the percent bound is handed on with whether the paper says it corrected the '
          'depletion\n'
          "r = empty(radioligand, radioligand_form, 'radioligand')\n"
          "r['quantities']['percent_bound'] = radioligand.point(25, 'percent', 'percent_bound', "
          "['span_pb'])\n"
          "r['facts']['depletion_corrected'] = radioligand.fact('yes', ['span_corr'])\n"
          'graded = grade_radioligand(r)\n'
          "assert graded['reasons']['ligand_depletion'] == 'percent_bound_recorded_for_the_sheet' and "
          "graded['native']['depletion_corrected'] == 'yes'\n"
          '# the separation method switches off the questions of a step the method does not have\n'
          "r['separation_method'] = 'scintillation_proximity'\n"
          'graded = grade_radioligand(r)\n'
          "assert graded['criteria']['filter_binding']['status'] == "
          "graded['criteria']['wash_dissociation']['status'] == 'not_applicable'\n"
          '\n'
          "# on beads the same percent is handed on alone (no correction is possible), and the bead's own "
          'control is a question\n'
          "s = empty(spa, spa_form, 'spa')\n"
          "s['quantities']['percent_bound'] = spa.point(25, 'percent', 'percent_bound', ['span_pb'])\n"
          "s['quantities']['bead_only_fraction'] = spa.point(30, 'percent', 'bead_only_fraction', "
          "['span_bo'])\n"
          'graded = grade_spa(s)\n'
          "assert graded['reasons']['bead_only_control'] == 'bead_only_percent_recorded_for_the_sheet' and "
          "'depletion_corrected' not in graded['native']\n"
          '\n'
          '# on a washed plate the loss during the washes is handed on as the off-rate and the time of the '
          'washes\n'
          "e = empty(elisa, elisa_form, 'elisa')\n"
          "e['quantities']['koff'] = elisa.point(0.001, '1/s', 'koff', ['span_koff'])\n"
          "e['quantities']['wash_duration'] = elisa.point(5, 'min', 'wash_duration', ['span_wash'])\n"
          "assert grade_elisa(e)['reasons']['wash_dissociation'] == 'wash_loss_recorded_for_the_sheet'\n"
          '\n'
          '# across a membrane the fraction is read from the first stated of four forms, and an '
          'ultrafiltration is not asked about equilibrium\n'
          "d = empty(dialysis, dialysis_form, 'dialysis')\n"
          "d['quantities']['percent_unbound'] = dialysis.point(92.0, 'percent', 'percent_unbound', "
          "['span_fu'])\n"
          "d['quantities']['equilibration_time'] = dialysis.point(2, 'h', 'equilibration_time', ['span_t'])\n"
          "d['separation_method'] = 'ultrafiltration'\n"
          'graded = grade_dialysis(d)\n'
          "assert graded['native']['percent_bound'] == 8.0 and graded['criteria']['equilibrium']['status'] "
          "== 'not_applicable'\n"
          "d['separation_method'] = 'equilibrium_dialysis'\n"
          "assert grade_dialysis(d)['reasons']['equilibrium'] == 'equilibration_time_recorded_for_the_sheet'",
 'runs': 'python',
 'leads_to': (('literature/lessons/literature_populated_grader/literature_populated_grader/the_judge_of_a_kind_makes_researched_values_gradual.py',
               'the judge every kind has: researched values made gradual, the questions asked of each, the '
               'shared rules for a count and for replicates, which this lesson does not repeat'),
              ('literature/lessons/experimental_activity_evidence_literature_assay_grading/grade_assay/a_converter_puts_one_kind_onto_the_common_sheet_of_its_class.py',
               'how a converter puts any kind onto the binding sheet: the combining rule, the effect, the '
               'variance, the stated result when no constant is given'),
              ('literature/lessons/literature_fp_converter/convert_fp/a_binding_constant_from_a_titration_in_solution_is_judged_by_the_same_regime_questions_against_the_papers_own_constant.py',
               'the incubation of a binding read in solution, from which the adjustments here (a floor, an '
               'absolute time, no question) depart; and another bead method, whose signal is amplified and '
               'relative, set beside the counted beads here'),
              ('literature/lessons/literature_row_contract/weight_unknown/how_much_an_unstated_check_counts_is_set_per_kind.py',
               'how the unknown weight of each of these kinds was set'),
              ('literature/lessons/literature_quote_support/apply_support/how_directly_a_quote_states_a_value_is_kept_unjudged_by_the_grader_and_lowers_only_the_degree_on_the_sheet.py',
               'the quote support these converters apply, once to the combined criterion in two of them and '
               'to each member in the other two'),
              ('literature/lessons/literature_spr_record/fact/the_experiments_stated_result_as_a_yes_or_no_fact.py',
               'the stated result binding_detected that carries a result with no constant'),
              ('literature/lessons/literature_leaf_extraction/method_request/the_reader_first_names_the_methods_its_text_reports_and_code_then_fills_one_form_for_each.py',
               'how a text comes to be read under the kinds it holds: the model names every offered method '
               'the text reports, and one form is filled for each method named'))}
