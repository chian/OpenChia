LESSON = {'topic': 'A fixed-time end point (a share of the substrate converted, or an amount of product, at one '
          "stated time) goes onto its class's common sheet as ONE stated quantity in a fixed order, the "
          "paper's control-corrected share first; nine ways of reading it share that and differ in three "
          "adjustments: what is done with the paper's own control, with a share above the whole, and with "
          "the readout's calibration or what stands in for one",
 'use_when': 'building the form, the grader and the converter of a measurement whose result is how much of a '
             'substrate was converted, or how much product there was, at one time, when the paper may give a '
             'share, a share net of its own control, a control share, an amount with or without its volume, '
             "and a calibration whose quality must lower the result's weight gradually; or adding another "
             'way of reading such an end point to a class that already holds several, and choosing which '
             'existing reading to copy',
 'files': ('task.py', 'credit.py'),
 'with': ('convert_endpoint_colorimetric',),
 'says': 'The point. An end point is one number at one time, and several numbers in a paper can state it. '
         'The form keeps them apart, the grader records what decides how far the number can be trusted, and '
         "the converter hands the class's sheet ONE stated quantity, the first of the class order that the "
         "paper gives (select_endpoint_effect): the share net of the paper's own control, then the share as "
         'stated, then (only where the method states one) a time, then the amount of product. The net share '
         "comes first because taking the paper's own control away isolates the enzyme's part from "
         'spontaneous chemistry; the amount comes last because it depends on how much substrate and enzyme '
         'the paper loaded and has no scale of its own. A percent becomes a fraction by 0.01 and a unit '
         "becomes the anchor unit by an exact factor, so the number is the paper's. Nine readings are built "
         'this way: a colour reagent (literature_endpoint_colorimetric_*, the plainest, where this lesson '
         'lives), a second enzyme (endpoint_enzymatic_assay), gas in a closed vessel (gas_evolution), bands '
         'on a gel or plate (gel_band), a UV chromatogram (hplc_uv), a mass spectrometer (ms_quant), NMR '
         'integrals (nmr), a trace read to its plateau (optical_plateau) and a radiolabel (radiometric). How '
         'a form, a grader, a criteria file and a converter of a kind are built, and how a researched value '
         'is made gradual, is taught once in the pattern lessons this one leads to; what follows is what is '
         'particular to an end point and where the nine differ, so that a designer can choose.\n'
         "What all nine do. The form keeps the share of the test, the share of the paper's own control (no "
         'enzyme, inactive enzyme or time zero) and the net share the paper itself states as separate '
         'fields, and the model never subtracts: when the paper gives only the test and the control, the net '
         'field is unavailable. The one exception is the second-enzyme reading, whose form has no control '
         "share at all: its controls are yes or no facts only. Every stated number must be above 0, so 'no "
         "conversion' is the stated-result fact conversion_detected_above_control "
         '(gas_detected_above_control for gas) answered no and never a share of 0; the gel reading is the '
         'exception, where a stated share of 0 is a value, and its converter then fills no effect, since the '
         'strength scale is logarithmic. An amount in moles becomes a concentration only over the stated '
         'volume of the reaction (colour reagent, second enzyme, mass spectrometer, radiolabel; for gas the '
         'liquid volume, since a gas in a vessel has no concentration without it); without the volume the '
         'amount is no effect. The chromatogram, NMR and plateau readings ask the product only as a '
         'concentration, and the gel asks no amount. Only the mass spectrometer (a completion time and a '
         'ratio of completion times) and the plateau (a time to the plateau, filled as a completion time) '
         'can fill a time; for the others a time to completion belongs to the time-course kind of the class. '
         'When no quantity can be the effect, the stated-result fact goes up as the statement (detected, not '
         'detected, not stated). No reading judges how long the reaction under test ran, or the enzyme '
         "loading: a fixed time is the paper's own choice of end point, and the strength scale already reads "
         'a small conversion.\n'
         "Adjustment 1: the paper's own control. Three designs are in the code. (a) Subtract: the "
         'colour-reagent, chromatogram, NMR and radiolabel converters make the exact difference of the '
         'stated test and control shares when the paper states no net share (origin derived, the references '
         'of both quotes, the weaker of the two quote supports). A difference at or below 0 is no effect at '
         'all: neither the raw share nor the amount is put in its place, because the test is then '
         "background, and the paper's own statement decides the direction (reason "
         'conversion_not_above_the_papers_own_control; the NMR converter names it '
         'the_stated_conversion_is_not_above_the_stated_control). A difference worked out from two values '
         'has no spread of its own in the colour-reagent, chromatogram and NMR converters, whose forms keep '
         "no spread of the control; the radiolabel form asks the control's own spread, and there the "
         "variance of the difference is the sum of the two arms' variances, given only when both are stated, "
         'because the arms are independent measurements. The chromatogram converter also judges the '
         "control's share of the test (full up to 0.1, none at 1, linear, since the error of a corrected "
         'result is proportional to the share subtracted); the colour-reagent and NMR converters do not, the '
         'colour-reagent docstring saying the effect is already their difference. (b) Never subtract, judge '
         'the control as a ratio: the gas, gel, mass spectrometer and plateau converters fill the net share '
         'only when the paper states it, else the stated share, and the grader records the control against '
         'the test for the sheet: gel control over test and mass-spectrometer background share, each full up '
         'to 0.05 and 0.10 and none at 1, linear; plateau control over test and baseline signal change over '
         'test signal change, the worse of the two, full up to 0.05, none at 1; gas the net share 1 - '
         'control / test, full from 0.9, none at 0, the grader pairing a test only with a control of the '
         'same kind (the two amounts, else the two percents, since a percent hides the amount it is taken '
         'from). At a control as large as the test the criterion is conflicting, so the effect stays filled '
         'and the weight goes. The gel converter adds one rule: a net share the paper states as 0 means the '
         'test is no better than its control, and no effect is filled at all. (c) The second-enzyme reading '
         'holds no control number, so a conversion not above the control can only arrive as the stated fact. '
         'What a designer gets from each: with (a) a test no better than its control leaves no measured '
         "effect; with (b) the paper's number stands and its background criterion carries the doubt. Which "
         'to build: subtract where the reading turns the test and its control into shares of the substrate '
         'the same way, on one absolute scale (a share read off a standard curve, a share of the NMR '
         "integrals, a share of the label counted in the product): their difference is then the enzyme's own "
         'share, and a difference at or below 0 rightly leaves no effect. Hold the control as a ratio where '
         "what the paper gives for it is a signal beside the test's signal rather than a share made the same "
         'way: another lane read by densitometry, which is linear only inside a range; the no-enzyme signal '
         'change of a trace, in instrument units until a calibration makes it a share; the signal of the '
         'control sample in a mass spectrometer, whose response means an amount only through its '
         'calibration; the gas of a control vessel, stated as an amount or a percent and compared only with '
         "a test value of the same kind. A difference of two such signals is not the enzyme's share, while "
         "control / test is the share of the test's signal that the control also shows and 1 - control / "
         "test the share the enzyme can claim, read from the two numbers alone; so keep the paper's own "
         'number as the effect and let that ratio lower its weight, conflicting where the control reaches '
         'the test.\n'
         "Adjustment 2: a share above the whole. On the sheet no share exceeds 1 (the class's strength "
         'function refuses a fraction above 1), and the nine reach that in three ways. The gel, '
         'chromatogram, mass-spectrometer, NMR and radiolabel forms refuse a stated share above 100 percent '
         '(or 1 as a fraction), naming the field, and the model answers it unavailable; the NMR form holds '
         'its detection limit, a share too, to the same bound. The colour-reagent converter reads such a '
         'share as 1, the test and the control alike before they are subtracted (MAXIMUM_FRACTION), because '
         'a value just above it is read noise around complete conversion. The second-enzyme, gas and plateau '
         'converters leave it out of the effect with its reason and let the next stated quantity take its '
         'place; the gas grader also records the yield over the theoretical (the larger of the amount over '
         'the theoretical yield and the stated percent over 100) and the sheet judges it, full up to 1.1 and '
         'none at 2.0, linear, since twice the possible gas is a factor no measurement error gives and shows '
         'a source beyond the substrate; the plateau judges the test signal change over the full-conversion '
         'change, full up to 1.10, none at 1.5, one sided. The ceilings 100 and 1 are the whole substrate, '
         'fixed by definition.\n'
         'Adjustment 3: the calibration, or what stands in for one, judged gradually on the scale its error '
         "grows on. Each reading records its own numbers and the converter's judges grade them: full at a "
         'researched good value, none where the number no longer means what it claims, conflicting at or '
         "past that end where the paper's own numbers show it. Colour reagent: the product read over the top "
         'standard, full to 1, none at 3, and over the lowest, full from 1, none at 0.3, both in the log of '
         'the ratio; six standards for full agreement. Second enzyme: 1 - R squared, full to 0.01, none at '
         '0.2, in its log; five standards; the read amount over the top standard none at 4 and over the '
         "lowest none at 0.1; the second reaction's time, full from 10 min, none at 1 min in log time and "
         'never conflicting (a time is only a proxy, used when the paper does not state the reaction '
         'complete); the detection limit over the starting substrate, full to 0.05, none at 0.5, only for a '
         'stated non-detection. Gas: the amount over the calibration, none at ten times the top or a tenth '
         'of the lowest standard, in the log; over the detection limit, full from 3, none at 1, linear in 1 '
         '/ ratio, the relative noise. Chromatogram: the product over the lowest standard none at 0.1 and '
         'over the top none at 5, only the side it lies outside of; five standards; the detection limit over '
         'the substrate, full to 0.02, none at 0.5, in the log. Mass spectrometer: six levels; the read '
         'amount none at a tenth of the lowest or ten times the top standard; the amount over the floor full '
         'at 3, none at 1 times the detection limit, a stated quantification limit counted as three '
         'detection limits. NMR, which has no curve: the delay over the longest T1, full at 5, none at 1, '
         'linear in the share not recovered exp(-delay / T1), read against an assumed T1 of 5 s and never '
         'conflicting when the paper gives none; signal to noise, full at 250, none at 10, in the log; the '
         'acquisition time over the end-point time, full to 0.05, none at 1, only when the reaction was not '
         'stated stopped; the detection limit, full at 2 percent, none at 50, only for a stated '
         'non-detection. Plateau: the stated full-conversion change over the one the extinction coefficient '
         'predicts, full within a factor 1.15 either way, none at 2, in the absolute log; the highest '
         'absorbance, judged on the shortfall stray light of 1 percent gives, full at 1, none at 3. '
         "Radiolabel: the counts over the paper's blank, full from 10, none at 1, in the log (3 times gives "
         '0.48), since ten times leaves a blank known to 10 percent moving the net signal by about 1 '
         'percent. A count of standards only lowers the degree, and replicates follow the shared rule.\n'
         'Where the reading and the curve are in different terms. A sample is often diluted or quenched '
         'before it is read, so the amount in the reaction is not the amount on the curve. The '
         'colour-reagent and second-enzyme forms ask the amount as read against the curve as a field of its '
         'own (product_read_on_curve, read_amount), so their range ratio is honest and may conflict. The '
         'mass-spectrometer converter compares the stated amount with its calibration across a possible '
         'dilution, and so its range, floor and number of levels fall to degree 0 and stay supported, never '
         'conflicting: conflicting is kept for what the paper itself states or shows. The chromatogram '
         'compares as the passage states and does conflict at its far ends; its own comment calls the '
         "missing dilution field a grader gap. A designer whose form cannot get the amount in the curve's "
         'terms makes the range a weight that never conflicts, as the mass spectrometer does, or adds the '
         'field, as the colour reagent does.\n'
         "How much an unstated check counts, and the kind's evidence magnitude (the default unknown weight / "
         'the magnitude): colour reagent 0.80 / 0.9, second enzyme 0.80 / 1.0, gas 0.85 / 1.1, gel 0.75 / '
         '1.0, chromatogram 0.85 / 1.3, mass spectrometer 0.85 / 1.4, NMR 0.85 / 1.3, plateau 0.75 / 0.9, '
         'radiolabel 0.85 / 1.2. In nearly every kind the blank (background_alternatives) is weighted at or '
         'near the lowest, 0.65 to 0.75, because an unstated blank is the leading false positive of an end '
         'point; the colour reagent puts product_identity lower still (0.60, a colour names a class of '
         'product) and the plateau puts its calibration level with the blank (0.65, a signal change is in '
         'instrument units until a calibration makes it a fraction). Every judged value, weight and '
         'magnitude here is a setting inside scoring code, marked for expert review with its reason beside '
         'it: it trades how strictly a reading is graded, and no choice of an Episode turns on it. Unit '
         'factors and the ceilings of a share are fixed by definition.',
 'shows': 'from function_library.literature import literature_endpoint_colorimetric_extraction as '
          'colour_form\n'
          'from function_library.literature import literature_endpoint_hplc_uv_extraction as hplc_form\n'
          'from function_library.literature import literature_endpoint_ms_quant_record as ms_record\n'
          'from function_library.literature.literature_endpoint_colorimetric_record import UNITS as '
          'COLOUR_UNITS\n'
          'from function_library.literature.literature_endpoint_hplc_uv_record import UNITS as HPLC_UNITS\n'
          'from function_library.literature.literature_endpoint_ms_quant_grader import '
          'grade_endpoint_ms_quant\n'
          '\n'
          'def blank(form, units):\n'
          "    answer = {n: {'status': 'unavailable', 'value': None, 'unit': None, 'quote': None, 'support': "
          "None, 'reason': 'not_stated_in_passage'} for n in form.field_names()}\n"
          '    for n in answer:\n'
          '        if n not in units:\n'
          "            answer[n].pop('unit')\n"
          '    return answer\n'
          '\n'
          'def stated(value, quote):\n'
          "    return {'status': 'stated', 'value': value, 'unit': 'percent', 'quote': quote, 'support': "
          "'direct', 'reason': None}\n"
          '\n'
          "chunk = 'After 30 min the reaction was stopped; 62 percent of the substrate was converted, "
          "against 5 percent in the no-enzyme control.'\n"
          '# the form keeps the test, the control and the net share apart; the model never subtracts, so the '
          'net share is unavailable\n'
          'answer = blank(colour_form, COLOUR_UNITS)\n'
          "answer['conversion'] = stated(62.0, '62 percent of the substrate was converted')\n"
          "answer['control_conversion'] = stated(5.0, '5 percent in the no-enzyme control')\n"
          'record = colour_form.record_from_answer(colour_form.validate_answer(answer, chunk), chunk, 0, '
          "'e1', 's1', 'a1')\n"
          "assert record['quantities']['net_conversion']['status'] == 'unavailable' and "
          "record['quantities']['control_conversion']['value'] == 5.0\n"
          '# a share above the whole: the colour-reagent form lets 102 percent through (its converter reads '
          'it as 1) ...\n'
          "answer['conversion'] = stated(102.0, '62 percent of the substrate was converted')\n"
          'colour_form.validate_answer(answer, chunk)\n'
          "# ... where the chromatogram's form refuses it and the model is asked again\n"
          'answer = blank(hplc_form, HPLC_UNITS)\n'
          "answer['conversion_percent'] = stated(102.0, '62 percent of the substrate was converted')\n"
          'try:\n'
          '    hplc_form.validate_answer(answer, chunk)\n'
          'except hplc_form.ExtractionRefused as refused:\n'
          "    assert 'a_share_of_the_substrate_is_at_most_100_percent' in str(refused)\n"
          'else:\n'
          "    raise AssertionError('a share above 100 must be refused')\n"
          "# a reading that never subtracts: its grader records the control's share of the test, and the "
          'sheet judges it\n'
          "ms = {'version': 'v', 'experiment_type': 'endpoint_ms_quant', 'experiment_ref': 'e1', "
          "'source_ref': 's1', 'assertion_ref': 'a1',\n"
          "      'preparations': dict.fromkeys(('analyte_preparation_ref', 'immobilized_preparation_ref', "
          "'surface_ref', 'dataset_ref')),\n"
          "      'quantities': {n: ms_record.unavailable(ms_record.UNITS[n][0], n, 'not_stated_in_passage') "
          'for n in ms_record.QUANTITIES},\n'
          "      'spread_kind': None, 'choice_support': {'spread_kind': None}, 'facts': {n: "
          "ms_record.fact('unknown') for n in ms_record.FACTS}, 'spans': {}}\n"
          "ms['quantities']['conversion_fraction'] = ms_record.point(40.0, 'percent', 'conversion_fraction', "
          "['s1'])\n"
          "ms['quantities']['control_conversion'] = ms_record.point(48.0, 'percent', 'control_conversion', "
          "['s2'])\n"
          'graded = grade_endpoint_ms_quant(ms)\n'
          '# a control larger than the test: recorded as a ratio of 1.2, which the sheet judges conflicting; '
          'the stated share stays the effect\n'
          "assert abs(graded['native']['background_share'] - 1.2) < 1e-9\n"
          "assert graded['reasons']['signal_above_control'] == 'background_share_recorded_for_the_sheet'",
 'runs': 'python',
 'seen_in': (('literature/literature_endpoint_colorimetric_converter.py',
              'the plainest variant: _difference makes the net share from the test and the control, '
              '_fraction caps every share at MAXIMUM_FRACTION, _amount divides an amount by the reaction '
              'volume (derived, both quotes, the weaker support), and _stated_effects returns no effect at '
              'all when the difference is not above 0; JUDGES grades the curve ends (1 to 3 and 1 to 0.3 in '
              'the log) and six standards; it is the one converter of the nine that applies quote support to '
              'each member before taking the smallest degree, the others once to the combined criterion'),
             ('literature/literature_endpoint_colorimetric_grader.py',
              'two blank questions (spontaneous_reaction_control: no-enzyme or inactive-enzyme; '
              'enzyme_borne_signal: no-substrate or zero-time) because a reagent colours a product class and '
              'colour can come with the substrate, the buffer or the enzyme preparation; the curve ratios '
              'are made only when reading and end are the same kind of unit (nM or pmol)'),
             ('literature/literature_endpoint_colorimetric_criteria.py',
              'the sixteen questions in order; its only constants are two exact unit tables'),
             ('literature/literature_endpoint_colorimetric_extraction.py',
              "MEANING keeps product_read_on_curve (the amount in the curve's own terms) apart from the "
              'concentration in the reaction, and the volume of the reaction apart from that of the reagent '
              'or stop solution; no bound on a share above 100'),
             ('literature/literature_endpoint_colorimetric_record.py',
              'the sixteen quantities (three conversion fields, the control with no spread of its own), '
              'seven reagent classes kept for the reviewer and read by no criterion, fifteen facts'),
             ('literature/literature_endpoint_enzymatic_assay_converter.py',
              '_stated_effects leaves out a share above 1 (conversion_above_one_is_not_a_fraction) and an '
              'amount in moles with no reaction volume, and the next stated quantity takes over; the amount '
              'keeps its own origin and quotes; JUDGES grades 1 - R squared, five standards, the read '
              "position (none at 4 and 0.1), the second reaction's time and a non-detection's limit"),
             ('literature/literature_endpoint_enzymatic_assay_grader.py',
              'a read amount the paper states outside the series is conflicting before any number; the '
              'completion fact decides before the incubation time, which is recorded only as a proxy; six '
              'numbers recorded'),
             ('literature/literature_endpoint_enzymatic_assay_criteria.py',
              'seventeen questions grouped by the calibration through the second enzyme, the second reaction '
              '(specificity, completion), the blank of the first enzyme, the two reactions in time, and a '
              'non-detection'),
             ('literature/literature_endpoint_enzymatic_assay_extraction.py',
              'two reactions, two times: endpoint_time of the first and second_enzyme_incubation of the '
              'second; an R squared above 1 refused, not read as a percent; no bound on a share above 100'),
             ('literature/literature_endpoint_enzymatic_assay_record.py',
              'the one form of the nine with no control share: the three controls are facts only; '
              'read_amount is the analyte as read against the series, after any dilution'),
             ('literature/literature_endpoint_gas_evolution_converter.py',
              'never subtracts; an amount is an effect only over the stated liquid volume (derived, both '
              "quotes, the amount's own support); a percent above 100 is left out; dissolved_gas serves "
              'matrix_interference and not the denominator; JUDGES grades the control as a net share, the '
              'calibration, the detection margin and the yield over the theoretical'),
             ('literature/literature_endpoint_gas_evolution_grader.py',
              'every amount is put in nmol before a ratio; a test is paired with a control of the same kind '
              'only; the yield is the larger of two ratios, so a percent above 100 is recorded as a ratio '
              'above 1'),
             ('literature/literature_endpoint_gas_evolution_criteria.py',
              'eighteen questions, each named by the false reading it catches (gas without the enzyme, a gas '
              'that is not the named one, a reading that is not a true amount, a wrong denominator); the '
              'species and the readout are recorded choices no question reads'),
             ('literature/literature_endpoint_gas_evolution_extraction.py',
              'test and control each as a percent and as an amount; headspace and liquid volume kept apart; '
              'a percent above 100 accepted and recorded as stated'),
             ('literature/literature_endpoint_gas_evolution_record.py',
              'a gas reading needs the vessel: theoretical yield, headspace and liquid volume, calibration '
              'ends and detection limit as fields; anaerobic technique and the headspace ratio deliberately '
              'not asked'),
             ('literature/literature_endpoint_gel_band_converter.py',
              'never subtracts and has no amount; a share stated as 0 is no effect, a net share stated as 0 '
              'fills no effect at all; JUDGES grades the control lane over the test lane (0.05 to 1, '
              'linear); no measurement_identity or matrix_interference, a purified-enzyme lane having none '
              'of its own'),
             ('literature/literature_endpoint_gel_band_grader.py',
              'a band is known only by where it runs, so the questions are the lanes that say what made it; '
              'the linear range of densitometry is a fact, not a number; the test and control shares are '
              'recorded as fractions'),
             ('literature/literature_endpoint_gel_band_criteria.py',
              'twelve questions; PERCENT_PER_FRACTION the one constant'),
             ('literature/literature_endpoint_gel_band_extraction.py',
              'the one form where a share may be a stated 0 (refused only below 0 and above the whole); '
              'three control lanes are three facts'),
             ('literature/literature_endpoint_gel_band_record.py',
              'seven quantities and no amount; fraction_defined_over kept for the reviewer while the '
              'question reads the fact fraction_from_same_lane_bands'),
             ('literature/literature_endpoint_hplc_uv_converter.py',
              'subtracts (a derived difference has no variance even when a spread of the raw share is '
              "stated) and also judges the control's share of the test; the curve's far ends (0.1 and 5) and "
              'the detection limit over the substrate are conflicting at their zero ends, its comment '
              'calling the unrecorded dilution a grader gap'),
             ('literature/literature_endpoint_hplc_uv_grader.py',
              'four questions answered either of two ways (controls, identity, denominator, matrix-matched '
              'calibration); the control share recorded only when both raw shares are stated'),
             ('literature/literature_endpoint_hplc_uv_criteria.py', 'seventeen questions; no constant'),
             ('literature/literature_endpoint_hplc_uv_extraction.py',
              'SHARES and SHARE_MAXIMUM refuse a share above 100; a replicate reaction kept apart from '
              'repeated injections of one sample'),
             ('literature/literature_endpoint_hplc_uv_record.py',
              'the product only as a concentration; injection_replicates and enzyme_concentration recorded '
              'and read by no question'),
             ('literature/literature_endpoint_ms_quant_converter.py',
              'never subtracts; five effect quantities including a completion time and a ratio of completion '
              'times; an amount over the reaction volume is derived with the weaker support; range, floor '
              'and levels never conflict, because the stated amount may be in the reaction while the '
              'standards are in the diluted, quenched sample'),
             ('literature/literature_endpoint_ms_quant_grader.py',
              'product identity by any of an authentic standard, MS/MS or an accurate mass; the calibration '
              'ratios made only when all three are concentrations, an amount in moles never compared with a '
              'calibration range'),
             ('literature/literature_endpoint_ms_quant_criteria.py',
              'sixteen questions and two exact unit tables'),
             ('literature/literature_endpoint_ms_quant_extraction.py',
              'SHARES and WHOLE refuse a share above the whole; a completion time and a time ratio kept '
              'apart'),
             ('literature/literature_endpoint_ms_quant_record.py',
              'twenty quantities: quantification and detection limits, calibration ends and levels, the '
              'control share with no spread'),
             ('literature/literature_endpoint_nmr_converter.py',
              'subtracts; the raw share is used only when no control share is stated, and it is the only '
              'quantity given a variance; no curve, so relaxation, noise, the acquisition window and a '
              "non-detection's limit are judged instead; the record holds no nucleus, so the one assumed T1 "
              'of 5 s (TYPICAL_T1_S) serves every nucleus, lenient for 13C and formate and strict for '
              'sugars; signal to noise serves calibration_applicability, not variance_correspondence'),
             ('literature/literature_endpoint_nmr_grader.py',
              'a stated quantitative acquisition does not outrank a delay that is given; the denominator is '
              'supported by any one of three facts and conflicting only when all three are no'),
             ('literature/literature_endpoint_nmr_criteria.py', 'thirteen questions; only exact unit tables'),
             ('literature/literature_endpoint_nmr_extraction.py',
              'WHOLE bounds four shares, the detection limit among them; three times (end point, '
              'acquisition, delay) and the longest T1 kept apart'),
             ('literature/literature_endpoint_nmr_record.py',
              'twelve quantities; the product only as a concentration against an internal standard; no '
              'spread of the control or the net share'),
             ('literature/literature_endpoint_optical_plateau_converter.py',
              'never subtracts; a share above 1 is left out '
              '(conversion_above_complete_conversion_is_not_an_effect); the time to the plateau can be the '
              'effect; JUDGES grades the baseline, the calibration agreement, the full scale and the highest '
              'absorbance; with no effect and no stated result it passes no statement at all, where the '
              "others pass 'not stated'"),
             ('literature/literature_endpoint_optical_plateau_grader.py',
              'full_over_expected is worked out only when the full-conversion change is in absorbance and '
              'all four numbers are given; a linear-range fact stated no is conflicting whatever the '
              'absorbance'),
             ('literature/literature_endpoint_optical_plateau_criteria.py',
              'sixteen questions; a plateau and a calibration asked apart, since a signal that stopped '
              'changing is also where an enzyme died or an equilibrium lies'),
             ('literature/literature_endpoint_optical_plateau_extraction.py',
              'three signal changes (test, baseline, full conversion) kept as three fields; no bound on a '
              'share above 100'),
             ('literature/literature_endpoint_optical_plateau_record.py',
              'the extinction coefficient, path length and wavelength that turn a signal change into a '
              'share'),
             ('literature/literature_endpoint_radiometric_converter.py',
              'subtracts, and gives the difference the summed variance of its two arms when both spreads are '
              'stated; the raw share is offered only when neither a net nor a control share is stated, which '
              "chooses as the class order would; an amount over the reaction volume keeps the amount's "
              'origin; JUDGES grades the counts over the blank'),
             ('literature/literature_endpoint_radiometric_grader.py',
              'two blank questions (spontaneous conversion; substrate carried into the product fraction by '
              'the separation); the specific radioactivity is not applicable when no amount is stated, a '
              'share being a ratio of counts'),
             ('literature/literature_endpoint_radiometric_criteria.py', 'fourteen questions; no constant'),
             ('literature/literature_endpoint_radiometric_extraction.py',
              'LARGEST_SHARE refuses a share above its whole; test and blank counts in one counting unit; a '
              'specific radioactivity kept apart from the total radioactivity added'),
             ('literature/literature_endpoint_radiometric_record.py',
              'the only form of the nine with a spread for the control share; label isotope and separation '
              'method kept as choices'),
             ('literature/literature_endpoint_conversion_direction.py',
              'select_endpoint_effect takes the first stated quantity of the class order; endpoint_strength '
              'reads it on its own scale and refuses a fraction above 1'),
             ('literature/literature_row_contract.py',
              'ENDPOINT_EFFECT_ORDER, the strength anchors, and for each kind WEIGHT_UNKNOWN_BY_TYPE, '
              'WEIGHT_UNKNOWN_BY_CRITERION and QUALITATIVE_LOG_RATIO with their reasons'),
             ('literature/literature_leaf_extraction.py',
              'ENDPOINT_*_INSTRUCTIONS: each reading described to the model, with the rule never to work a '
              'value out of other numbers')),
 'leads_to': (('literature/lessons/literature_direction/direction_and_ratio/a_measured_result_supports_by_where_its_best_determined_quantity_sits_on_its_own_scale_and_only_a_stated_non_detection_opposes.py',
               "the class order every one of the nine takes its effect by, and how the effect's strength is "
               'read'),
              ('literature/lessons/experimental_activity_evidence_literature_assay_grading/grade_assay/a_converter_puts_one_kind_onto_the_common_sheet_of_its_class.py',
               'the pattern of every converter: criteria map, combining rule, variance rules, the roles left '
               'empty'),
              ('literature/lessons/literature_populated_grader/literature_populated_grader/the_judge_of_a_kind_makes_researched_values_gradual.py',
               'the pattern of the judges and the questions asked of each researched value'),
              ('literature/lessons/literature_row_contract/weight_unknown/how_much_an_unstated_check_counts_is_set_per_kind.py',
               'how the unknown weights above are set'),
              ('literature/lessons/literature_endpoint_time_course_completion_converter/convert_endpoint_time_course_completion/a_time_to_completion_counts_only_as_an_exact_time_or_a_ratio_of_like_arms_and_is_judged_on_its_grid_its_loadings_and_its_count.py',
               'the time-course kind of the same class, which takes a time to completion where these nine '
               'take a share or an amount'),
              ('literature/lessons/literature_page_update/page_update/from_finalized_graders_to_scores_in_one_awaited_call.py',
               "the whole scoring of a document this converter is one step of: each kind's grader, then its "
               'converter through one table, then who was measured and what was asked, the direction by '
               'class, the rows, the score and the credit'),
              ('episodes/lessons/gene_annotation/build_each_part_for_the_decision_it_serves.py',
               'step 2 of it, taking each piece in the form its source gives it: the reason the control is '
               'subtracted in one reading and held as a ratio in another'))}
