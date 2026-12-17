LESSON = {'topic': 'A rate from stopped and separately read samples (a separated peak, a colour developed after the '
          'stop, gel bands, counted label, an antibody reading the product) keeps the judges of a live rate '
          'and adds questions for what a live trace would have shown: the course, the stop, the blank, the '
          'calibration and the identity of a product the readout names only indirectly',
 'use_when': 'grading a measurement whose signal is not read while the process runs: samples are taken, '
             'stopped and read afterwards against a standard, so whether the number is a rate, whether it is '
             'an amount and whether it is the claimed product must each be asked; also when deciding which '
             'of those questions a new stopped method needs, which two controls are one question and which '
             'are two, and when a check of calibration applies only to some claimed quantities',
 'files': ('credit.py', 'task.py'),
 'says': 'Five kinds of enzyme rate are read from stopped samples: chromatography of the samples against an '
         'authentic standard (chromatographic), a colour reagent developed after the stop and read on a '
         'product standard curve (stopped_colorimetric), bands on a gel or plate as a share of the lane '
         '(separation_band), label counted in a separated product (radiometric), and an antibody against the '
         'modified product (product_immunodetection). Each puts its result on the same rate sheet as the '
         "continuous optical assay (spectro_direct), and each keeps that assay's judges of the rate itself "
         '(separation_band adjusts two of them, below): the share of substrate consumed (judged on the bias '
         '1 - f / -ln(1 - f) of the averaged rate, full to 10 percent, none and conflicting at 90), the '
         'enzyme over substrate plus Km (0.01 to 1, in the log), the substrate series (six to two '
         'concentrations on the residual degrees of freedom; the ends at 0.2 and 10 times the Km on the '
         'fractional saturation) and the replicates. The code gives the reason: the physics of a progress '
         'curve and the steady-state rate law do not depend on how the product is read. What changes is '
         'where the weight sits. A live trace shows the course of the reaction and reads the product through '
         'one known constant; a stopped sample shows neither. So each kind adds questions, and judged '
         'numbers, for what the trace would have shown, and drops the optical ones (extinction coefficient, '
         'absorbance range). A designer grading any measurement taken from stopped samples makes the same '
         'move: keep the judges that rest on the physics of the process, and add one question for each thing '
         'the readout leaves unseen, named by the failure it catches.\n'
         'The share consumed carries more here than in a live assay. No trace shows the bend, and a long '
         'fixed incubation chosen for a bigger signal is easily taken past the straight part; with one or '
         'two stopped times it is the main way the rate goes wrong. In every kind the grader decides the '
         'regime in one order: a linear course stated no conflicts at once; else a stated share is recorded '
         'for the sheet even when the paper also says the course was linear; only without a share does a '
         'stated yes support.\n'
         'What each kind adds, by what the live trace would have shown.\n'
         '(1) The course. Where the method samples a time course (chromatographic, stopped_colorimetric, '
         'separation_band) the number of time points is recorded and judged on the residual degrees of '
         'freedom of a straight line: five full, two none, (n - 2) / 3 between, never conflicting, because a '
         'two-point rate is weak evidence and not evidence against. Where the record is one stopped time '
         '(radiometric, product_immunodetection) no count of time points is asked, and the share converted '
         'with the linear-course fact carries the regime alone.\n'
         '(2) The stop. chromatographic asks that each sample was quenched before the column (unstated, the '
         'rate may be an average over a reaction that went on in the autosampler) and separation_band that '
         'each lane was stopped at its time; both sit under rate_regime. The colour, label and antibody '
         'kinds ask no stop question.\n'
         '(3) The blank, as controls each named by the false signal it catches. All five ask the no-enzyme '
         'and the inactive-enzyme control (spontaneous chemistry). A zero-time sample: product already in '
         'the substrate stock (chromatographic), the colour the reagent gives with substrate, buffer and '
         'preparation (stopped_colorimetric), substrate carried through the separation (radiometric, where '
         'the substrate alone taken through the separation is the other form of the same control). The '
         'enzyme without substrate: a peak from the preparation running where the product runs '
         '(chromatographic), phosphate, reducing sugar, thiol or ammonia the preparation carries in '
         '(stopped_colorimetric), self-modification or an antibody that sees the enzyme '
         '(product_immunodetection, which also asks the reaction without the donor of the modification). '
         'Where two controls catch the same false signal they are one question and either stated done is '
         'enough (no-enzyme or inactive enzyme in four kinds; zero-time or substrate-alone in radiometric). '
         'separation_band asks the no-enzyme lane and the catalytic-mutant lane as two questions, so a '
         'mutant lane stated not run conflicts even when the no-enzyme lane was run: one catches spontaneous '
         'breakage, the other a copurified nuclease, protease or phosphatase, which the code names the '
         'classic false positive of a gel. Make two controls one either-of-two question when they guard the '
         'same failure, two questions when each guards a failure the other cannot see.\n'
         '(4) How far the signal stands above its blank, judged as a number where the readout gives one. '
         "chromatographic: the product over the paper's own detection limit r, on the relative noise 1 / "
         '(3.3 r) of the amount (3.3 is the signal over noise at the detection limit), full from the '
         'quantification limit (r about 3, 10 percent noise), none and conflicting at r 1 or under; r 2 '
         'gives 0.75. radiometric: the counts over the blank, full at 10, none and conflicting at 1, linear '
         'in the log (2 gives 0.30, 4 gives 0.60, 7 gives 0.85), because the blank is substrate leaking '
         'through the separation plus label impurities and radiometry is used for weak activities, where the '
         "blank can be most of the counts. product_immunodetection: the assay window, Z' full from 0.5 to "
         "none at 0 (linear; the form refuses a number that is not above 0, so a stated Z' never reaches the "
         "conflicting end), or, only when no Z' is stated, the signal over the background full from 3 to "
         "none at 1 in the log; Z' decides when both are stated because it holds the scatter the ratio "
         "leaves out. stopped_colorimetric does not judge a product near its blank (the paper's spread and "
         'control rate carry it); separation_band has no such number.\n'
         '(5) The amount. chromatographic: a curve of an authentic standard, the measured amounts inside the '
         'calibrated range, and an internal standard for losses in the work-up and changes of detector '
         'response (its matrix_interference). stopped_colorimetric: the curve made in the reaction buffer '
         "(yes also when the buffer was shown not to interfere; this carries the sheet's "
         'matrix_interference, which is not selected), the highest product over the top standard (full at 1, '
         'read by interpolation; none and conflicting at 3, linear in the log, 1.5 giving 0.63, because '
         'colour reagents flatten or drift beyond their working range and a sample over about 1.5 to 2 times '
         'the top standard is normally diluted) and the number of standards (six full, two none, never '
         "conflicting). separation_band: the densitometry inside the detector's linear range and the share "
         'taken over the lane total; the readout is a ratio inside one lane, so no outside standard is '
         'asked. radiometric: the specific radioactivity stated (supported when given, unknown when not, '
         'never conflicting: a rate whose conversion constant is unstated is not shown wrong), the counts '
         'converted with the counting efficiency, and the recovery of product through the separation (its '
         'matrix_interference). product_immunodetection: the readout is relative, so the product standard '
         'series is asked of the claimed quantity: a curve stated not used conflicts only when kcat/Km, kcat '
         "or a specific activity is stated, and is not_applicable with only the fold over the paper's own "
         'control, which is relative on purpose; with a series given, its length is the number of standards '
         '(six to two, never conflicting); the signal inside the standard range (not saturated, not in the '
         'hook region of bead assays) is a fact. Tie a calibration question to the quantity claimed whenever '
         'the readout is relative: the same missing curve is a failure for an amount and none for a fold. '
         'This rule is the only not_applicable a record made by the extraction can reach in the five kinds: '
         'the form lets a passage answer a fact only yes or no, so the shared yes-or-no rule never returns '
         'not_applicable.\n'
         '(6) The identity of the product, under attribution_supported beside the enzyme dependence. A peak '
         'by the retention time of an authentic standard or by its mass or structure (either is enough); a '
         'band by a size marker or standard on the same gel; a colour by another measurement, since the '
         'reagent reacts with a whole class of product; a label shown to be the product (co-migration, '
         'chromatography, mass spectrometry), not only label in a fraction; an antibody signal by the '
         "antibody's specificity for the product over the substrate, another site or another modification, "
         "and by the product's identity from a second measurement.\n"
         'Two live judges adjusted, in separation_band only. The share converted is full to 20 percent and '
         'none at 80 (0.79 at 35, 0.56 at 50, 0.21 at 70), because the first stopped points carry the noise '
         'of the band measurement, so a slope taken only under 10 percent is itself uncertain. The enzyme is '
         'judged over the substrate, not over substrate plus Km: full at 0.1 (ten turnovers), none and '
         'conflicting at 1, in the log (0.3 gives 0.52, 0.5 gives 0.30), because gel assays are often run '
         'with enzyme in excess over a labelled substrate, where at most one product per enzyme forms and a '
         'catalyst cannot be told from a stoichiometric reactant, and gel papers rarely state the Km. Change '
         "a live judge's ends only where the method's own noise or its usual regime makes the live value "
         'wrong. radiometric keeps the live ratio but asks the substrate as the total, labelled and '
         'unlabelled, since the ratio is worked out from it; both radiometric and separation_band keep the '
         'top of 10 Km, reached by diluting the label with unlabelled substrate.\n'
         'What each form keeps apart (the rest is the shared form). chromatographic: the highest product '
         'concentration in the reaction, not a peak area; the detection limit, not a quantification limit; '
         'time points counting the zero-time sample; replicate experiments, not repeated injections. '
         'stopped_colorimetric: the highest product and the top standard as concentrations, never an amount '
         'per well; the time points counting the zero-time point only when the passage counts it; the '
         'reagent class as a plain choice read by no criterion. separation_band: a specific activity only in '
         'the listed units (a unit defined another way, such as the amount that digests one microgram of DNA '
         'in an hour, is unavailable); no field for a plain rate, a first-order rate constant or a percent '
         'at one time (an end point), so a time course reporting only these gives no effect and falls back '
         'on the stated result; turnover never the kobs of a single-turnover run; the share converted is the '
         'highest among the points the rate came from. radiometric: the specific radioactivity as used, '
         'after any dilution; the counts over the blank as a stated fold, never worked out from two counts '
         'the text does not relate. product_immunodetection: no raw signal (it is in no unit the class scale '
         'reads); the fold only when given as the reaction over its own control (a signal over background '
         "against that control is one, a Z' is not); two series, the substrate concentrations and the "
         'standard amounts; a modification read only in living cells or in a lysate of treated cells is not '
         'this assay. Not judged, each for the reason the converter gives: the column, detector and gradient '
         '(the detection limit reads sensitivity) and the R squared of a calibration (a line through few '
         "points has a high one); the colour's development time (seldom stated, and the standards are read "
         'the same way); the value of the specific radioactivity (a wrong one shows as an implausible rate, '
         "which the effect's strength reads), the counting efficiency (a property of the isotope and the "
         'counting mixture; only whether the counts were converted is a fact) and the half-life correction '
         "(papers do not state it as a fact that can be quoted); the antibody's affinity, lot and detection "
         "format, carried by the kind's weight. radiometric adds pmol/min/mg to the specific-activity units "
         'and product_immunodetection also pmol/min/ug, each by its exact factor.\n'
         'How much an unstated check counts, and the most evidence a result can carry (the magnitude of a '
         'stated detection or non-detection, and the ceiling of a measured rate), are set per kind from how '
         'far the readout is absolute (the live assay: 0.85, 1.2). chromatographic 0.85 and 1.3: a '
         'separated, identified and calibrated peak is among the most direct evidence of catalysis; '
         'background 0.75, rate_regime 0.80, the rest 0.85 to 0.90 (an unstated calibration is nearly always '
         'an authentic-standard curve, since the method gives no amount without one). radiometric 0.85 and '
         '1.3: counts become an absolute amount; background 0.70 (the blank can be most of the signal) and '
         'attribution 0.75 (the product is known only through the separation). separation_band 0.80 and 1.1: '
         'absolute for an end-labelled substrate but discontinuous and coarser; background 0.70, '
         'attribution, calibration and rate_regime 0.75 (film and stain saturate; an unmarked band may be a '
         'degradation product). stopped_colorimetric 0.80 and 1.0: a product class read at chosen times; '
         'background and attribution 0.70, calibration and rate_regime 0.80. product_immunodetection 0.75 '
         'and 0.9: a relative readout; attribution 0.60 (an unstated specificity can make the number about '
         'another reaction), background 0.65, calibration 0.70.\n'
         "Fixed numbers: every end above is a named constant of the kind's converter, marked for expert "
         'review with its reason beside it, a setting inside scoring code that trades how strictly the '
         'method is graded; no choice of an Episode turns on it. The graders, criteria, forms and records '
         'hold no number that judges; the unit factors, 100 per fraction and 1000 g/mol per kDa are exact.',
 'shows': 'from function_library.literature import literature_chromatographic_record as chromatographic\n'
          'from function_library.literature import literature_separation_band_record as separation_band\n'
          'from function_library.literature import literature_radiometric_record as radiometric\n'
          'from function_library.literature import literature_product_immunodetection_record as '
          'immunodetection\n'
          'from function_library.literature.literature_chromatographic_grader import grade_chromatographic\n'
          'from function_library.literature.literature_separation_band_grader import grade_separation_band\n'
          'from function_library.literature.literature_radiometric_grader import grade_radiometric\n'
          'from function_library.literature.literature_product_immunodetection_grader import '
          'grade_product_immunodetection\n'
          '\n'
          'def blank(kind, **extra):\n'
          "    return {'experiment_ref': 'e1', 'source_ref': 's1', 'assertion_ref': 'a1',\n"
          "            'preparations': dict.fromkeys(('analyte_preparation_ref', "
          "'immobilized_preparation_ref', 'surface_ref', 'dataset_ref')),\n"
          "            'quantities': {n: kind.unavailable(kind.UNITS[n][0], n, 'not_stated_in_passage') for "
          'n in kind.QUANTITIES},\n'
          "            'concentration_series': kind.unavailable('nM', 'concentration_series', "
          "'not_stated_in_passage'),\n"
          "            'spread_kind': None, 'choice_support': {'spread_kind': None},\n"
          "            'facts': {n: kind.fact('unknown') for n in kind.FACTS}, 'spans': {}, **extra}\n"
          '\n'
          '# the same two control facts: a no-enzyme blank done, an inactive enzyme not done\n'
          "both = {'no_enzyme_control': 'yes', 'inactive_enzyme_control': 'no'}\n"
          'peak, gel = blank(chromatographic), blank(separation_band)\n'
          'for record, kind in ((peak, chromatographic), (gel, separation_band)):\n'
          '    for name, answer in both.items():\n'
          "        record['facts'][name] = kind.fact(answer, ['span_' + name])\n"
          "    record['quantities']['time_point_count'] = kind.point(4, 'count', 'time_point_count', "
          "['span_t'])\n"
          "peak['quantities']['product_concentration'] = chromatographic.point(30.0, 'uM', "
          "'product_concentration', ['span_p'])\n"
          "peak['quantities']['detection_limit'] = chromatographic.point(5000.0, 'nM', 'detection_limit', "
          "['span_d'])\n"
          'by_peak, by_gel = grade_chromatographic(peak), grade_separation_band(gel)\n'
          '# a peak: either control is enough; a gel: each lane is its own question, so the missing mutant '
          'lane conflicts\n'
          "assert by_peak['criteria']['spontaneous_reaction_control']['status'] == 'supported'\n"
          "assert by_gel['criteria']['no_enzyme_lane']['status'] == 'supported'\n"
          "assert by_gel['criteria']['catalytic_mutant_lane']['status'] == 'conflicting'\n"
          "# both sample a time course and hand the count to the sheet; the peak's product is set against "
          'its own detection limit\n'
          "assert by_peak['native']['time_point_count'] == by_gel['native']['time_point_count'] == 4\n"
          "assert by_peak['native']['product_over_detection_limit'] == 6.0\n"
          '\n'
          '# a label counted at one stopped time: no time-point question; the counts over the blank are '
          'handed over instead\n'
          'label = blank(radiometric)\n'
          "label['quantities']['counts_over_background'] = radiometric.point(4.0, 'fold', "
          "'counts_over_background', ['span_b'])\n"
          'by_label = grade_radiometric(label)\n'
          "assert 'time_points' not in by_label['criteria'] and 'time_course_points' not in "
          "by_label['criteria']\n"
          "assert by_label['reasons']['counts_over_background'] == "
          "'background_ratio_recorded_for_the_sheet'\n"
          '\n'
          '# an antibody read: a missing standard curve matters only when an amount is claimed\n'
          "read = blank(immunodetection, standard_series=immunodetection.unavailable('nM', "
          "'standard_series', 'not_stated_in_passage'))\n"
          "read['quantities']['rate_over_control'] = immunodetection.point(8.0, 'fold', 'rate_over_control', "
          "['span_f'])\n"
          "read['facts']['product_standard_curve'] = immunodetection.fact('no', ['span_c'])\n"
          "assert grade_product_immunodetection(read)['criteria']['product_calibration']['status'] == "
          "'not_applicable'\n"
          "read['quantities']['specific_activity'] = immunodetection.point(5.0, 'U/mg', 'specific_activity', "
          "['span_s'])\n"
          "assert grade_product_immunodetection(read)['criteria']['product_calibration']['status'] == "
          "'conflicting'",
 'runs': 'python',
 'seen_in': (('literature/literature_chromatographic_converter.py',
              'the plainest case: JUDGES adds time points and the product over the detection limit to the '
              'live judges; CRITERIA_MAP puts the zero-time sample under background, the stop and time '
              'points under rate_regime, and the internal standard under matrix_interference; the '
              "docstring's range review gives each value's reason, and says that a discontinuous assay pays "
              'a sampled time course for each substrate concentration, so short series are common and lower '
              'the degree without conflicting'),
             ('literature/literature_chromatographic_grader.py',
              'the product over the detection limit and the time-point count recorded for the sheet; product '
              'identity by either of two facts'),
             ('literature/literature_chromatographic_criteria.py',
              'eighteen questions: three blanks, two identity facts, calibration, range, internal standard, '
              'quench'),
             ('literature/literature_chromatographic_extraction.py',
              'MEANING: product concentration in the reaction and not a peak area; detection limit and not a '
              'quantification limit; time points counting the zero-time sample'),
             ('literature/literature_chromatographic_record.py',
              'the quantities the judges read: product_concentration, detection_limit, time_point_count'),
             ('literature/literature_stopped_colorimetric_converter.py',
              'adds the product over the top standard (1 to 3, log) and the count of standards to the time '
              'points; the curve in the reaction buffer stands for matrix_interference, which is not '
              'selected'),
             ('literature/literature_stopped_colorimetric_grader.py',
              'the three blanks as three questions, each catching colour from a different source; '
              'product_over_standard_high worked out in nM'),
             ('literature/literature_stopped_colorimetric_criteria.py',
              'sixteen questions; its docstring says no criterion reads a plain choice'),
             ('literature/literature_stopped_colorimetric_extraction.py',
              'MEANING keeps a concentration apart from an amount per well; REAGENT_CLASS is a second plain '
              'choice'),
             ('literature/literature_stopped_colorimetric_record.py',
              'standard_curve_high, standard_curve_points, time_points_count and the seven reagent classes'),
             ('literature/literature_separation_band_converter.py',
              'the two adjusted live judges: CONSUMED 20 to 80 and ENZYME_OVER_SUBSTRATE 0.1 to 1 over the '
              'substrate alone; no matrix_interference'),
             ('literature/literature_separation_band_grader.py',
              'the no-enzyme lane and the catalytic-mutant lane as two one-fact questions; '
              'enzyme_over_substrate without the Km'),
             ('literature/literature_separation_band_criteria.py',
              'fifteen questions: the two lanes, the marker, the densitometry range, the lane total, the '
              'stop at each time'),
             ('literature/literature_separation_band_extraction.py',
              'no field for a plain rate, a first-order rate constant or a percent at one time; turnover is '
              'never a single-turnover kobs'),
             ('literature/literature_separation_band_record.py',
              'substrate_converted_percent as the highest share among the points of the rate; its docstring '
              'says what is not recorded'),
             ('literature/literature_radiometric_converter.py',
              'adds the counts over the blank (10 to 1, log) and has no time-point judge; pmol/min/mg among '
              'the unit factors; separation recovery under matrix_interference'),
             ('literature/literature_radiometric_grader.py',
              'two either-of-two controls (spontaneous and carry-over); the specific radioactivity supported '
              'when given and never conflicting'),
             ('literature/literature_radiometric_criteria.py',
              'fifteen questions; its docstring names the four things particular to a counted label'),
             ('literature/literature_radiometric_extraction.py',
              'the substrate as the total, labelled and unlabelled; the specific radioactivity as used; the '
              'fold over the blank never computed from two counts'),
             ('literature/literature_radiometric_record.py',
              'counts_over_background and specific_radioactivity among the quantities; four controls as four '
              'facts'),
             ('literature/literature_product_immunodetection_converter.py',
              "adds the count of standards and the assay window (Z' deciding over the signal over "
              "background; a stated Z' is usually from the assay-development plate and not from the reaction "
              'reported, a limit the range review accepts); no time-point judge; pmol/min/ug among the unit '
              'factors'),
             ('literature/literature_product_immunodetection_grader.py',
              'AMOUNT_BASED: a curve not used conflicts only when kcat/Km, kcat or a specific activity is '
              'stated; the count of standards is the length of the standard series'),
             ('literature/literature_product_immunodetection_criteria.py',
              "sixteen questions: four controls, the antibody's specificity, calibration tied to the claimed "
              'quantity, window and range'),
             ('literature/literature_product_immunodetection_extraction.py',
              'two series; the fold filled only as the reaction over its own control; every number above 0, '
              "Z' included"),
             ('literature/literature_product_immunodetection_record.py',
              'z_prime, signal_to_background and standard_series beside the shared rate quantities'),
             ('literature/literature_spectro_direct_converter.py',
              'the live rate these five adjust: the same consumed, enzyme-ratio, series and replicate '
              'judges, with the absorbance judge in place of the stopped questions'),
             ('literature/literature_row_contract.py',
              'WEIGHT_UNKNOWN_BY_TYPE, WEIGHT_UNKNOWN_BY_CRITERION and QUALITATIVE_LOG_RATIO of the five '
              'kinds, each with its reason'),
             ('literature/literature_leaf_extraction.py',
              'the instruction text of each of the five kinds, which keeps the look-alike fields apart and '
              'forbids computing a value')),
 'leads_to': (('literature/lessons/literature_spectro_direct_converter/convert_spectro_direct/one_steady_state_regime_for_every_live_readout_and_each_readout_adjusts_only_its_conversion.py',
               'the live rate whose judges these five keep: the share consumed, the enzyme over substrate '
               'plus Km, the series and the replicates, in full'),
              ('literature/lessons/literature_populated_grader/literature_populated_grader/the_judge_of_a_kind_makes_researched_values_gradual.py',
               'why each judged value is a researched end made gradual, and why a short count never '
               'conflicts'),
              ('literature/lessons/experimental_activity_evidence_literature_assay_grading/grade_assay/a_converter_puts_one_kind_onto_the_common_sheet_of_its_class.py',
               'how a converter combines its questions into the sheet criteria, applies quote support, and '
               'fills the effect, its variance and the empty roles'),
              ('literature/lessons/literature_row_contract/weight_unknown/how_much_an_unstated_check_counts_is_set_per_kind.py',
               'how the weight an unstated check still counts is set per kind and per criterion'),
              ('literature/lessons/literature_endpoint_colorimetric_converter/convert_endpoint_colorimetric/a_fixed_time_end_point_is_one_stated_quantity_and_each_method_varies_how_it_holds_its_control_the_whole_and_its_calibration.py',
               'the other circumstance: the same stopped readouts when the result is one end point at a '
               'fixed time and not a rate'),
              ('literature/lessons/literature_page_update/page_update/from_finalized_graders_to_scores_in_one_awaited_call.py',
               "the whole scoring of a document this converter is one step of: each kind's grader, then its "
               'converter through one table, then who was measured and what was asked, the direction by '
               'class, the rows, the score and the credit'))}
