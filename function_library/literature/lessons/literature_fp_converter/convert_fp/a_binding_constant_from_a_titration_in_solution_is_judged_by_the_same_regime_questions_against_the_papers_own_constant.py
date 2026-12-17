LESSON = {'topic': 'A binding constant read off a titration in solution: every method is asked the same questions of '
          "regime, each judged against the paper's own constant, the effect is a KD or a Ki and never a "
          'half-maximal concentration, and what a method adds is the one way its own signal can stop '
          'reporting the fraction bound',
 'use_when': 'judging how far a constant read off a titration curve can be trusted when several different '
             "methods report it (a labelled tracer, a ratio of two labels, a protein's own fluorescence, a "
             'diffusion time, an amplified bead signal, a heat), so that they share one set of questions '
             'about the regime of the measurement and differ only in the check of their own readout; '
             'building the criteria, grader, record and judge of a new solution method by adjusting the '
             'nearest one; deciding whether a partner held fixed, a series, an incubation or two constants '
             'were good enough for the number',
 'files': ('task.py', 'credit.py'),
 'seen_in': (('literature/literature_fp_converter.py',
              "the plainest member: convert_fp, JUDGES and the docstring's account of each researched value; "
              '_judge_tracer (depletion as a log fold, supported at once with a tight-binding fit), '
              '_judge_series (occupancy ends, count from 3 to 8, a competitor series on the IC50), '
              '_judge_incubation (kon 1e7 to 1e5 with a 5-minute proportional floor); particular: '
              "_judge_window (linear in 1 / window, beside the paper's own noise) and _judge_intensity (a "
              'fold error with its direction)'),
             ('literature/literature_fp_grader.py',
              'the constant is the KD else the Ki; the series is read against the IC50 when it is the '
              "competitor's; an anisotropy end is brought to polarization by P = 3r / (2 + r) before the "
              "window; numbers decide the tracer question before the paper's statement"),
             ('literature/literature_fp_criteria.py',
              'eleven questions onto five sheet criteria; the closing paragraph says what a solution method '
              "leaves out of the surface methods' questions"),
             ('literature/literature_fp_record.py',
              "a tracer concentration and the facts 'tracer at or below the KD' and 'tight binding "
              "considered'; kd, ki and ic50 apart; assay_format and series_kind; noise in mP only; the "
              'intensity change with its direction; no protein or tracer concentration of the competition '
              "plate, which would serve only to recompute a Ki from an IC50, and the sheet takes the paper's "
              'own Ki'),
             ('literature/literature_fp_extraction.py',
              'MEANING keeps a half-maximal concentration, the IC50 and the Ki apart from the KD; the '
              'direction of the intensity change only when the quote says rose or fell'),
             ('literature/literature_fret_converter.py',
              "the same questions; particular: _series_midpoint (the curve's own midpoint by what the series "
              'was titrated in), _judge_labelled (with a tight-binding fit, the information lost as the '
              'rounding 1 / sqrt(r)), _judge_incubation (a stated koff first, else 15 minutes at 2 nM, kon '
              "1e6 to 1e5, no floor), _judge_window (the fold of the emission ratio beside a stated Z') and "
              "_judge_gating (delay and window against the donor's lifetime)"),
             ('literature/literature_fret_grader.py',
              'the constant is the KD, Ki, EC50, IC50 in that order; the limiting labelled partner is the '
              'smaller of donor and acceptor; a time-resolved read with a nanosecond donor conflicts here; '
              'the incubation is handed over with the koff when stated; a stated crosstalk correction '
              'decides before the donor-only and acceptor-only controls; labelling stated to alter binding '
              'conflicts, stated not to supports, else direct labelling supports and indirect labelling is '
              'unknown'),
             ('literature/literature_fret_criteria.py',
              'thirteen questions: crosstalk controls, ratiometric readout, labelling scheme and time gating '
              'are what the ratio of two labels adds'),
             ('literature/literature_fret_record.py',
              "ratio ends without a unit, a Z', donor and acceptor concentrations, a koff, delay, "
              'integration window, lanthanide and pair; series_format apart from assay_format'),
             ('literature/literature_fret_extraction.py',
              'MEANING: the lanthanide only when the passage names the metal; a FRET read within one '
              'molecule states nothing about two partners binding; a residence time is not a koff'),
             ('literature/literature_mst_converter.py',
              'the same questions; particular: _midpoint (KD + [detected] / 2 under a tight-binding fit, the '
              'stated EC50 for a Ki), the count full at 10, the lowest end judged only when it differs from '
              'the highest, _judge_incubation (10 minutes at 10 nM, kon 1e6 to 1e5, no floor), _judge_signal '
              "(the paper's signal-to-noise, else the change over its stated noise, else the change in per "
              'mille) and _judge_fhot'),
             ('literature/literature_mst_grader.py',
              'the constant is the KD, Ki, EC50; only a KD or Ki is handed over as the scale of the '
              'incubation; a plain choice holds no quote, so a decision on one borrows the quote of a stated '
              'constant; the initial fluorescence is supported when stated consistent and conflicting when '
              'stated changed or when the check is stated not made'),
             ('literature/literature_mst_criteria.py',
              'thirteen questions: initial fluorescence, fluorescence level, aggregation or adsorption and '
              'the F-hot window are what thermophoresis adds'),
             ('literature/literature_mst_record.py',
              "the detected partner's concentration; the Fnorm change, its noise and the signal-to-noise as "
              'three fields; F-hot time, readout, label and capillary type (the last for the reviewer)'),
             ('literature/literature_mst_extraction.py',
              'MEANING: a signal-to-noise is not the Fnorm change; a check of the initial fluorescence is a '
              'different fact from its result'),
             ('literature/literature_trp_converter.py',
              'the same questions without a competition; particular: _binding_constant (no KD from a '
              'Stern-Volmer fit), _midpoint (KD + protein / 2 under a tight-binding fit), the count from 2 '
              '(3 for Hill) to 8, _judge_incubation (kon 1e8 to 1e5, a 2-minute floor), _judge_excitation (a '
              'floor of 0.58, never conflicting), _judge_absorbance and _judge_dilution (an artefact also '
              "judged as the share of the paper's own quench)"),
             ('literature/literature_trp_grader.py',
              'the constant is the KD only; for the inner filter and the dilution a stated correction '
              "settles it, else a stated number, and only then a stated 'not corrected'; a Stern-Volmer fit "
              'model conflicts; the specificity control is supported by any one of a non-binding protein, a '
              'free tryptophan control or a signal traced to the site'),
             ('literature/literature_trp_criteria.py',
              'fifteen questions, each named by the failure it catches: the change size, excitation, inner '
              'filter, dilution, blank, ligand fluorescence, photobleaching, quenching mechanism'),
             ('literature/literature_trp_record.py',
              'the protein concentration; ksv in M^-1 apart from the KD; the change as a positive size with '
              "its direction; ligand absorbance and volume added; a range's ends in the lowest and highest "
              'concentration'),
             ('literature/literature_trp_extraction.py',
              'MEANING: a Stern-Volmer, quenching or half-maximal constant is not the KD; the fit model only '
              'as named in words, and an equation with total concentrations does not state tight binding'),
             ('literature/literature_fcs_converter.py',
              'the same questions without a competition; particular: _judge_labelled_over_kd (the '
              'information ramp under a tight-binding fit, as fret), _judge_concentration_series (a count of '
              'sqrt(n / 8), the top end on the saturation scale), _judge_equilibrium (k_obs = 2 kon KD, kon '
              '1e8 to 1e5, a 5-minute floor), _judge_diffusion_change, _judge_mass_consistency, '
              '_judge_particle_number, _judge_acquisition (limits made relative to the scatter, volume and '
              'brightness the paper states)'),
             ('literature/literature_fcs_grader.py',
              'the constant is the KD only; the particle number worked out from concentration and detection '
              'volume and marked derived; the readout choice makes cross-talk and diffusion questions '
              'not_applicable'),
             ('literature/literature_fcs_criteria.py',
              'twenty-one questions: volume calibration, triplet, brightness change, aggregates, labelled '
              'range, diffusion change, mass consistency, acquisition are what a diffusion readout adds'),
             ('literature/literature_fcs_record.py',
              'diffusion times and coefficients per species, the scatter of the free time, brightness per '
              'molecule, detection volume, particle number, mass ratio; the readout as a plain choice; point '
              'and fact check the support word and raise on any other, and refuse a support on an unknown '
              "fact (alpha's record does the same, the other members' do not check)"),
             ('literature/literature_fcs_extraction.py',
              'MEANING: a detection volume is never worked out from a beam waist, a mass ratio never from '
              'two masses; one acquisition is not a total over repeats'),
             ('literature/literature_alpha_converter.py',
              'the same questions; particular: the count from 4 to 8 for a four-parameter curve, '
              '_judge_partner_depletion with no tight-binding branch, _judge_equilibrium (30 minutes at 1 '
              'nM, kon 1e6 to 1e5, no floor), _judge_signal_window on the log of signal over background, '
              '_judge_z_prime'),
             ('literature/literature_alpha_grader.py',
              'the constant is the KD, Ki, EC50, IC50 and sets the scale of series, partner and time even '
              'when it is a half-maximal one; the stated fact on the partner decides before the number; the '
              'larger partner over the constant; nothing for a cross-titration; the time is before plus '
              'after the beads'),
             ('literature/literature_alpha_criteria.py',
              'fifteen questions: counter-screen, capture, avidity, light protection, hook effect and the '
              "reader's linear range are what an amplified bead signal adds"),
             ('literature/literature_alpha_record.py',
              'four constants apart; two partner concentrations only as the constant one used; two '
              'incubation steps; titration design; bead coatings for the reviewer; the wells of one plate '
              '(technical_replicate_count) apart from the independent experiments (replicate_count)'),
             ('literature/literature_alpha_extraction.py',
              "MEANING: a signal-to-background or Z' only as reported, never calculated; a format left "
              'unavailable when the passage describes both without saying which gave the constant'),
             ('literature/literature_itc_converter.py',
              'the counterpart with no incubation: _judge_c_value (the fixed partner over the KD as a log '
              'window whose low end moves with the final ligand excess), _judge_injections (the count), '
              '_judge_n_over_expected and _judge_stoichiometry, _judge_free_energies (the two free energies '
              'of one fit), _judge_temperature; members are dropped after judging because judges can return '
              'not_applicable; a supported n over the expected n turns unknown when a concentration or '
              'active-fraction fact is unknown, so a good ratio does not stand on undetermined '
              'concentrations'),
             ('literature/literature_itc_grader.py',
              'c = n [cell] / KD from the fitted n, the final total ligand over the KD, n over the expected '
              'n and the free-energy gap, each worked out by exact arithmetic and handed over; the fit model '
              'is supported only with residuals reported, a one-set-of-sites model needing sites stated not '
              'heterogeneous (stated heterogeneous conflicts); the free-energy check is not applicable when '
              'no entropy is given'),
             ('literature/literature_itc_criteria.py',
              'ten questions onto six sheet criteria; the declaration whose form every member shares'),
             ('literature/literature_itc_record.py',
              'fitted n, expected n and the final molar ratio as three quantities; the titration mode; facts '
              'with buffer matching on its own list'),
             ('literature/literature_itc_extraction.py',
              'signed enthalpy and entropy, a temperature above absolute zero, whole-number counts; the '
              'expected n only when the passage says it was expected before the experiment'),
             ('literature/literature_row_contract.py',
              "each member's unknown weight, evidence magnitude and strength anchors, each with its reason"),
             ('literature/literature_leaf_extraction.py',
              'the instruction text of each member (FP_INSTRUCTIONS and the others)')),
 'says': 'Seven methods read a binding constant off a titration in solution: fluorescence polarization (fp), '
         'FRET (fret), microscale thermophoresis (mst), intrinsic tryptophan fluorescence (trp), '
         'fluorescence correlation spectroscopy (fcs), bead proximity (alpha) and isothermal titration '
         'calorimetry (itc). Each is asked the same questions of regime, and each question is judged against '
         "the paper's own constant, never against a fixed concentration or time: is the partner held fixed "
         'low enough against the KD (judged by the fold error its depletion puts into the apparent '
         "constant); does the series reach both ends of the curve and leave points over the fit's free "
         'parameters (judged by the share of sites its two ends occupy); was the incubation long enough '
         "(judged as a first-order approach to equilibrium at the paper's constant, across the plausible "
         'association rates); and, where a paper gives both, do a direct KD and a competition Ki agree '
         '(judged by their fold gap). The effect carried to the binding sheet is the KD, or in fp, fret, mst '
         'and alpha the Ki when there is no KD; an EC50 or IC50 alone is never the effect, because a '
         'half-maximal concentration depends on the concentrations of the partners (and of the competing '
         'pair) and is no binding constant: the effect then stays empty with that reason and the '
         "experiment's stated yes/no result stands. What each method adds is the one way its own signal can "
         'stop reporting the fraction bound, judged by the error that failure causes in the constant.\n'
         'Where this stands. A claim of binding is often backed by constants from several of these methods. '
         "With one set of regime questions, every method's verdicts land on the same sheet criteria "
         '(binding_regime, binding_controls, binding_parameter_definition, calibration_applicability, '
         'sampling_basis; itc also binding_species, from its active fraction) and can be set against each '
         "other, while each keeps only the readout check it needs. Every member's criteria file but itc's "
         "says what it leaves out of a surface method's questions and why: no surface or regeneration, no "
         'mass transport, no sensorgram baseline, and no rate constants, since a titration at equilibrium '
         "has none; the readout's own signal check is its counterpart of the surface method's "
         'maximum-response check (in itc that place is taken by the stoichiometry). In every member the '
         'titrant is the analyte dependence key and the partner held fixed the other (in itc the syringe and '
         'the cell), with no surface key. To add a solution method, start from the member whose readout is '
         'nearest and change the readout questions and the settings named below.\n'
         'The constant the regime is read against. The grader takes it in a fixed order: fp the KD, else the '
         'Ki; mst the KD, Ki, EC50; fret and alpha the KD, Ki, EC50, IC50; trp and fcs the KD only. trp '
         'keeps a Stern-Volmer constant, a quenching efficiency, in its own field in M^-1; a KD whose curve '
         'was fitted with the Stern-Volmer equation still sets the scale of the series and the protein in '
         'the grader, but the converter neither carries it as the effect nor scales the incubation on it. '
         'The fixed partner is read against the KD only in every member but alpha, because a Ki is not that '
         "partner's KD; alpha reads its partner against whichever constant the grader took, a Ki, EC50 or "
         'IC50 included.\n'
         'The partner held fixed (the tracer in fp, the smaller of donor and acceptor in fret, the detected '
         'partner in mst, the protein in trp, the labelled partner in fcs, the larger of the two '
         'bead-captured partners in alpha). Above the KD it depletes the titrant: half of it is bound at the '
         'midpoint, so a 1:1 fit overstates the KD by b = 1 + r / 2, r being the partner over the KD. The '
         'degree is linear in log b between r = 1 (b = 1.5, full) and r = 10 (b = 6, conflicting): r = 2 '
         'gives 0.79 and r = 4 gives 0.50, where a ramp linear in r would make the first doubling almost '
         'free. A quadratic fit, or tight binding stated as considered, removes the bias, and here the '
         'members differ: fp, mst and trp then support at once; fret and fcs still charge for the '
         "information lost, since the curve's rounding at equivalence is 1 / sqrt(r) of the full signal: "
         'full up to r = 10 (a rounding of 0.32, about three times the noise of a fraction bound read by '
         'that readout), then falling with the rounding to conflicting at r = 100 (0.1, that noise itself, '
         'where even a quadratic fit gives only an upper bound of the KD); r = 20 gives 0.57. alpha has no '
         'tight-binding branch, and a cross-titration holds no partner fixed, so nothing is recorded. Which '
         'settles it first differs too: in fp, fret, mst, trp and fcs the two numbers decide when both are '
         "stated, and the paper's statement (at or below the KD supported; above it supported only with a "
         'tight-binding analysis, otherwise conflicting) only when one is missing; in alpha the stated fact '
         'decides first and the number only when the paper is silent. itc turns the same quantity into a '
         'window: c = n [cell] / KD, from the fitted n, is judged on log10(c), full from 1 to 1000 and none '
         'at 0.1 and at 10000, because below c = 1 the isotherm is too flat to fix the KD apart from n and '
         'the enthalpy and above 1000 it is a step that gives only a limit; c = 0.32 and c = 3200 both give '
         '0.5. When the final molar ratio is stated, the low zero end slides smoothly from c = 0.1 down to '
         '0.01 as the final total ligand over the KD rises from 1 to 10 (on log10), because a low-c '
         'titration taken to a large excess still defines its plateau.\n'
         'The series. The grader records the count and the lowest and highest concentration over the '
         'constant; the sheet takes the weakest of three degrees. The ends are judged on the share of sites '
         'occupied, x / (1 + x), with x the concentration over the centre of the curve: the lowest full at '
         '0.2 times (a sixth occupied, the baseline defined) and conflicting at 1; the highest full at 10 '
         'times (about 90 percent of a plateau that is known only by reaching it) and conflicting at 1; a '
         'top at 5.5 times scores 0.85 where a ramp in x would give 0.5. The count only lowers the degree '
         "and never conflicts: linear in the residual degrees of freedom from the fit's free parameters to "
         'the full count, fp 3 to 8, fret 3 to 8 (4 for a Hill fit), mst 3 to 10 (each concentration is its '
         'own capillary; the usual series is 16 two-fold dilutions), trp 2 to 8 (3 for Hill: the '
         'free-protein fluorescence is the measured start of the titration, so a 1:1 curve fits only the KD '
         'and the change at saturation), alpha 4 to 8 (a four-parameter curve, kept for every model). fcs '
         'takes sqrt(count / 8) instead, because with the free diffusion time fixed each point is its own '
         'estimate of the fraction bound, and judges its top on the saturation scale, top / (top + KD) full '
         'at 80 percent and none at 20, so a plateau is judged by one scale and not two. itc counts '
         'injections: the square root of the share of the way from 3 (n, KD and enthalpy fitted) to 15, so '
         '12 give 0.87; a single-injection or continuous titration makes it not applicable. The span needs '
         'the list of concentrations and the constant (trp also takes the stated ends of a range); a count '
         'alone leaves it unknown.\n'
         'The centre the ends are read against is the main adjustment of the series. alpha and fcs read the '
         'reported constant. fp reads a competitor series against the IC50 when one is given, since a '
         "competition curve is centred on its IC50 and not on the Ki. fret rescales to the curve's own "
         'midpoint by what the series was titrated in (series_format; when unstated, a competition format or '
         'a Ki means a competitor series): a competitor series takes the IC50, else the Ki, a direct one the '
         'KD, else the EC50. mst takes KD + [detected] / 2 for a KD fitted with tight binding handled (half '
         'the partner is bound by titrant no longer free) and the stated EC50 for a Ki, which lies below the '
         'middle of its curve; trp takes KD + protein / 2 with tight binding handled. The quotes of whatever '
         "set the centre join the verdict's. mst and trp judge the lowest end only when it differs from the "
         'highest: one concentration is a short series, judged by the count, not a badly placed one.\n'
         'The incubation. A stated equilibrium, or its stated absence, decides first in the grader; only a '
         'silent paper has its time recorded, because an incubation time alone does not say the complex had '
         "equilibrated. The sheet then scales the time by the paper's constant: about five half-lives of the "
         'slowest approach are needed, and the off rate is kon times the constant, so the time needed falls '
         'as 1 / constant. The association rate is not stated and spans decades, so there are two times: '
         'T_FAST at the fastest plausible kon, at or below which the incubation conflicts (not even the '
         "fastest binder has equilibrated, so only the paper's own numbers trigger it), and T_SLOW at the "
         'slowest, from which it is full; between them the degree is log(t / T_FAST) / log(T_SLOW / T_FAST), '
         'the share of the plausible rates the time covers. With no constant there is no scale and the '
         'verdict is unknown, however short the time. A fixed time would condemn a micromolar binder that '
         'equilibrates in seconds and pass a picomolar binder that needs hours. The members set the scale '
         'for their partners and handling:\n'
         '- fp: koff = kon x KD with kon from 1e7 (labelled peptides, small ligands and proteins) to 1e5 per '
         'M per s, so T_SLOW is 100 T_FAST; and a floor t / 5 minutes for mixing, settling of the plate and '
         'reading, proportional and never conflicting alone; the weaker of the two counts;\n'
         '- trp: the same formula with kon from 1e8 (its ligands are mostly small, a decade more lenient) to '
         '1e5, three decades, and a floor t / 2 minutes for mixing and thermal equilibration of a cuvette;\n'
         '- fcs: the approach with the titrant at the KD, k_obs = 2 kon KD, kon from 1e8 (the diffusion '
         'limit) to 1e5, with a 5-minute floor;\n'
         '- fret and alpha: a reference of five half-lives of 2 kon KD at kon 1e6, 15 minutes at 2 nM (fret) '
         'and 30 minutes at 1 nM (alpha, the usual incubation before the beads), the same scale; slow end '
         "1e5, so T_SLOW is ten times T_FAST; no floor, the reference being the scale's point and not a "
         'mixing time;\n'
         '- mst: 10 minutes at 10 nM (five half-lives of an off rate of 0.01 per second are about 6 minutes, '
         'with a margin), kon 1e6 to 1e5, no floor;\n'
         '- fret alone reads a stated koff first: the degree is the fraction of the approach reached, 1 - '
         '2^(-t koff / ln 2), conflicting at one half-life and full at five, which is conservative since the '
         'approach is never slower than koff;\n'
         '- alpha counts the time together as the incubation before the beads plus the step after them when '
         'stated; the step after the beads alone records nothing;\n'
         "- the scale's constant: mst hands over only a KD or Ki (an EC50 gives no association scale); fret "
         'and alpha scale on whichever constant the grader took, an EC50 or IC50 included; fp on the KD or '
         'Ki; trp and fcs on the KD;\n'
         '- itc has no incubation question.\n'
         'For a KD of 20 nM read after 10 minutes this gives mst 0.30, fp 0.77, fret and alpha 0.82, trp '
         "0.85, fcs 0.95: the same question with a strictness set for each method's partners and handling. A "
         'floor belongs only where a handling step has a time of its own.\n'
         'Two constants. Where a method can give a direct KD and a competition Ki (fp, fret, mst, alpha), '
         'their fold gap, larger over smaller, is judged on its log, full up to 3 and conflicting at 10: '
         "looser than for two direct estimates because a Ki carries the error of the fixed partner's KD "
         'through its correction, absolute because a gap of an order of magnitude means two different '
         'quantities, which the within-method spreads do not describe. It is not applicable only when one '
         'estimate is missing and the paper states that one method was used; otherwise a missing estimate is '
         "unknown. trp and fcs ask no competition. itc's consistency question is the two free energies of "
         'one fit, RT ln KD against dH - T dS: the gap in kJ/mol, full to 2 (rounding and averaging), none '
         'at 10 (about a 60-fold KD error at room temperature), and not applicable when the enthalpy is '
         'stated as corrected for buffer ionization, since it is then another quantity: a stated condition '
         'that changes what a quantity is makes the question not applicable rather than lenient.\n'
         "The fit model is the paper's words, decided by the grader: a competitive-binding model for a "
         'direct titration, or a 1:1 or Hill model for a competition, conflicts in fp, fret and mst (alpha: '
         'a one-site, quadratic or bell-shaped model for a competition; a four-parameter logistic fits '
         'both). A model, like any plain choice, has no quote of its own, so it is supported on the quoted '
         'spans of the constants it produced. mst, fcs and alpha carry that through: their graders refuse a '
         'supported or conflicting verdict built without a reference, so a model stated with no constant is '
         'unknown, and mst leaves label-free detection or a temperature-jump readout alone unknown for the '
         'same reason; fp and fret give the clash of model and format as conflicting with no reference, and '
         'support a stated model even when no constant is there to cite. trp supports any named model and '
         'conflicts on Stern-Volmer; fcs adds a question on the model of the correlation curves (a '
         'two-component fit is supported only with the free time stated fixed). Replicates follow the shared '
         'rule in every member, three independent titrations (in alpha independent experiments, the wells of '
         "one plate counted apart and never as replicates), a stated 'not independent' conflicting.\n"
         'What each readout adds, each judged by what its failure does to the constant:\n'
         '- fp, a polarization window: the span between free and bound tracer (an anisotropy end converted '
         'by P = 3r / (2 + r)) is linear in 1 / window, full at 70 mP and conflicting at 20, because each '
         "fraction-bound point carries the reader's fixed noise over the window (45 mP gives 0.78, 25 mP "
         "0.28); with the paper's own noise in mP it is also judged as window over noise, full at 12 (a Z' "
         'of 0.5 for equal noise) and conflicting at 3 (the limit of detection), the weaker counting; a '
         "noise given as an anisotropy is not converted and stays unavailable. A change of the tracer's "
         'intensity on binding shifts the apparent KD by its factor: with the direction stated, a rise of p '
         'percent is 1 + p / 100 and a fall 1 / (1 - p / 100), linear in the log between 1.3 and 2, so a 60 '
         'percent fall conflicts; with no direction, linear in percent from 30 to 100. That is why the '
         'direction is a field.\n'
         '- fret, a ratio of two labels: the fold of the emission ratio, full at 2 and conflicting at 1 (the '
         "error of a fraction bound is the ratio's scatter over fold - 1), with a stated Z' judged beside "
         'it, full at 0.5 and conflicting at 0; donor leakage and direct acceptor excitation as controls or '
         'a stated correction; a time-resolved read is asked only when used: with a nanosecond donor it '
         'conflicts in the grader, its delay is full at 50 microseconds and conflicting at 5, its window '
         "gives (w / 100 microseconds)^0.5 and never conflicts, scaled first to the donor's lifetime "
         '(terbium 2000, europium 600, reference 1000).\n'
         "- mst, a normalized-fluorescence change: the paper's signal-to-noise, full at 5 and conflicting at "
         '1; else the change over its stated noise on that scale; only else the change itself in per mille, '
         '5 to 1, a proxy assuming about 1 per mille of capillary noise. The F-hot time is full at 1 s and '
         'conflicting at 0, not applicable for an initial-fluorescence readout; an initial fluorescence that '
         'changes with the titrant conflicts.\n'
         "- trp, the protein's own fluorescence: the change is full at 5 percent and conflicting at 1 "
         '(absolute, since papers rarely state their scatter); the excitation falls from 1 at 295 nm to a '
         'floor of 0.58 at 280 nm and below and never conflicts, because exciting tyrosine dilutes the '
         "attribution and is no evidence against binding (0.58 is tryptophan's share of 280 nm light in an "
         'average protein); the inner filter (absorbance 0.05 to 0.3) and the dilution (5 to 50 percent of '
         'volume added) are each judged absolutely and, beside a stated quench of stated size, as the share '
         'of it the artefact alone would produce (full at 0.2, conflicting at 1), the weaker counting. In '
         "the grader a stated correction settles them, else a stated number, and only else a stated 'not "
         "corrected'.\n"
         '- fcs, a diffusion change: the ratio of bound to free diffusion time is full at 1.3 and '
         "conflicting at 1, the full end raised (never lowered) by the paper's stated scatter of the free "
         'time, 1 + 0.3 x max(scatter, 0.1) / 0.1; the ratio against the cube root of the mass ratio, 1.5 to '
         '3 on the log; the largest fraction bound, 80 to 20 percent; the labelled partner as 0.1 to 10 '
         'molecules in the volume (0.01 and 100 conflicting, on the log), the stated particle number, else '
         'one worked out from the concentration and the stated detection volume and marked derived, else the '
         'concentration as 0.3 to 30 nM for half a femtolitre; with a brightness, the count rate full to 1 '
         'MHz and conflicting at 10; the acquisition as sqrt(total / needed), the needed 60 s scaled by the '
         'stated diffusion time and brightness. A limit made relative to what the paper states moves only in '
         "the direction its reason allows. At or past full, fcs's labelled range, tight-binding branch, "
         'incubation, acquisition and replicates give supported with no degree, and its other ramps a degree '
         'of 1; a short acquisition with no repeat count stated stays unknown, since the repeats may be '
         'unreported.\n'
         '- alpha, an amplified bead signal: signal over background on its log, full at 10 and conflicting '
         "at 1 (a window is a fold), and Z' 0.5 to 0; the hook effect is left to the stated fact, because "
         "the beads' capacity is specific to lot and coating and no general value exists; the constant is an "
         'apparent one of bead-presented complexes.\n'
         '- itc, a heat: n against the expected n, full from 0.7 to 1.3 and none at 0.3 and 2.0, asymmetric '
         'because a low n is a cell-side error a free n absorbs while a high n biases the KD; with no '
         'expected n, n from 0.4 (conflicting at 0.2) and its distance from a multiple of one half (never '
         'conflicting: an n of 0.75 is often a 75 percent active protein); a temperature from 5 to 50 C (2 '
         'and 80 conflicting), read with its control; because judges can return not_applicable, convert_itc '
         'drops members after judging.\n'
         'The record and the form keep the same things in every member: one titration, or replicates '
         'reported as one result; each constant in its own field with its own spread; the titrant, the fixed '
         'partner and the dataset as references no passage states. Every member but itc (which has no '
         "fixed-partner facts, series or incubation) also keeps the fixed partner's concentration as a "
         "quantity beside the fact 'at or below the KD' and, in all but alpha, 'tight binding considered'; "
         'the series as a list, never a range or a count with a top value (mst, trp, fcs and alpha keep a '
         'stated number of points apart, and trp the ends of a range); and an incubation time apart from the '
         "fact of equilibrium. The form's descriptions keep the same look-alikes apart: a half-maximal "
         'concentration is the KD only if the passage reports it as the KD; an incubation time alone does '
         'not state equilibrium; a passage that merely reports one constant does not say that one method was '
         'used. The later forms add two: a confidence interval given as two limits is not a half-width '
         '(fret, mst, trp, fcs, alpha; not fp or itc), and a fit model or tight binding is never worked out '
         "from the form of an equation (trp, fcs, alpha). itc's form alone lets the enthalpy and entropy "
         'take any sign and holds the temperature only above absolute zero.\n'
         'When a designer wants which adjustment: read a series against the centre the fit implies whenever '
         "the reported constant is not that centre (a competitor's IC50 or EC50, KD + fixed / 2 under a "
         'tight-binding fit); keep charging for lost information under a tight-binding fit where the noise '
         'of a fraction bound for the readout is known, which sets the far end; set the association rates by '
         'the partners (small ligands up to the diffusion limit, peptides and proteins lower) and add a '
         'floor only for a handling step that takes time of its own; read a stated koff when the form asks '
         'for one; drop a fit parameter when the baseline is measured and not fitted, and take a square root '
         'of the count when each point is its own estimate; when the fixed partner over the KD decides '
         'whether the curve has a shape at all, as c does, judge it as a window on its log; make a limit '
         "relative to the paper's own noise, scatter, volume or brightness where the paper states them, and "
         'keep the researched end for papers that do not.\n'
         "Each member's other settings sit in the row contract and trade how much its evidence counts "
         "against the others': an unstated check counts fp 0.80 (0.75 for controls and regime), fret 0.75 "
         '(0.70 controls and parameter definition, 0.85 calibration), mst 0.75 (0.70 controls), trp 0.70 '
         '(0.60 controls), fcs 0.80 (0.75 calibration), alpha 0.65 (0.60 controls and regime), itc 0.90 '
         '(0.85 regime), lower for a relative readout whose unstated control can turn background into false '
         'binding; a stated binding with no constant counts itc 1.5, fp and mst 1.2, fret, trp and fcs 1.0, '
         'alpha 0.8; a constant is graded on the log from 100 uM to 1 nM (fp, fret, fcs), 1 mM to 1 nM '
         '(mst), 100 uM to 10 nM (trp, itc), 10 uM to 1 nM (alpha).\n'
         'Fixed numbers. Every limit, rate, floor, count and weight above is a named setting inside scoring '
         'code, marked for expert review with its reason beside it; each trades how strictly a method is '
         'graded, and no choice of an Episode turns on any of them. The unit factors, P = 3r / (2 + r), the '
         'gas constant, 0.6022 molecules per femtolitre per nanomolar, the cube-root law and the rounding '
         'exponent of a tight-binding curve are definitions and decide nothing. The graders hold only those; '
         'every judging value is in the converters.',
 'shows': 'from function_library.literature.literature_fp_grader import grade_fp\n'
          'from function_library.literature.literature_fp_record import CHOICES, FACTS, PREPARATION_KEYS, '
          'QUANTITIES, UNITS, fact, point, unavailable\n'
          '\n'
          '# A direct titration: KD 40 nM, tracer 10 nM, eight concentrations from 1 nM to 3 uM, read after '
          '2 minutes, three independent titrations.\n'
          "record = {'version': 'v', 'experiment_type': 'fp', 'experiment_ref': 'e1', 'source_ref': 's1', "
          "'assertion_ref': 'a1',\n"
          "          'preparations': dict.fromkeys(PREPARATION_KEYS),\n"
          "          'quantities': {n: unavailable(UNITS[n][0], n, 'not_stated_in_passage') for n in "
          'QUANTITIES},\n'
          "          'concentration_series': point([1, 3, 10, 30, 100, 300, 1000, 3000], 'nM', "
          "'concentration_series', ['span_series']),\n"
          "          'assay_format': 'direct_titration', 'spread_kind': None, 'fit_model': '1:1', "
          "'plate_type': None,\n"
          "          'intensity_change_direction': None, 'series_kind': None, 'choice_support': "
          'dict.fromkeys(CHOICES),\n'
          "          'facts': {n: fact('unknown') for n in FACTS}, 'spans': {}}\n"
          "q = record['quantities']\n"
          "q['kd'] = point(40, 'nM', 'kd', ['span_kd'])\n"
          "q['tracer_concentration'] = point(10, 'nM', 'tracer_concentration', ['span_t'])\n"
          "q['incubation_time'] = point(2, 'min', 'incubation_time', ['span_time'])\n"
          "q['replicate_count'] = point(3, 'count', 'replicate_count', ['span_n'])\n"
          "record['facts']['independent_titrations'] = fact('yes', ['span_i'])\n"
          'graded = grade_fp(record)\n'
          "native = graded['native']\n"
          "# every regime number is worked out against the paper's own constant and handed to the sheet "
          'unjudged\n'
          "assert native['constant_name'] == 'kd' and abs(native['tracer_over_kd'] - 0.25) < 1e-12 and "
          "native['tight_binding_handled'] is False\n"
          "assert abs(native['concentration_low_over_constant'] - 1 / 40) < 1e-12 and "
          "abs(native['concentration_high_over_constant'] - 75) < 1e-12\n"
          "assert native['incubation_min'] == 2 and native['series_reference'] == 'kd'\n"
          "assert graded['reasons']['tracer_concentration'] == 'tracer_over_kd_recorded_for_the_sheet'\n"
          "assert graded['reasons']['equilibrium'] == 'incubation_recorded_for_the_sheet'\n"
          "assert all(graded['criteria'][c]['status'] == 'unknown' for c in ('tracer_concentration', "
          "'concentration_series', 'equilibrium'))\n"
          "# the paper's own statement of equilibrium decides before any time is recorded\n"
          "record['facts']['equilibrium_reached'] = fact('yes', ['span_eq'])\n"
          "assert grade_fp(record)['criteria']['equilibrium'] == {'status': 'supported', 'support_refs': "
          "['span_eq']}",
 'runs': 'python',
 'leads_to': (('literature/lessons/literature_populated_grader/literature_populated_grader/the_judge_of_a_kind_makes_researched_values_gradual.py',
               'why each researched value is a ramp, the questions asked of each, the replicate rule and why '
               'a short count never conflicts'),
              ('literature/lessons/experimental_activity_evidence_literature_assay_grading/grade_assay/a_converter_puts_one_kind_onto_the_common_sheet_of_its_class.py',
               "what every member's converter does the same way: combining members into a sheet criterion, "
               'the effect and its variance, the empty roles, the stated result when no constant is given'),
              ('literature/lessons/literature_spr_converter/convert_spr/a_constant_read_from_a_sensor_surface_is_judged_by_its_series_its_own_numbers_and_the_noise_and_mass_the_paper_states.py',
               'the surface method whose questions these members leave out (surface, mass transport, rate '
               'constants), and its own judgements of a constant'),
              ('literature/lessons/literature_trp_converter/convert_trp/a_quenching_constant_is_kept_out_of_the_effect_at_every_step.py',
               "how a number that looks like the constant and is not, trp's Stern-Volmer constant, is kept "
               'out of the effect from the form to the converter'),
              ('literature/lessons/literature_fcs_converter/convert_fcs/a_limit_is_made_relative_to_the_scatter_volume_and_brightness_the_paper_states.py',
               "the move behind fcs's relative limits: a researched end moved by what the paper states, only "
               'in the direction its reason allows'),
              ('literature/lessons/literature_emsa_converter/convert_emsa/the_values_that_judge_a_gel_shift_titration_are_read_against_the_constant_the_paper_reports.py',
               "the same regime questions read against the paper's own constant for a gel shift titration"),
              ('literature/lessons/literature_page_update/page_update/from_finalized_graders_to_scores_in_one_awaited_call.py',
               "the whole scoring of a document this converter is one step of: each kind's grader, then its "
               'converter through one table, then who was measured and what was asked, the direction by '
               'class, the rows, the score and the credit'))}
