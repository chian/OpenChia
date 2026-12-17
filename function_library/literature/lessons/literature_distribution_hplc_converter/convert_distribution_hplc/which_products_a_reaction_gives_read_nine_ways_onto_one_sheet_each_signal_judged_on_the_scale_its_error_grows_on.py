LESSON = {'topic': 'Which products a reaction gives and in what proportions, read nine ways: every method gives the '
          'common sheet one stated share or ratio of the claimed product, the closure of the products where '
          'it measures one, an empty role with its reason for what it cannot fill, and questions that the '
          'signal is the species named, that the shares are amounts over one total and that the distribution '
          "is the enzyme's; what each method adjusts is how its signal becomes an amount share, which "
          'numbers it hands over, and the scale each is judged on, the scale its error grows on',
 'use_when': 'building the form, the questions, the grader and the converter for a result that is the '
             'composition of a mixture (the share of one product among the products, a ratio of two, a ratio '
             'of isomers, or where an equilibrium lies) read by any method: separated peaks, ion signals, '
             'bands of a gel, the label of a lane, NMR integrals, a specific assay of each species, an '
             'optical signal at a plateau; or adapting such a piece built for one readout to another: what '
             'stays the same (one share per record, the effect order, the variance, the empty roles, the '
             'replicate rule, the three groups of questions), what changes with the readout (how a signal '
             'becomes an amount, the closure, the smallest signal, the separation, the equilibrium question, '
             'the order a fact and a number are read), and on which scale a number is judged',
 'files': ('task.py', 'credit.py'),
 'seen_in': (('literature/literature_distribution_hplc_converter.py',
              'the plain variant the others were adjusted from: CRITERIA_MAP (resolution and quench in '
              'matrix_interference, equilibrium_evidence for equilibrium_state), the four UNIT_FACTORS, the '
              'total recovery as the recovery role, _judge_resolution on the log of the overlap, '
              '_judge_closure on |ln r|, which stays unknown unless the denominator is supported and '
              'conflicts at or past its far end whatever the denominator, _judge_detection_limit '
              "(signal-to-noise from share over limit, or the limit alone for 'not detected'); the range "
              'review and the unknown-weight answers in the docstring'),
             ('literature/literature_distribution_hplc_grader.py',
              'thirteen questions; _either_fact for identity, response and equilibrium; '
              '_shared_denominator_and_closure, _peak_resolution_recorded and '
              '_calibration_range_covers_signals read a stated no, then a number, then a yes (_replicates a '
              'stated no, then the count); the detection limit is compared with the product share, else the '
              'equilibrium share, and is not recorded beside a ratio alone; _equilibrium_evidence is not '
              'applicable when nothing about equilibrium is stated'),
             ('literature/literature_distribution_hplc_criteria.py',
              'DISTRIBUTION_HPLC_CRITERIA: the thirteen questions with every status each can return; no '
              'constant'),
             ('literature/literature_distribution_hplc_record.py',
              'the four effect quantities with spreads, total_recovery, peak_resolution, detection_limit, '
              'replicate_count; eighteen facts; three plain choices no question reads (spread_kind, '
              'fraction_basis, detector)'),
             ('literature/literature_distribution_hplc_extraction.py',
              'MEANING keeps a product share apart from an equilibrium share and a closure apart from shares '
              'normalised to 100 percent; BOUNDED_SHARES and WHOLE refuse a share, its spread or the '
              'detection limit above the whole; the recovery is not bounded'),
             ('literature/literature_distribution_gc_converter.py',
              'no recovery role (an extraction recovery is not the closure); _degree with a scale function '
              'per number; RI_* linear in the index difference and multiplied by LIBRARY_MATCH_DEGREE 0.7; '
              'FID_ and MS_UNCORRECTED_DEGREE 0.8 and 0.5 for raw areas; IDENTIFIED_* on the log; '
              'LIMIT_RATIO_* on the inverse; RECOVERY_* 0.8 and 0.3 on |ln r| beside the injector check in '
              'matrix_interference'),
             ('literature/literature_distribution_gc_grader.py',
              'twelve questions, six of which hand a number or a state over; _species_identification looks '
              'at the retention indices only when no standard is stated, and a library match without both '
              'indices is unknown; _response_factors_applied records which detector gave raw areas; '
              '_denominator_coverage reads a stated no, then the identified fraction, then a yes'),
             ('literature/literature_distribution_gc_criteria.py',
              'DISTRIBUTION_GC_CRITERIA: twelve questions, each asking whether one way the share could be '
              'false was ruled out; PERCENT_PER_FRACTION'),
             ('literature/literature_distribution_gc_record.py',
              'the product pair only; identified_area_fraction, minimum_integrated_share, '
              'extraction_recovery, retention_index_observed and _reference; fourteen facts, among them the '
              'two detector facts'),
             ('literature/literature_distribution_gc_extraction.py',
              'MEANING keeps the identified fraction, the smallest integrated share (a limit in an amount is '
              'unavailable) and the extraction recovery apart from the share; validate_answer holds only the '
              'above-zero rule and no ceiling on a share'),
             ('literature/literature_distribution_chiral_converter.py',
              "its own EFFECT_ORDER and _stated_effect: an excess becomes (1 + ee) / 2, origin 'derived', "
              'its spread halved; no recovery role; resolution and minor-isomer detection together in '
              'calibration_applicability; _judge_resolution linear in the overlap itself; _judge_detection '
              'on the log of minor share over limit, or the limit alone at 100 percent excess; '
              'matrix_interference and equilibrium_state not selected'),
             ('literature/literature_distribution_chiral_grader.py',
              'isomer_response_factors not applicable for an excess or an enantiomer ratio alone and asked '
              'for a diastereomer ratio; isomer_pair_one_measurement supported by the form of the result; '
              '_minor_isomer_detection works out the minor share'),
             ('literature/literature_distribution_chiral_criteria.py',
              'DISTRIBUTION_CHIRAL_CRITERIA: twelve questions; ISOMERS_IN_A_PAIR and PERCENT_PER_FRACTION, '
              'both exact'),
             ('literature/literature_distribution_chiral_record.py',
              'three spellings of one fact (enantiomeric_excess, enantiomer_ratio, diastereomer_ratio) with '
              'spreads; peak_resolution, minor_isomer_detection_limit, replicate_count; configuration and '
              'technique kept for a reviewer'),
             ('literature/literature_distribution_chiral_extraction.py',
              'SHARE_MAXIMUM and RATIO_MINIMUM: an excess or a limit above the whole and a major-over-minor '
              "ratio below 1 are refused; MEANING: a lower bound such as '>99% ee' is its number, a range is "
              'unavailable, a ratio is written with the larger number on top; the minor-isomer limit takes a '
              'limit of detection or of quantification, so a stated quantification limit meets the same ends '
              'and is judged conservatively'),
             ('literature/literature_distribution_lcms_converter.py',
              "a stated share of 0 becomes 'not detected' with that share's quote, never an effect; the "
              'total recovery fills the role and no criterion judges it; _judge_limit_of_quantification '
              'linear in 1 / x between 10 and 1; matrix effect and sample handling in matrix_interference'),
             ('literature/literature_distribution_lcms_grader.py',
              'calibration per species and the matrix effect each answered by either of two facts; '
              'sample_handling as two safeguards (any no fails, else any yes supports); the product over the '
              'limit of quantification put on nM by exact factors'),
             ('literature/literature_distribution_lcms_criteria.py',
              'DISTRIBUTION_LCMS_CRITERIA: eleven questions; calibration_per_species asks whether each '
              'species was calibrated on its own, by a curve or response factor or by an isotope-labelled '
              'internal standard'),
             ('literature/literature_distribution_lcms_record.py',
              'the product pair; total_recovery; product_concentration and limit_of_quantification in nM, uM '
              'or mM; sixteen facts; spread kind, fraction basis and ionisation mode as choices'),
             ('literature/literature_distribution_lcms_extraction.py',
              'SHARE and SHARE_LIMIT: the product share alone may be 0, up to its whole; every other number '
              'must be above 0'),
             ('literature/literature_distribution_gel_bands_converter.py',
              'the lane total as the recovery role, judged on |r - 1| in calibration_applicability beside '
              'the linear range and the detection; _cut_more_than_once and the single-hit judge in '
              'assertion_relevance; _judge_detection on the log of share over limit'),
             ('literature/literature_distribution_gel_bands_grader.py',
              'fifteen questions; _either_fact for equal response and the background lane; '
              '_single_hit_regime reads a stated no to primary products first, then the conversion'),
             ('literature/literature_distribution_gel_bands_criteria.py',
              'DISTRIBUTION_GEL_BANDS_CRITERIA: fifteen questions, each saying in its question the false '
              'reading it rules out'),
             ('literature/literature_distribution_gel_bands_record.py',
              'the product pair; total_recovery, substrate_conversion, minor_species_detection_limit; '
              'sixteen facts with three control lanes; labelling a choice no question reads'),
             ('literature/literature_distribution_gel_bands_extraction.py',
              'SHARES and WHOLE: a share, a conversion and a detection limit cannot exceed the whole; the '
              'recovery is not capped; fragment size and gel percentage are not asked'),
             ('literature/literature_distribution_radio_tlc_converter.py',
              'the lane recovery fills the role and is judged linearly in the recovery (full from 0.9 '
              'upward, so a higher recovery is not marked down; none at 0.5) inside common_denominator; the '
              'background over the smallest species linear (0.1, 1) in matrix_interference; equal label and '
              'matched detection make response_factors'),
             ('literature/literature_distribution_radio_tlc_grader.py',
              'the closure is never supported; the background numbers are read before the stated '
              'subtraction, the fact deciding only when the counts are not in one unit; the no-enzyme lane '
              'supports, the zero-time lane alone is unknown'),
             ('literature/literature_distribution_radio_tlc_criteria.py',
              'DISTRIBUTION_RADIO_TLC_CRITERIA: fourteen questions; the three control lanes are three facts, '
              'the no-enzyme and zero-time lanes read together by substrate_blank_lane; '
              'label_retained_by_all_products asks whether every product keeps the label, since a product '
              'that lost it is never counted, and sits in common_denominator with the one lane total and the '
              'lane recovery; FRACTION_PER_UNIT'),
             ('literature/literature_distribution_radio_tlc_record.py',
              'the product pair; lane_recovery; counts_background and smallest_species_counts in cpm, dpm or '
              'PSL; the isotope (label) and the readout as choices'),
             ('literature/literature_distribution_radio_tlc_extraction.py',
              'WHOLE: a share above the whole lane is refused by name; nothing else is bounded above'),
             ('literature/literature_distribution_nmr_converter.py',
              'equilibrium_state selected only when the effect is an equilibrium quantity; resolved signals '
              'and standards together are species_identity; _judge_relaxation linear in exp(-delay / T1), '
              'T1_REFERENCE_S 4 s and then never conflicting (one assumed T1 serves every nucleus, because '
              'the nucleus is a plain choice no question reads, so a 13C spectrum with no stated T1 is read '
              'generously); _judge_signal_to_noise on the log, SNR_FULL 250, SNR_ZERO 3; the recovery filled '
              'and judged by no criterion; matrix_interference not selected'),
             ('literature/literature_distribution_nmr_grader.py',
              "the paper's sentence on relaxation, yes or no, is read before any number; delay and T1 put in "
              'seconds; _stable_composition: still changing conflicts, either fact yes supports, a reverse '
              'approach stated not done is silence'),
             ('literature/literature_distribution_nmr_criteria.py',
              'DISTRIBUTION_NMR_CRITERIA: eleven questions; no constant'),
             ('literature/literature_distribution_nmr_record.py',
              'the four effect quantities; total_recovery, relaxation_delay (s or ms), longest_t1, '
              'signal_to_noise_minor, replicate_count; nucleus a choice no question reads'),
             ('literature/literature_distribution_nmr_extraction.py',
              'SHARES and WHOLE: a product or equilibrium share above the whole is refused; the delay, the '
              'T1 and the signal-to-noise are three different fields'),
             ('literature/literature_distribution_enzymatic_endpoint_converter.py',
              'the closure as its own member of common_denominator on |r - 100 percent| (5 and 30); '
              'cross-reactivity on the log of the percent (1 and 10) beside the first-enzyme quench in '
              'matrix_interference; the reporter absorbance on the stray-light bias beside completion and '
              'the standards in calibration_applicability; equilibrium_state selected whatever the effect'),
             ('literature/literature_distribution_enzymatic_endpoint_grader.py',
              '_cross_reactivity takes the number, else the specificity fact; recovery and cross-reactivity '
              'put in percent; _stable_composition read as in the NMR kind; a reagent blank, a no-enzyme '
              'sample and the stability of the species until analysis feed background_alternatives'),
             ('literature/literature_distribution_enzymatic_endpoint_criteria.py',
              'DISTRIBUTION_ENZYMATIC_ENDPOINT_CRITERIA: seventeen questions on whether each species was '
              'read alone, completely and against its own standards'),
             ('literature/literature_distribution_enzymatic_endpoint_record.py',
              'the four effect quantities; total_recovery, analysis_enzyme_cross_reactivity, '
              'reporter_absorbance_max; seventeen facts with three controls; reporter_signal a choice no '
              'question reads'),
             ('literature/literature_distribution_enzymatic_endpoint_extraction.py',
              'SHARES and WHOLE; a statement that there is no cross-reaction at all is not a number and is '
              'unavailable'),
             ('literature/literature_distribution_optical_equilibrium_converter.py',
              'only the equilibrium pair; KIND_WITHOUT_EFFECT equilibrium_fraction keeps equilibrium_state '
              'required; plateau and second approach both in equilibrium_state; _judge_plateau linear (1 and '
              '10 percent); the stray-light judge of the absorbance; recovery null because nothing is '
              'separated'),
             ('literature/literature_distribution_optical_equilibrium_grader.py',
              'extinction_coefficient_stated supported or unknown, never conflicting; plateau_stability '
              'reads a stated no, then the change, then a yes; a second approach or a series stated not done '
              'is unknown'),
             ('literature/literature_distribution_optical_equilibrium_criteria.py',
              'DISTRIBUTION_OPTICAL_EQUILIBRIUM_CRITERIA: eleven questions; conflicting never returned for '
              'the second approach'),
             ('literature/literature_distribution_optical_equilibrium_record.py',
              'the equilibrium pair; wavelength, extinction_coefficient, absorbance_max, '
              'plateau_change_percent; three facts that make a plateau an equilibrium; readout a choice no '
              'question reads'),
             ('literature/literature_distribution_optical_equilibrium_extraction.py',
              'the product pair left out on purpose; a fluorescence intensity is not an absorbance; a '
              'constant given with a unit is unavailable'),
             ('literature/literature_product_distribution_direction.py',
              'select_product_distribution_effect takes the first stated of the class order; a larger share '
              'is stronger; a quantitative result never opposes'),
             ('literature/literature_row_contract.py',
              'WEIGHT_UNKNOWN_BY_TYPE, WEIGHT_UNKNOWN_BY_CRITERION and QUALITATIVE_LOG_RATIO of the nine '
              'kinds, each with its reason; PRODUCT_DISTRIBUTION_EFFECT_ORDER and '
              'PRODUCT_DISTRIBUTION_STRENGTH_ANCHORS'),
             ('literature/literature_leaf_extraction.py',
              'DISTRIBUTION_*_INSTRUCTIONS: what each method is, its look-alikes, and the rule never to work '
              'a share, a ratio or a recovery out of other numbers'),
             ('literature/literature_populated_grader.py',
              "GRADERS and JUDGES pick each kind's grader and each converter's _criterion by the record's "
              'type'),
             ('literature/literature_page_update.py', "CONVERTERS picks each kind's converter"),
             ('literature/literature_spectro_direct_converter.py',
              '_apparent_absorbance_bias and STRAY_LIGHT: the same stray-light judge the enzymatic-analysis '
              'and optical kinds use')),
 'says': 'Nine kinds of experiment answer one question, which products an enzyme reaction gives and in what '
         'proportions: peak areas of liquid chromatography (the plain kind the others were adjusted from), '
         'gas chromatography, a chiral separation, ion signals of LC-MS, bands of a gel or a capillary, the '
         'label of a radiolabelled lane, NMR integrals of a mixture that is not separated, a specific '
         'enzymatic analysis of each species, and an optical signal at its equilibrium plateau. Each is '
         'built from the same five files (record and form, criteria, grader, converter) onto the one sheet '
         'of the product-distribution class. Every kind gives that sheet ONE stated share or ratio of the '
         'claimed product as the effect, the closure of the products as the recovery where the method '
         'measures one, an empty role with its reason for what it cannot fill, and questions in three '
         'groups: that a signal is the species named, that the shares are amounts over one total, and that '
         "the distribution is the enzyme's and not the work-up's or the chemistry's. What each kind adjusts "
         'is how its signal becomes an amount share and how that fails, which numbers it hands to the sheet, '
         'and the scale each number is judged on, which is always the scale its error grows on. A designer '
         'facing a new way of reading a composition keeps the shared shape, asks how the signal becomes an '
         "amount and how the reading could belong to something other than the enzyme's product, and gives "
         'each number the scale of its own error.\n'
         'What every kind shares. One record states the share of ONE species, the partner the claim names; '
         'the other species are other records of the same experiment, and the instructions forbid working a '
         'share out from areas, counts or integrals, one share as one minus another, a ratio from two '
         'shares, or a recovery from amounts. A ratio has the claimed species on top (in the chiral kind the '
         'major isomer, below); in every kind but peak areas and LC-MS the form or its instructions say that '
         'one written the other way round, or whose top cannot be told, is unavailable, while those two say '
         'only that the claimed product comes first. Every stated number must be above zero, so a product '
         'not found is the fact claimed_product_detected (product_detected in the chiral form) answered no '
         'and never a share of 0 (one exception below), and a share above its whole is refused with the '
         'field named, so that go of extraction keeps no record (every kind but gas chromatography, whose '
         'form holds only the above-zero rule). The field descriptions keep apart what the texts confuse: a '
         'share among the products is not a conversion of the substrate; shares normalised to 100 percent '
         'are not a recovery; repeated injections, lanes of one reaction, spectra of one tube or analyses of '
         'one sample are not replicate reactions. The converter takes one stated quantity as the effect in '
         'the class order (product share, ratio, equilibrium share, equilibrium ratio: the share needs no '
         'choice of numerator or direction), changes only its unit by exact factors, never derives the '
         'complement of a share (the other species is another partner), and builds a variance only from the '
         'spread of that same quantity. A stated quantity never opposes the claim; with none stated, the '
         "paper's own yes or no on whether the product was found is the statement, and only 'not detected' "
         'opposes. Attributed and total signal stay null because the share already is the effect and filling '
         'them would count it twice; the matched nuisance condition, the predictions and the degrees of '
         'freedom stay null with their reasons; the enzyme preparation is the analyte key and the other keys '
         'stay None, and the extraction leaves all four None, since no passage states a reference to a '
         "record. The grader holds no limit: each number it needs is put on the sheet's unit by exact "
         'arithmetic and recorded with its references under a reason ending _recorded_for_the_sheet, and the '
         'converter judges it, full agreement at a researched good value, none where the number no longer '
         'means what it says, a ramp between, conflicting at or past the far end. Replicates are judged '
         'alike in all nine: min(1, sqrt(n / 3)) with independence stated yes, unknown when independence is '
         'not stated, conflicting when it is stated no, a short count never conflicting. pH and temperature '
         'are judged by no kind, since the claim carries no condition.\n'
         'What each kind adjusts, and when a designer wants the same adjustment.\n'
         'Which quantities the form offers. Peak areas, NMR and the enzymatic analysis offer all four. Gas '
         'chromatography, LC-MS, gels and labelled lanes offer only the product pair, since they read what a '
         'reaction gave at a time, not where it lies. The optical plateau offers only the equilibrium pair, '
         'and its quantity kind is equilibrium_fraction even with no effect, so equilibrium_state is always '
         'asked of it: that reading is always a claim about an equilibrium. The chiral kind has three '
         'spellings of one fact, excess, enantiomer ratio and diastereomer ratio, the first stated taken '
         "(EFFECT_ORDER): an excess becomes the major isomer's share (1 + ee) / 2 with origin 'derived' and "
         'its spread halved, since the share is linear in ee; a ratio is major over minor and the form '
         'refuses one below 1. Offer only what the method can state; where one result is written several '
         'ways, give each spelling its own field and turn the best determined into the effect by an exact '
         'definition. Only LC-MS lets the product share be 0: its form takes a share from 0 to its whole, '
         "and the converter reads a stated 0 as 'not detected' with that share's quote, never as an effect.\n"
         'How a signal becomes an amount share (the response question). Peak areas: response factors or a '
         'calibration curve for each species, either enough, since an ultraviolet area percent is a molar '
         'percent only when the species respond equally. Gas chromatography: calibrated factors support; raw '
         'area percent stated with exactly one detector is recorded as a state and given 0.8 for flame '
         'ionization (its response is nearly proportional to the carbon) and 0.5 for a mass spectrometer '
         '(its response can differ by a factor of two between structures), never conflicting, because raw '
         'areas are weaker evidence, not evidence against. Chiral: not applicable when only an excess or an '
         'enantiomer ratio is stated (two enantiomers respond equally by symmetry), asked when a '
         'diastereomer ratio is stated, unknown when none is; a sheet criterion whose only member is not '
         'applicable is not selected, so a check that applies to one kind of analyte and not another is made '
         'not applicable on what the record states, never on a guess. LC-MS: a calibration of each species '
         'or an isotope-labelled internal standard, either enough; an ion signal is not a molar amount '
         '(ionisation differs by orders of magnitude), so its unstated calibration has the lowest unknown '
         'weight of the family, 0.60. Gel: one end label per molecule or a correction for fragment length, '
         'either enough, since a stain gives a long fragment more signal. Labelled lane: the same number of '
         'labelled atoms per molecule and matched detection, two members. NMR has no detector response: its '
         'question is whether every nucleus relaxed between scans, judged linearly in the magnetization not '
         'recovered, exp(-delay / T1), full at 5 T1 and none at 1; with no T1 stated an assumed longest T1 '
         'of 4 s is used and, being an assumption, never conflicts. Enzymatic analysis: a standard curve of '
         'each pure species. Optical: the extinction coefficient with its wavelength stated is supported, '
         'either missing unknown, never conflicting, and its value is not judged. Where a method has no '
         'detector response, ask what must hold for its signal to be proportional to the amount.\n'
         'Identity. Peak areas: a standard, or the peak confirmed by mass or NMR (retention time alone is '
         'the leading false product, unknown weight 0.70). Gas chromatography: an authentic standard '
         'supports at once; otherwise a library match is judged on the retention-index difference, linear '
         'from 5 to 30 units (the index is an additive scale and carries the identity of isomers whose '
         'spectra are nearly the same), the degree multiplied by 0.7 so that a library match never reaches a '
         'standard (17.5 units gives 0.35); a library match without both indices stays unknown. Chiral: a '
         'racemic standard on the same column and the configuration by an authentic standard. LC-MS: '
         'standards by retention and mass. Gel: a ladder and resolved bands. Labelled lane: unlabelled '
         'standards run beside, since position is the only name a spot has. NMR: resolved signals and '
         'standards. Enzymatic analysis: the specificity of each analysis enzyme. Optical: the spectra of '
         'the pure species.\n'
         'The closure of the products. A kind that sees every species fills the recovery role with the '
         "stated closure as a fraction: peak areas, LC-MS, gels, NMR, the enzymatic analysis, and the lane's "
         'share of the applied label. Gas chromatography leaves the role null because its recovery is of an '
         'extraction or a sampling step, judged once in matrix_interference on |ln r|, full at 0.8 and none '
         'at 0.3, because a volatile loss differs between products; the chiral analysis and the optical '
         'plateau measure none. Where the closure is judged, its scale follows what a recovery away from 1 '
         'does to a share in that method. Peak areas: |ln r|, full 0.95, none 0.5 (half the material unseen '
         'or counted twice puts a share off by a factor of two), its degree counted only when the '
         'denominator facts are supported, so a closure of shares normalised to 100 percent cannot lift a '
         'denominator the paper leaves unknown; a closure at or past 0.5 (or 2) conflicts whatever the '
         'denominator. Enzymatic analysis: |r - 100| percent, linear, full 5, none 30 (the errors of several '
         'determinations add), as its own member of common_denominator beside the denominator facts, which '
         'gives the same protection. Gel: |r - 1|, linear, full 0.10 (the scatter of densitometry), none '
         '0.50 (unseen signal leaves the share anywhere in an interval that wide), a member of '
         'calibration_applicability. Labelled lane: linear in r, full from 0.9 upward (a higher recovery is '
         'not marked down), none at 0.5, because the worst case is that all the missing label was the '
         'claimed product; the grader never supports a closure, so one not stated leaves common_denominator '
         'unknown. LC-MS and NMR fill the role, which the sheet reads as a diagnostic, and judge it by no '
         'criterion. A designer picks the scale from the arithmetic of the method: a multiplicative loss on '
         'a log, an interval width or additive errors on a straight line.\n'
         "The smallest signal, each against the kind's own floor on the scale its relative error grows on. "
         'Peak areas: signal-to-noise 3 x share / limit, linear in its inverse, full 10 and none 3; a '
         'product stated not found is judged by the limit alone on its log, full 0.01 and none 0.5, which '
         "says how much the 'not detected' excludes. Gas chromatography: the share over the smallest "
         "integrated share, linear in the inverse, full 10, none 1. Chiral: the minor isomer's share ((1 - "
         'ee) / 2, or 1 / (1 + ratio), worked out by the grader) over the limit on the log, full 3, none 1; '
         'at 100 percent excess the limit alone on its log, full 0.01, none 0.10 (a 10 percent limit bounds '
         'the excess only to 80 percent). Gel: the share over its detection limit on the log, full 3, none '
         "1. LC-MS: the product concentration over the paper's limit of quantification, linear in 1 / x, "
         'full 10, none 1 (the noise error is about 20 percent at the limit and falls as the inverse of the '
         'signal). NMR: the signal-to-noise of the smallest signal on the log, full 250, none 3. Labelled '
         'lane: the background over the smallest quantified species, linear, full 0.1, none 1, because an '
         'unsubtracted background raises that species by exactly the ratio; it is judged whether or not the '
         'paper says it subtracted. Enzymatic analysis and optical: the highest absorbance on the '
         'stray-light bias, -log10((10^-A + s) / (1 + s)) against A with s 1 percent, full at A 1, none at '
         '3; a reading by fluorescence leaves it unknown.\n'
         'Separation. Peak areas and the chiral kind both judge the resolution Rs on the overlap of two '
         'equal Gaussian peaks, 0.5 erfc(sqrt(2) Rs), full at 1.5 and none at 0.5, on two scales: peak areas '
         'linearly in the log of the overlap, because the error of a minor product is proportional to it '
         '(0.41 at Rs 1.0); the chiral kind linearly in the overlap itself, as an additive error of the '
         'share of a pair (0.86 at Rs 1.0). Take the log where the relative error of a minor share is what '
         'matters, the plain overlap where it moves the share of two isomers by an additive amount. A stated '
         'no to resolved peaks is conflicting before a number is read. Peak areas put the resolution in '
         'matrix_interference beside the quench; the chiral kind in calibration_applicability beside the '
         "minor isomer's detection.\n"
         'Numbers only one method has. Gas chromatography: the identified part of the area, on the log, full '
         '0.95, none 0.5, since a share over the identified peaks alone is too large by 1 / c. Gel: the '
         'share of substrate converted, judged on the share of cut molecules cut more than once for a '
         'substrate of many equal sites, 1 - m (1 - c) / c with m = -ln(1 - c), full at 0.20 converted and '
         'none at 0.90, a member of assertion_relevance with the native substrate, because a distribution '
         'read at high conversion is no longer the primary one. Enzymatic analysis: the cross-reactivity of '
         'an analysis enzyme on the log of the percent, full 1, none 10, since a species at a tenth of its '
         'neighbour is read almost twice over at 10 percent. Optical: the change of the plateau signal over '
         'its window, linear, full 1 percent (the repeatability of a reading), none 10.\n'
         'Where the reading could be something other than the product as made (matrix_interference): '
         'resolution and quench (peak areas), injector and extraction (gas chromatography), matrix effect '
         'and sample handling (LC-MS), quench and background subtraction (gel), resolved spots and '
         'background (labelled lane), cross-reactivity and the first enzyme quenched (enzymatic analysis). '
         'The chiral, NMR and optical kinds select it not.\n'
         'The equilibrium question when the result is a product share. Three designs stand in the code. Peak '
         'areas: the grader answers not applicable when no equilibrium fact and no equilibrium quantity is '
         'stated, so a reaction stopped early is not asked for an equilibrium it does not claim; its '
         'equilibrium evidence follows the either-of-two rule, so a reverse approach stated as not done, '
         'with no yes, is conflicting. NMR: the converter selects equilibrium_state only when the effect is '
         'an equilibrium quantity, so an unknown equilibrium criterion never lowers the weight of a product '
         'share; a composition stated as still changing conflicts, either fact stated yes supports, and a '
         'reverse approach stated as not done is no evidence either way. Enzymatic analysis: the same '
         'reading of the two facts as NMR, but the converter selects the criterion whatever the effect, and '
         'a fact from the form is never not applicable, so a product share with silence on equilibrium '
         'carries an unknown equilibrium_state at 0.65. Optical: always asked, with both the plateau and a '
         'second approach or a series of starting amounts as members, so a stable plateau with no second '
         'approach stays unknown at 0.65, the lowest weight of the kind (shared with attribution), because '
         'reaching the same composition from both sides is what defines an equilibrium; a second approach '
         'stated as not done is unknown, never conflicting.\n'
         'The order in which a grader reads a fact and a number. Most questions read a stated no first, then '
         'a stated number (recorded even beside a stated yes), then a yes, then silence: closure, resolution '
         'and limit of peak areas, coverage in gas chromatography, resolution in the chiral kind, range in '
         "LC-MS, single hit in gels, the plateau in the optical kind. Three kinds read otherwise. NMR's "
         "relaxation takes the paper's own statement that the delay was adequate, yes or no, first, and "
         "records the delay and the T1 only when the paper is silent. The labelled lane's background takes "
         "the two counts first even over a stated 'not subtracted', because they say how much a missing "
         'subtraction would matter; the fact decides only when the counts are not in one unit. The enzymatic '
         'cross-reactivity takes the number, else the specificity fact, since the sentence that shows '
         'specificity also says no other species was read.\n'
         'How facts are combined. Two routes to one assurance: one yes is enough, and with no yes a no fails '
         '(peak areas for identity, response and equilibrium; gels for response and the background lane; '
         'LC-MS for calibration and the matrix). Two separate safeguards: any no fails, else any yes '
         'supports, so one stated safeguard is enough where the other is silent (LC-MS sample handling: the '
         'reaction stopped, the products stable). Two controls that show different things: a lane without '
         "enzyme shows the substrate's impurities and its spontaneous change and supports; a lane at time "
         'zero shows only the impurities and alone is unknown (labelled lane). All must hold: the shared '
         'rule (the denominator facts of LC-MS, NMR, the enzymatic analysis and the optical kind).\n'
         'How much an unstated check counts and how strong a bare statement is, from what an unstated detail '
         "does to each method's number (row contract). Peak areas 0.80 (identity 0.70, background 0.75, "
         'equilibrium 0.70, calibration and matrix 0.85, sampling 0.90), magnitude 1.2. Gas chromatography '
         '0.80 (identity 0.75, background 0.70, the lowest, since a false product misleads more than a wrong '
         'size; matrix 0.75; response and calibration 0.85; sampling 0.90), 1.3. Chiral 0.85 (identity 0.75; '
         'background and attribution 0.80, since a chemical background or racemization lowers the excess and '
         'errs on the cautious side; denominator and sampling 0.90), 1.3. LC-MS 0.75 (response 0.60, matrix '
         '0.65, background 0.70, calibration 0.80, sampling 0.90), 1.1. Gel 0.75 (identity 0.85, response '
         'and background 0.65, denominator and attribution 0.70, calibration 0.80, sampling 0.85), 1.0. '
         'Labelled lane 0.80 (identity and background 0.70, a radiochemical impurity running where a product '
         'runs; response, calibration and sampling 0.85), 1.2. NMR 0.85 (identity 0.90, response and '
         'denominator 0.80, background 0.75, attribution and equilibrium 0.70, sampling 0.90), 1.3. '
         'Enzymatic analysis 0.80 (identity 0.75, matrix 0.70, denominator and background 0.75, equilibrium '
         '0.65, calibration 0.85, response and sampling 0.90), 1.1. Optical 0.75 (identity, denominator and '
         'background 0.70, attribution and equilibrium 0.65, response, calibration and sampling 0.85), 0.9. '
         'The magnitudes rank how surely a bare statement names the product: species named by spectrum or '
         'standard with little or no response bias (NMR, gas chromatography, chiral) 1.3; peak areas and the '
         'labelled lane 1.2 (an area needs response factors; a spot is named by position); LC-MS and the '
         "enzymatic analysis 1.1 (an ion signal is not a molar amount; identity rests on an enzyme's "
         'specificity); gels 1.0 (mobility against a ladder, an indirect label or stain); the optical '
         'plateau 0.9 (no separation and no structural identity).\n'
         'Fixed numbers. Every value above is a researched setting inside scoring code, a named constant '
         'marked for an expert to confirm with its reason beside it (the literature figures in those notes '
         "are written there as from memory and not verified); it trades how strictly a method's quality is "
         'graded, and no choice of an Episode turns on it. The unknown weights and magnitudes trade how much '
         'a missing check or a bare statement counts against other methods. The unit factors (a percent is a '
         'hundredth, a millisecond a thousandth of a second, two isomers in a pair) are exact by definition.',
 'shows': 'import importlib\n'
          '\n'
          '\n'
          'def graded(kind, quantities, facts=()):\n'
          "    # one record of a kind with only the named quantities and facts stated, graded by that kind's "
          'grader\n'
          "    r = importlib.import_module('function_library.literature.literature_distribution_' + kind + "
          "'_record')\n"
          "    record = {'experiment_type': 'distribution_' + kind, 'experiment_ref': 'e1', 'source_ref': "
          "'s1', 'assertion_ref': 'a1',\n"
          "              'preparations': dict.fromkeys(r.PREPARATION_KEYS), 'spans': {},\n"
          "              'quantities': {n: r.unavailable(r.UNITS[n][0], n, 'not_stated_in_passage') for n in "
          'r.QUANTITIES},\n'
          "              'facts': {n: r.fact('unknown') for n in r.FACTS}}\n"
          "    choices = ('spread_kind', 'fraction_basis', 'detector', 'configuration', 'technique', "
          "'ionization_mode', 'labelling', 'label', 'readout', 'nucleus', 'reporter_signal')\n"
          '    record.update(dict.fromkeys(choices))\n'
          "    record['choice_support'] = dict.fromkeys(choices)\n"
          '    for name, (value, unit) in quantities.items():\n'
          "        record['quantities'][name] = r.point(value, unit, name, ['span_' + name])\n"
          '    for name, answer in facts:\n'
          "        record['facts'][name] = r.fact(answer, ['span_' + name])\n"
          "    grader = importlib.import_module('function_library.literature.literature_distribution_' + "
          "kind + '_grader')\n"
          "    return getattr(grader, 'grade_distribution_' + kind)(record)\n"
          '\n'
          '\n'
          '# The same closure of the products, 90 percent, is handed to the sheet by each kind in the form '
          'its own judge reads.\n'
          "share = {'product_fraction': (60.0, 'percent')}\n"
          "assert graded('hplc', {**share, 'total_recovery': (90.0, 'percent')})['native']['total_recovery'] "
          '== 0.9\n'
          "assert graded('gel_bands', {**share, 'total_recovery': (90.0, "
          "'percent')})['native']['recovery_fraction'] == 0.9\n"
          "assert graded('radio_tlc', {**share, 'lane_recovery': (90.0, "
          "'percent')})['native']['lane_recovery_fraction'] == 0.9\n"
          "assert graded('enzymatic_endpoint', {**share, 'total_recovery': (90.0, "
          "'percent')})['native']['total_recovery_percent'] == 90.0\n"
          '# Every kind reads a replicate count the same way: independence stated no is conflicting.\n'
          "for kind in ('hplc', 'gc', 'chiral', 'lcms', 'gel_bands', 'radio_tlc', 'nmr', "
          "'enzymatic_endpoint', 'optical_equilibrium'):\n"
          "    assert graded(kind, {'replicate_count': (3, 'count')}, [('independent_replicates', "
          "'no')])['criteria']['replicates']['status'] == 'conflicting'\n"
          '# The chiral kind asks the response question only of diastereomers: an excess alone means '
          'enantiomers.\n'
          "assert graded('chiral', {'enantiomeric_excess': (98.0, "
          "'percent')})['criteria']['isomer_response_factors']['status'] == 'not_applicable'\n"
          '# With nothing about equilibrium stated, the peak-area kind does not ask it of a product share.\n'
          "assert graded('hplc', share)['criteria']['equilibrium_evidence']['status'] == 'not_applicable'\n"
          '# A reverse approach stated as not done: a failed check for the peak-area kind, no evidence for '
          'the NMR kind.\n'
          "assert graded('hplc', share, [('approached_from_both_sides', "
          "'no')])['criteria']['equilibrium_evidence']['status'] == 'conflicting'\n"
          "assert graded('nmr', share, [('approached_from_both_sides', "
          "'no')])['criteria']['stable_composition']['status'] == 'unknown'",
 'runs': 'python',
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_assay_grading/grade_assay/a_converter_puts_one_kind_onto_the_common_sheet_of_its_class.py',
               'the combining rule, quote support, variance and empty roles every converter of these kinds '
               'shares, which this lesson applies and does not repeat'),
              ('literature/lessons/literature_populated_grader/literature_populated_grader/the_judge_of_a_kind_makes_researched_values_gradual.py',
               'why every judged number is a researched value made gradual, and the questions asked of each'),
              ('literature/lessons/literature_direction/direction_and_ratio/a_measured_result_supports_by_where_its_best_determined_quantity_sits_on_its_own_scale_and_only_a_stated_non_detection_opposes.py',
               'why the product share is taken before a ratio and before an equilibrium quantity, and how '
               'its strength is read'),
              ('literature/lessons/literature_row_contract/weight_unknown/how_much_an_unstated_check_counts_is_set_per_kind.py',
               'how the unknown weights of each kind are set and read'),
              ('literature/lessons/literature_spectro_direct_converter/convert_spectro_direct/one_steady_state_regime_for_every_live_readout_and_each_readout_adjusts_only_its_conversion.py',
               'the same five-file build for rates read live from a signal, where the stray-light judge used '
               'here comes from'),
              ('literature/lessons/literature_page_update/page_update/from_finalized_graders_to_scores_in_one_awaited_call.py',
               "the whole scoring of a document this converter is one step of: each kind's grader, then its "
               'converter through one table, then who was measured and what was asked, the direction by '
               'class, the rows, the score and the credit'))}
