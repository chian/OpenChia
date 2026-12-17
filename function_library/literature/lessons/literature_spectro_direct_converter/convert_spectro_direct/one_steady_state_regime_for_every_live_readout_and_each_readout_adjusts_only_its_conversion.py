LESSON = {'topic': 'A rate read live from a signal: every readout is judged on one steady-state regime with the same '
          'researched values and takes as its effect one rate the paper states, never the raw signal; what '
          'each readout adjusts is the conversion of its signal into an amount, judged on the physics of how '
          'that conversion fails, and a value of the regime only where the readout itself forces the '
          'experiment away from it',
 'use_when': 'building the form, the questions, the grader and the converter for a measurement that follows '
             'a rate live through an instrument signal (light absorbed or emitted, an ion current, heat, a '
             'dissolved gas, base added to hold a pH, NMR integrals, an electrode current), or adapting such '
             'a piece built for one readout to another: what stays the same (the share consumed, the enzyme '
             'against the substrate, the substrate series, replicates, controls, which stated rate is the '
             'effect), what changes with the readout (how the signal becomes an amount and how that fails, '
             'on which scale each such number is judged, which checks are grouped together), and when a '
             'shared value such as the top of the series or the share consumed is moved',
 'files': ('task.py', 'credit.py'),
 'seen_in': (('literature/literature_spectro_direct_converter.py',
              'the plain variant the others are adjusted from: CONSUMED_*, ENZYME_RATIO_*, LOW_/HIGH_FACTOR, '
              'MIN_SUBSTRATE_CONCENTRATIONS, MIN_REPLICATES with their range review in the docstring; the '
              "readout's own judge is _apparent_absorbance_bias with STRAY_LIGHT 0.01, ABSORBANCE_FULL 1 and "
              'ABSORBANCE_ZERO 3'),
             ('literature/literature_spectro_direct_grader.py',
              'thirteen questions; _extinction_coefficient_stated (coefficient and wavelength stated is '
              'supported, either missing unknown, never conflicting) and _absorbance_range (the highest '
              'absorbance recorded for the sheet); the shared _initial_rate_regime, _enzyme_substrate_ratio, '
              '_substrate_range, _replicates and the either-of-two _spontaneous_reaction_control'),
             ('literature/literature_spectro_direct_criteria.py',
              'SPECTRO_DIRECT_CRITERIA: the thirteen questions, each with what it reads and every status it '
              'can give'),
             ('literature/literature_spectro_direct_record.py',
              'the shared shape of the form: the four rate quantities each with its spread, Km, one '
              'substrate concentration, enzyme concentration (nM or uM), share consumed, enzyme mass in kDa, '
              "replicate count, the series; the readout's own fields wavelength, extinction_coefficient, "
              'absorbance_max'),
             ('literature/literature_spectro_direct_extraction.py',
              'MEANING keeps kcat (per enzyme) apart from specific activity (per mass) and the Km from the '
              'one concentration and the series; a plain rate in concentration per time has no field'),
             ('literature/literature_fluorogenic_converter.py',
              '_inner_filter_bias 1 - 10^(-A/2), full 0.05, zero 1.0; HIGH_FACTOR 5 with its reason '
              '(inner-filter loss, DMSO-borne surrogate peptides, substrate inhibition); the inner-filter '
              'question alone makes matrix_interference; the one converter that passes '
              "'interaction_not_stated' when the paper states nothing"),
             ('literature/literature_fluorogenic_grader.py',
              'fourteen questions; standard curve and linear range are facts; _inner_filter_effect reads the '
              'fact first (a stated no conflicts, a stated check or correction supports whatever the '
              'absorbance) and records the absorbance only when neither is stated; NM_PER_UNIT allows pM'),
             ('literature/literature_fluorogenic_criteria.py',
              'FLUOROGENIC_CRITERIA: the fourteen questions with their rules'),
             ('literature/literature_fluorogenic_record.py',
              'inner_filter_absorbance (the larger of the absorbances at excitation and emission) in place '
              'of the absorbance fields; enzyme in pM, nM or uM; specific activity also in pmol/min/mg; '
              'facts fluorophore_standard_curve, signal_within_linear_range, inner_filter_addressed'),
             ('literature/literature_fluorogenic_extraction.py',
              "MEANING says a rate in fluorescence units per minute is not a specific activity (the kind's "
              'instruction text in literature_leaf_extraction.py says it and a rate in uM per minute are '
              'none of the four); the form has no field for the wavelengths, the fluorophore, the gain or '
              "the plate, which the converter's docstring says are not judged"),
             ('literature/literature_luminescent_converter.py',
              'CONSUMED_FULL_PERCENT 20 and HIGH_FACTOR 5, each with its reason; _judge_standard_range on '
              'the log of the highest product over the highest standard (full 1, zero 10); _judge_z_prime '
              'linear from 0.5 to 0, grouped with the controls in background_alternatives; '
              'detection_interference_control makes matrix_interference'),
             ('literature/literature_luminescent_grader.py',
              "fifteen questions; _standard_range (a stated 'not within' conflicts, otherwise the ratio is "
              "recorded even when 'within' is stated yes); _assay_window records Z' and is never supported "
              'or conflicting'),
             ('literature/literature_luminescent_criteria.py',
              'LUMINESCENT_CRITERIA: the fifteen questions with their rules'),
             ('literature/literature_luminescent_record.py',
              'z_prime, standard_curve_highest and product_concentration_highest (both as concentrations in '
              'the reaction, so their ratio can be taken); facts detection_interference_control, '
              'standard_curve_used, signal_in_standard_range; specific activity also in pmol/min/ug'),
             ('literature/literature_luminescent_extraction.py',
              'no field for raw light; a signal-to-background ratio may be given as the fold over control; '
              'the reagent brand is not asked'),
             ('literature/literature_continuous_ms_converter.py',
              '_judge_calibration on log(1 - R^2) (full 0.01, zero 0.2); _lag_bias (tau/T)(1 - exp(-T/tau)) '
              'with LN10 turning a window over t90 into a window over tau (full 20, zero 1); '
              'matrix_matched_calibration makes matrix_interference; the response window joins the rate '
              'regime'),
             ('literature/literature_continuous_ms_grader.py',
              'fifteen questions; calibration with standards and matrix-matched calibration are facts; '
              '_calibration_linearity records R^2; _response_time_window records the window over the '
              'response time; product identity is the fact signal_specific_to_product'),
             ('literature/literature_continuous_ms_criteria.py',
              'CONTINUOUS_MS_CRITERIA: the fifteen questions with their rules'),
             ('literature/literature_continuous_ms_record.py',
              'calibration_r_squared, signal_delay_time and rate_window (two fields in seconds) in place of '
              'the absorbance fields; facts calibrated_with_standards, matrix_matched_calibration, '
              'signal_specific_to_product'),
             ('literature/literature_continuous_ms_extraction.py',
              'the form of a rate read through an instrument that needs calibration and lags the reaction; '
              'the number of standards is not asked'),
             ('literature/literature_itc_kinetics_converter.py',
              '_judge_regime linear in the share (the rate read at an instant), CONSUMED_ZERO_PERCENT 60; '
              '_judge_blank (control heat over reaction heat, full 0.1, zero 1.0) and _judge_noise (noise '
              'over reaction heat, full 0.1, zero 0.3), both linear; background_alternatives takes the two '
              'dilution controls and the control heat share'),
             ('literature/literature_itc_kinetics_grader.py',
              'sixteen questions; _uw puts the three powers on uW by exact factors (1 ucal/s is 4.184 uW) '
              'before the ratios; _enthalpy_stated is supported or unknown, never conflicting; two dilution '
              'controls each on its own; steady_power_plateau plays the part of the linear curve'),
             ('literature/literature_itc_kinetics_criteria.py',
              'ITC_KINETICS_CRITERIA: the sixteen questions; POWER_UW_PER_UNIT, an exact conversion'),
             ('literature/literature_itc_kinetics_record.py',
              'reaction_enthalpy (a size, since every number must be above 0), thermal_power, dilution_power '
              'and baseline_noise in one vocabulary of power units; injection_mode a choice no question '
              'reads'),
             ('literature/literature_itc_kinetics_extraction.py',
              'MEANING asks the reaction enthalpy as a size without its sign and keeps the three powers and '
              "the two control injections apart; the kind's instruction text in "
              'literature_leaf_extraction.py keeps a binding titration on the same instrument out of this '
              'form and forbids working a rate from a power and an enthalpy'),
             ('literature/literature_oxygen_electrode_converter.py',
              '_judge_regime on the share of the OXYGEN consumed (same 10 and 90 and the same average-rate '
              'bias); _judge_oxygen_supply on the fractional saturation of the starting oxygen over the '
              'oxygen Km (full 5, zero 0.1), grouped with the series in kinetic_model; oxygen_use_coupled in '
              'attribution; the stoichiometry of oxygen to product is not converted'),
             ('literature/literature_oxygen_electrode_grader.py',
              'fourteen questions; _oxygen_supply records the starting oxygen over the oxygen Km; the stated '
              'result is the fact oxygen_change_detected_above_control'),
             ('literature/literature_oxygen_electrode_criteria.py',
              'OXYGEN_ELECTRODE_CRITERIA: seven questions on what the oxygen use is attributed to and seven '
              'on how well the rate was measured; response time, stirring and sensor kind rest no question'),
             ('literature/literature_oxygen_electrode_record.py',
              'oxygen_consumed_percent, starting_oxygen and oxygen_km in place of the share of substrate '
              'consumed and the optical fields; choices sensor_kind and oxygen_change kept for a reviewer; '
              'no criterion rests on a choice, since a choice holds no span after the records of an '
              'experiment are merged, so what a check must read is asked as a fact or a quantity with its '
              'own quote'),
             ('literature/literature_oxygen_electrode_extraction.py',
              'MEANING keeps the Km for the substrate apart from the Km for oxygen, and the coupling of the '
              "oxygen to the product apart from the product's identity"),
             ('literature/literature_ph_stat_converter.py',
              '_judge_proton_yield on the log of the titrated share 1 / (1 + 10^(pKa - pH)) (full 0.95, zero '
              '0.10); _judge_buffer on the log of the buffer concentration (full 2 mM, zero 100 mM); '
              'CRITERIA_MAP groups the checks by the proton source they rule out (carbon dioxide with the '
              'controls; titrant, proton yield and buffer as calibration)'),
             ('literature/literature_ph_stat_grader.py',
              'fifteen questions; _proton_yield and _buffer_capacity read a stated correction or a stated '
              'unbuffered reaction first (supported) and otherwise record the number; a correction stated as '
              'not made is never conflicting'),
             ('literature/literature_ph_stat_criteria.py',
              'PH_STAT_CRITERIA: each of the fifteen rules out one source of base or one error between the '
              'base added and the rate'),
             ('literature/literature_ph_stat_record.py',
              'ph_set_point, product_pka and buffer_concentration in place of the optical fields; facts '
              'carbon_dioxide_excluded, titrant_standardized, ionization_corrected, reaction_unbuffered; its '
              'docstring says the grader does not judge the quote support and the converter does, and that '
              'the spread kind is recorded and no criterion rests on it'),
             ('literature/literature_ph_stat_extraction.py',
              "a plain titrant addition rate has no field; the buffer concentration is never the titrant's"),
             ('literature/literature_nmr_timecourse_converter.py',
              '_judge_signal_to_noise on 1/ratio (full 150, zero 3); _judge_relaxation on the recovered '
              'fraction 1 - exp(-delay/T1) (full 5, zero 0.2); _judge_time_points (full 6, zero 2); the '
              "series moved for the method's sensitivity: MIN_SUBSTRATE_CONCENTRATIONS 5, LOW_FACTOR 0.5 "
              'with LOW_ZERO_FACTOR 4'),
             ('literature/literature_nmr_timecourse_grader.py',
              'fifteen questions; _quantitation_reference (an internal standard or a closed mass balance; a '
              'standard stated not used is unknown, a balance stated not closed fails only when neither is '
              "yes); _relaxation reads 'not fully relaxed' first, then the delay over T1; a pre-reaction "
              'spectrum stands where the no-substrate control stands elsewhere'),
             ('literature/literature_nmr_timecourse_criteria.py',
              'NMR_TIMECOURSE_CRITERIA: the fifteen questions; S_PER_UNIT, an exact conversion'),
             ('literature/literature_nmr_timecourse_record.py',
              'signal_to_noise, relaxation_delay, longest_t1 and time_point_count in place of the optical '
              "fields; nucleus a choice no question reads (the converter's docstring: the signal-to-noise "
              'carries what the nucleus and the field give); facts pre_reaction_spectrum, product_assigned, '
              'internal_standard_used, mass_balance_closed, fully_relaxed_acquisition'),
             ('literature/literature_nmr_timecourse_extraction.py',
              "a plain rate in uM/min, which an integral slope gives, has no field (the converter's "
              "docstring and the kind's instruction text say it is none of the four); relaxation_delay and "
              'longest_t1 are two fields, and time_point_count is a whole number'),
             ('literature/literature_protein_film_electrochem_converter.py',
              '_turnover_from_current: kcat = j / (n F Gamma) only when the three are stated and '
              "electroactive_coverage_determined is yes, origin 'derived', the weakest support, no variance; "
              '_judge_film_loss linear (full 10, zero 90 percent); no share consumed and no enzyme ratio; '
              'normalization_basis takes the coverage fact and the film loss; enzyme_mass_g_per_mol always '
              'None; not judged: the size of the coverage (no limit holds across enzymes and electrodes) and '
              'the scan and rotation rates (the facts steady_state_wave and mass_transport_excluded carry '
              'what they are for)'),
             ('literature/literature_protein_film_electrochem_grader.py',
              'fourteen questions, eleven on one fact; _film_stability (a stated correction supports; a '
              'stated share lost is recorded even when the loss is stated not corrected; a stated no with no '
              'share conflicts); bare-electrode and no-substrate controls each on its own'),
             ('literature/literature_protein_film_electrochem_criteria.py',
              "PROTEIN_FILM_ELECTROCHEM_CRITERIA: whether the current is the enzyme's, what it is a rate of, "
              "whether it is the enzyme's own kinetics"),
             ('literature/literature_protein_film_electrochem_record.py',
              'catalytic_current_density, electroactive_coverage, electrons_per_turnover and '
              'film_loss_percent; no specific activity, no enzyme concentration, no enzyme mass; the '
              'potential is a fact (potential_referenced), not a number'),
             ('literature/literature_protein_film_electrochem_extraction.py',
              'MEANING keeps current density, coverage and electrons per turnover apart (a turnover is a '
              'rate per enzyme, not a current) and counts replicates as films or electrodes, not scans; the '
              "kind's instruction text in literature_leaf_extraction.py tells the model never to work out a "
              'turnover from them'),
             ('literature/literature_leaf_extraction.py',
              'the instruction text of each of the nine kinds: what the method is, the look-alike fields, '
              'never to compute a value'),
             ('literature/literature_row_contract.py',
              'WEIGHT_UNKNOWN_BY_TYPE, WEIGHT_UNKNOWN_BY_CRITERION and QUALITATIVE_LOG_RATIO (the magnitude) '
              'for the nine kinds, each with its reason; a result stated in words alone, with no number, '
              "counts its kind's magnitude times STATED_ONLY_STRENGTH 0.25, for a detection and a "
              'non-detection alike; ACTIVITY_EFFECT_ORDER'),
             ('literature/literature_activity_direction.py',
              "select_activity_effect takes the first stated quantity of the class's order"),
             ('literature/literature_populated_grader.py',
              "GRADERS and JUDGES pick each kind's grader and judge by the record's kind"),
             ('literature/literature_page_update.py',
              "CONVERTERS picks each kind's converter; enzyme_mass_g_per_mol and qualitative_effect are read "
              'there'),
             ('literature/experimental_activity_evidence_literature_binding_reader.py',
              '_SCALES: the exact factors that put every concentration on nM before a ratio is taken')),
 'says': 'Nine kinds of enzyme assay read a rate live from a signal: an absorbance, a fluorescence, a '
         'luciferase light, an ion current, a thermal power, the dissolved oxygen, the base a pH-stat adds, '
         'NMR integrals and the current of an enzyme film on an electrode. Each is built from the same five '
         'files (a record and its form, a criteria file, a grader, a converter onto the common sheet of '
         'enzyme rates). They judge one steady-state regime with the same researched values, and take as the '
         'effect one rate quantity the paper states, never the raw signal. What each readout adjusts is the '
         'conversion of its signal into an amount and the way that conversion fails, judged on the physics '
         'of that failure; and a value of the regime only where the readout itself keeps the experiment from '
         'meeting it. The absorbance kind is the plain one the others were adjusted from. A designer facing '
         'a new readout keeps the regime, asks what turns the signal into an amount and how that fails, and '
         'moves a shared value only where the readout forces the experiment away from it.\n'
         'What every kind shares. The form asks the result only as four stated quantities, each with its own '
         'spread in its own unit: kcat/Km, kcat (per enzyme), specific activity (per mass of protein) and '
         "the fold over the paper's own control (the enzyme-film kind has no specific activity and asks the "
         'other three). The raw slope of the signal (absorbance or fluorescence units per minute, light, ion '
         'current, titrant per minute, thermal power, an integral slope in uM/min, a current) has no field '
         'and is never an effect: it is a number of one instrument until the conversion makes it a rate of '
         'the enzyme, and the instructions forbid the model to work a rate out. When several are stated the '
         'converter takes the first of that order (kcat/Km needs neither the active-site amount nor '
         'saturation; kcat needs both; specific activity counts inactive protein and depends on the one '
         'substrate concentration used; a fold rests on a control that differs between papers), changes only '
         "its unit by exact factors, and passes the enzyme's molar mass up in g/mol for the scale of a "
         'specific activity. The effect is taken from what is stated whatever the checks say: a fold needs '
         'no calibration, so it stands when the conversion is not stated, and every check lowers the weight '
         "of the result, never its direction. With no rate stated, the paper's own yes or no on activity "
         'above its control carries the direction. The form keeps apart what the text confuses (the Km, the '
         'one substrate concentration of the rate and the series; a no-enzyme blank, an inactive enzyme and '
         'a no-substrate control), and it asks exactly the numbers the grader divides, since a number the '
         'form does not ask cannot be judged later. The criteria read the conditions; only the converter '
         'reads the four quantities, their spreads, the kind of spread and the enzyme mass.\n'
         'The regime. The grader judges no number: it puts concentrations on nM by exact factors, works out '
         'the ratio, and hands it over with a reason ending _recorded_for_the_sheet; the converter judges '
         'it. (1) The share of the substrate consumed in the window of the rate, on the shortfall of a rate '
         'averaged over a first-order progress curve (the worst case, substrate far below the Km), 1 - f / '
         '-ln(1 - f): full at 10 percent (about 5 percent short), none and conflicting at 90 (61 percent '
         'short: an end point, not a rate). A curve stated not linear conflicts first; otherwise a stated '
         'share is judged even when the curve is stated linear, because a slope looks linear only while the '
         'substrate saturates; only without a share does a stated linear curve support. A paper that fits '
         'its whole curve states no share and is not judged on it. (2) The enzyme over the substrate plus '
         'the Km, linear in its log, full at 0.01 and none at 1: the steady-state rate law holds only while '
         'this is small, and its error is of the order of the ratio. (3) The substrate series on the '
         'fractional saturation S / (S + Km) of its ends, not on S / Km: the top full at 10 Km (10/11 of a '
         'plateau that is a free amplitude, known only by reaching it), the bottom full at 0.2 Km (1/6), '
         'both none and conflicting at the Km; the bottom is judged only when the series has one distinct '
         'from its top, since one concentration is a short series and not a badly placed one; the count '
         'lowers the degree from full at 6 to 0 at 2, linear in the degrees of freedom left after the two '
         'fitted parameters (4 give 0.5), and never conflicts; the weakest of the ends and the count counts. '
         'A substrate that inhibits at high concentration is not seen by this judgement. The same shape '
         'serves any constant of a hyperbolic response. (4) Replicates as precision, min(1, sqrt(n / 3)) '
         'when independence is stated yes; independence not stated is unknown, and stated no (repeated reads '
         "of one mixture) is the grader's conflicting. (5) The facts with no number (the blank, which either "
         'a no-enzyme or an inactive-enzyme control answers; the no-substrate control; the rate proportional '
         'to the enzyme; the product identified; the active enzyme determined; the native substrate; the '
         'purified enzyme): yes supported, no conflicting, silence unknown. On the sheet a criterion takes '
         'the smallest degree of its members, and one unknown member makes it unknown: a number that papers '
         'seldom report, put in one criterion with controls they often state, leaves those controls counting '
         "only the kind's unknown weight whenever the number is missing (the luminescent Z' beside the "
         "blanks, the calorimeter's control heat beside its dilution controls, the NMR signal-to-noise and "
         "relaxation beside the quantitation reference, the pH-stat's proton yield and buffer beside the "
         'titrant). The pH and the temperature are judged in no kind, since the claim carries no condition.\n'
         'What each readout adjusts, and when a designer wants the same adjustment.\n'
         'Absorbance (the plain kind). The conversion is an extinction coefficient: stated with its '
         'wavelength is supported, either missing is unknown and never conflicting (an unstated constant '
         'does not show the rate wrong), and its value is not judged. Its failure is stray light: the '
         'highest absorbance is judged on the shortfall of the apparent absorbance, -log10((10^-A + s) / (1 '
         '+ s)) against A with s 1 percent: full at A = 1 (4 percent short), none at 3 (35 percent). A low '
         "absorbance is not judged; the paper's own spread carries it. Unknown weight 0.85; blank 0.75; "
         "attribution 0.80; calibration, normalization and sampling 0.90 (a common chromophore's coefficient "
         'is known). Evidence magnitude 1.2.\n'
         'Fluorescence. The signal is in instrument units: a standard curve of the free fluorophore and the '
         'signal kept in the linear range are facts; the mixture absorbing the light is its failure, judged '
         'on the signal lost in a right-angle cuvette read at the centre, 1 - 10^(-A / 2): full at 0.05 (5.6 '
         'percent lost), none at 1.0 (68 percent), where a one-formula correction is no longer trusted; the '
         'record keeps the larger of the absorbances at excitation and emission, so the loss is a lower '
         "bound. This check alone fills the sheet's matrix interference; a stated check or correction "
         "settles it whatever the absorbance, and a stated 'not checked' conflicts even beside a low "
         'absorbance. The top of the series moves to 5 Km (5/6 of the plateau): inner-filter loss, poorly '
         'soluble surrogate peptides and substrate inhibition cap how high a fluorogenic substrate goes. '
         'Take 5 where the plateau is constrained some other way or the readout limits its reach, 10 where '
         'it is a free amplitude the experimenter can reach. Enzyme may be stated in pM. A surrogate '
         'substrate stated so makes the relevance of the assertion conflicting, which removes that '
         "criterion's weight and never the direction. Unknown weight 0.80; blank 0.70 (the substrate falling "
         'apart and autofluorescence are the main false positive); calibration and matrix 0.75. Magnitude '
         '1.1.\n'
         'Luminescence. The reagent reads ADP, ATP or NAD(P)H, not the reaction, and the light is relative: '
         'a standard series used is a fact, and the highest product read over the highest standard is judged '
         "on its log (full at 1, 0.70 at 2, none at 10), an extrapolation beyond the series; a stated 'not "
         "within the range' conflicts, and the ratio is judged even when 'within' is stated. A check that "
         'the luciferase step is not disturbed by the mixture fills matrix interference. A plate assay has a '
         "Z' factor, judged linear from 0.5 down to 0 and grouped with the blanks; the form refuses 0 or "
         'below, so it never conflicts. Two regime values move: the share consumed is full up to 20 percent, '
         "because the light must rise over the reagent's baseline and these assays run at a few to about 30 "
         'percent conversion; the top of the series is 5 Km, because the reagents tolerate ATP only to about '
         '1 mM. Move a regime value this way only where the readout makes the usual value unreachable, or '
         'the common way of running the method would be graded down for no fault. A fold of signal over '
         "background includes the reagent's baseline, so it understates the net fold. Unknown weight 0.80; "
         'blank and matrix 0.75; attribution 0.70 (carried-over ATP, a contaminating ATPase). Magnitude '
         '1.0.\n'
         "Ion current (mass spectrometry live). Calibration with standards and standards in the assay's "
         'matrix are facts (the second fills matrix interference); the calibration line is judged on log(1 - '
         'R^2), full at 0.01, none at 0.2, the scatter of a reading going as the root of what the line '
         'leaves unexplained (the number of standards is not collected). The inlet lags the reaction: the '
         'window over the response time (t90) is turned into a window over the time constant by ln 10 and '
         'judged on the shortfall of a slope read through a first-order lag, (tau / T)(1 - exp(-T / tau)): '
         'full at 20 time constants (5 percent), none at 1 (63 percent), a worst case since the passage '
         'rarely says where the window starts; it joins the rate regime. Product identity is a signal '
         'specific to the product (an isotope label). Unknown weight 0.85; blank 0.75; calibration and '
         'matrix 0.80; attribution keeps the default, a mass naming the product more surely than an '
         'absorbance. Magnitude 1.2.\n'
         'Heat (calorimetry kinetics). The rate is the power over the cell volume and an apparent enthalpy: '
         'the enthalpy stated (supported or unknown, never conflicting) and measured on its own in the assay '
         'buffer (a fact, since buffer protonation adds to the apparent heat). Two dilution injections are '
         'two controls, each on its own. The control heat over the reaction heat is judged linear, full at '
         '0.1, none at 1; the baseline noise over the reaction heat linear, full at 0.1 (signal to noise 10, '
         'the limit of quantification), none at 0.3 (the limit of detection); the powers are put on one unit '
         'by exact factors first, and a peak-to-peak noise, about five standard deviations, is judged more '
         'strictly. The share consumed moves: the rate is the power at an instant, not an average over a '
         'window, so it falls short by f itself and is judged linear, full at 10 percent, none at 60, which '
         'is about the 2.6-fold error the averaged kinds reach only at 90. Take this wherever a rate is read '
         'at an instant. A steady plateau of the power stands for the linear curve, and the response time '
         'taken into account is a fact. A calorimeter needs heat, so it often runs at high enzyme and the '
         'enzyme ratio matters more. Unknown weight 0.80; blank 0.70 (dilution heat); attribution 0.75 (heat '
         'is non-specific). Magnitude 1.0.\n'
         'Oxygen. The quantity read is also a reagent that runs out in a closed chamber. The share consumed '
         'is the share of the oxygen, on the same averaged-rate shortfall and the same 10 and 90; and the '
         "oxygen left is judged as a second substrate, the starting oxygen over the enzyme's Km for oxygen "
         'on the fractional saturation, full at 5 (83 percent of the maximum rate), none at 0.1, low because '
         'many flavin oxidases have a Km for oxygen above air-saturated buffer and their activity is still '
         'real; it sits with the series in the kinetic model. An oxygen trace names no reaction, so the '
         'coupling of the oxygen to the product is a question of attribution, and the electrode calibration '
         '(air-saturated and zero points) is the conversion. The oxygen-to-product stoichiometry is not '
         'converted: it is within one order of magnitude and the strength scale is a log. Response time and '
         'stirring are not asked (the enzyme is far slower than the sensor). Unknown weight 0.80; blank 0.65 '
         '(autoxidation, sensor drift); attribution 0.70 (uncoupled use); calibration 0.90. Magnitude 1.0. '
         'Take both steps whenever the signal is a reagent the reaction uses: how much is gone on the bias '
         "of the rate, how much is left on the enzyme's saturation with it.\n"
         'Base added (pH-stat). The base counts every proton, so the checks are grouped by the source they '
         "rule out: carbon dioxide exclusion with the controls; the titrant's standardization, the proton "
         'yield and the buffer as the calibration. The proton yield is the share 1 / (1 + 10^(pKa - pH)) of '
         'the product acid titrated, a multiplicative error judged on its log, full at 0.95, none at 0.10 '
         '(pKa at the pH gives about 0.72); a buffer makes the base lag, judged on the log of its '
         'concentration, full at 2 mM, none at 100 mM. A stated correction or an unbuffered reaction settles '
         'each first; a correction stated as not made is not shown wrong and is not conflicting. The enzyme '
         'ratio is recorded only from a stated Km (an interfacial Km of a lipase is not a bulk Km). Unknown '
         'weight 0.80; blank 0.70 (ester hydrolysis rising with pH, dissolved carbon dioxide); attribution '
         '0.75; calibration 0.85. Magnitude 1.0, under absorbance because a count of all protons is less '
         'selective. Copy this grouping for any readout that counts everything of a kind.\n'
         'NMR integrals. The product is seen by its own signal (assigned, not inferred), and a time-zero '
         'spectrum stands where a no-substrate control stands elsewhere. An integral is an amount only with '
         'a reference (an internal standard or a closed mass balance; a standard stated not used is unknown, '
         'since a share of the sum still reads), nuclei relaxed between scans, and signal well over noise. '
         'Signal-to-noise is judged on 1/ratio, full at 150, none at 3 (30 gives 0.92); the delay over the '
         'longest T1 on the fraction recovered, 1 - exp(-delay / T1), full at 5, none at 0.2, not higher '
         "because a reduced flip angle the record does not ask makes a short delay legitimate; a stated 'not "
         "fully relaxed' conflicts first, and stated numbers are judged even when 'fully relaxed' is stated; "
         'the number of spectra counts residual degrees of freedom of a line (full at 6, 0 at 2). The series '
         "moves for the method's insensitivity: the count is full at 5 (each concentration is a whole time "
         'course in the magnet), and the bottom is full at 0.5 Km and none at 4 Km, because below about 50 '
         'to 100 uM no useful signal is read; the top stays at 10. Unknown weight 0.85; blank 0.80 and '
         'attribution 0.90 (the spectra show spontaneous change, impurity and product); calibration 0.80 '
         '(methods texts often omit relaxation, noise and reference). Magnitude 1.2.\n'
         'Electrode current (enzyme film). A current is a rate per area of electrode, not per enzyme, and is '
         'never the effect; the share consumed and the enzyme ratio do not apply, and the rate regime is two '
         'facts (mass transport excluded, a steady-state wave). A turnover the paper does not state is '
         'worked out by code as kcat = j / (n F Gamma) when, and only when, the current density, the '
         'coverage and the electrons per turnover are stated and the coverage was measured on the film: '
         "arithmetic by definition, origin 'derived', the weakest support of its three inputs, no variance; "
         'a coverage that is only the protein applied would make the formula meaningless. The form keeps the '
         'three apart and forbids the model the sum. Film loss is judged linear, full at 10 percent, none at '
         '90 (an averaged current is low by half the loss); a stated correction supports, a stated share is '
         'judged by its size even when the loss is stated not corrected, and only a stated no with no share '
         'conflicts. The potential is a fact, not a number, since every number must be above 0. No specific '
         'activity, so no molar mass. Unknown weight 0.75; blank 0.65; normalization 0.60 (without coverage '
         'a current is only relative). Magnitude 1.0. Do the same wherever a paper states the parts of a '
         'quantity: keep them apart in the form, derive in code only by a definition, and let a fact say '
         'whether the parts mean what the definition needs.\n'
         'Fixed numbers. Every value above is a researched setting inside scoring code, marked for an expert '
         "to confirm, with its reason beside it; it trades how strictly that readout's quality is graded, "
         'and no choice of an Episode turns on it. The unknown weights and magnitudes trade how much a '
         'missing check, or a bare statement, counts against other methods. The unit factors, ln 10, the '
         'Faraday constant and the kDa to g/mol factor are exact by definition.',
 'shows': 'from function_library.literature.literature_spectro_direct_criteria import '
          'SPECTRO_DIRECT_CRITERIA\n'
          'from function_library.literature.literature_spectro_direct_grader import grade_spectro_direct\n'
          'from function_library.literature.literature_spectro_direct_record import FACTS, PREPARATION_KEYS, '
          'QUANTITIES, UNITS, fact, point, unavailable\n'
          '\n'
          '# A record that states a Km, a series, the share consumed, the highest absorbance, a no-enzyme '
          'blank, and\n'
          '# a replicate count with independence stated no.\n'
          "record = {'experiment_ref': 'e1', 'source_ref': 's1', 'assertion_ref': 'a1', 'preparations': "
          'dict.fromkeys(PREPARATION_KEYS),\n'
          "          'quantities': {n: unavailable(UNITS[n][0], n, 'not_stated_in_passage') for n in "
          'QUANTITIES},\n'
          "          'concentration_series': unavailable('uM', 'concentration_series', "
          "'not_stated_in_passage'),\n"
          "          'spread_kind': None, 'choice_support': {'spread_kind': None},\n"
          "          'facts': {n: fact('unknown') for n in FACTS}, 'spans': {}}\n"
          "record['quantities']['km'] = point(50.0, 'uM', 'km', ['span_1'])\n"
          "record['concentration_series'] = point([10.0, 100.0, 500.0], 'uM', 'concentration_series', "
          "['span_2'])\n"
          "record['quantities']['substrate_consumed_percent'] = point(40.0, 'percent', "
          "'substrate_consumed_percent', ['span_3'])\n"
          "record['quantities']['absorbance_max'] = point(2.0, 'AU', 'absorbance_max', ['span_4'])\n"
          "record['quantities']['replicate_count'] = point(3, 'count', 'replicate_count', ['span_5'])\n"
          "record['facts']['independent_replicates'] = fact('no', ['span_6'])\n"
          "record['facts']['no_enzyme_control'] = fact('yes', ['span_7'])\n"
          'graded = grade_spectro_direct(record)\n'
          "declared = {c['id']: {(status, reason) for status, reason, _ in c['returns']} for c in "
          'SPECTRO_DIRECT_CRITERIA}\n'
          "assert list(graded['criteria']) == [c['id'] for c in SPECTRO_DIRECT_CRITERIA]\n"
          "assert all((v['status'], graded['reasons'][k]) in declared[k] for k, v in "
          "graded['criteria'].items())\n"
          "# the regime's numbers and the readout's own number are recorded for the sheet, not judged\n"
          "assert graded['reasons']['initial_rate_regime'] == 'consumed_recorded_for_the_sheet'\n"
          "assert graded['reasons']['absorbance_range'] == 'absorbance_recorded_for_the_sheet'\n"
          "assert graded['native']['consumed_percent'] == 40.0 and graded['native']['absorbance_max'] == "
          '2.0\n'
          "assert graded['native']['concentration_count'] == 3 and "
          "graded['native']['concentration_high_over_km'] == 10.0\n"
          '# a stated no is conflicting at once; either blank supports; an unstated conversion constant is '
          'unknown, never conflicting\n'
          "assert graded['criteria']['replicates']['status'] == 'conflicting'\n"
          "assert graded['criteria']['spontaneous_reaction_control'] == {'status': 'supported', "
          "'support_refs': ['span_7']}\n"
          "assert graded['criteria']['extinction_coefficient_stated'] == {'status': 'unknown', "
          "'support_refs': []}",
 'runs': 'python',
 'leads_to': (('literature/lessons/literature_populated_grader/literature_populated_grader/the_judge_of_a_kind_makes_researched_values_gradual.py',
               'why every judged number is a researched value made gradual and the questions asked of each '
               'one, which this lesson applies and does not repeat'),
              ('literature/lessons/literature_populated_grader/literature_populated_grader/a_grader_for_each_kind_records_facts_and_judges_no_number.py',
               'the split every grader of these kinds follows: facts decided from what the text says, '
               'numbers recorded for the sheet'),
              ('literature/lessons/experimental_activity_evidence_literature_assay_grading/grade_assay/a_converter_puts_one_kind_onto_the_common_sheet_of_its_class.py',
               'the combining rule, quote support, variance and null reasons every converter of these kinds '
               'shares'),
              ('literature/lessons/literature_row_contract/weight_unknown/how_much_an_unstated_check_counts_is_set_per_kind.py',
               'how the unknown weights of each readout, given here, are read and why they are set per kind'),
              ('literature/lessons/literature_resolution/criterion_resolution/one_verdict_read_as_weight_for_the_score_and_as_resolution_for_credit.py',
               'how the verdicts and degrees these converters give become weight in the score and resolution '
               'for credit'),
              ('literature/lessons/literature_leaf_extraction/answer_schema/the_form_a_model_fills_for_a_kind_is_that_kinds_grader_input.py',
               "how each kind's form is derived field by field from its record"),
              ('literature/lessons/literature_leaf_extraction/keep_leaf_record/every_stated_value_is_quoted_and_the_quote_is_found_once_by_code.py',
               'the quote check every stated field of these forms goes through'),
              ('literature/lessons/literature_spr_record/fact/the_experiments_stated_result_as_a_yes_or_no_fact.py',
               'the stated-result fact that carries the direction when no rate is stated'),
              ('literature/lessons/literature_direction/direction_and_ratio/a_measured_result_supports_by_where_its_best_determined_quantity_sits_on_its_own_scale_and_only_a_stated_non_detection_opposes.py',
               'where the stated rate is placed on its scale: the ends of kcat/Km, kcat and the fold, and '
               "the specific activity's ends worked out from the molar mass this converter passes up"),
              ('literature/lessons/literature_coupled_enzyme_converter/convert_coupled_enzyme/a_rate_read_through_a_second_reaction_is_the_enzymes_only_if_that_reaction_kept_up.py',
               'the same rate read through a coupling reaction, where the conversion that can fail is a '
               'second enzyme keeping up'),
              ('literature/lessons/literature_page_update/page_update/from_finalized_graders_to_scores_in_one_awaited_call.py',
               "where each kind's grader and converter are reached through one table keyed by the kind, so a "
               'new kind is scored once it adds its grader, its converter and their two entries'))}
