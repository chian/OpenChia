LESSON = {'topic': 'A measured result supports a claim by where its one best-determined stated quantity sits between '
          "the two ends of that quantity's own scale, lowered by its stated uncertainty, and never opposes; "
          'only a stated non-detection opposes, and each class of evidence adjusts which quantity is read, '
          'which way is stronger and where the ends lie',
 'use_when': 'turning one experimental result into a direction (for, against, neither, unknown) and a size '
             'for a claim, where the result may be a measured number, only a sentence, or silence; grading a '
             'number by degree on a scale instead of passing or failing it at a cut; choosing one number '
             'when a source states the same result in several forms; setting the ends of a scale per method '
             'or per quantity; deciding whether a value past a physical limit is refused or read at the top; '
             'making sure a weak, missing or doubtful result is never counted against the claim',
 'files': ('credit.py', 'task.py'),
 'with': ('strength',),
 'seen_in': (('literature/literature_direction.py',
              'the plain form, for binding constants: one constant per method and the ends kept per method; '
              'the words-only path (_qualitative), the unknown path, the effect support (_effect_support) '
              'and the check of what is returned (_check_output), which every other class calls'),
             ('literature/literature_activity_direction.py',
              'rates, larger stronger, ends per quantity; the one class whose function takes a second '
              "argument, the enzyme's molar mass, because specific_activity_ends works the ends of a rate "
              'per mass out of the turnover ends; select_activity_effect: kcat/Km, kcat, specific activity, '
              "fold over the paper's own control"),
             ('literature/literature_transport_response_direction.py',
              'transport, ends per quantity; the Km is stronger when smaller; transport_quantity tells the '
              "two quantities of the record kind 'transport_rate' apart by the effect's unit; "
              'select_transport_effect has six places, the Km first'),
             ('literature/literature_endpoint_conversion_direction.py',
              'conversion at an end point, ends per quantity; the completion time is stronger when smaller; '
              "an anchor that holds a 'maximum' refuses a fraction above 1; select_endpoint_effect: net "
              'fraction, raw fraction, time ratio, time, amount'),
             ('literature/literature_product_distribution_direction.py',
              'the share of the claimed product, ends per quantity, the ratio ends being the fraction ends '
              "carried through r = f / (1 - f); a quantity in the unit 'fraction' refuses a value above 1; "
              'the kind is the anchor key itself, with no map between them; the effect is always read for '
              'the claimed product: its share, a ratio with it in the numerator, an equilibrium ratio with '
              'it on the product side'),
             ('literature/literature_reaction_coupling_direction.py',
              'the link between two amounts of one reaction, ends per quantity; a productive fraction above '
              '1 is read at the strong end and not refused; a balance residual has no anchors; '
              'select_coupling_effect: the productive fraction before the coefficient-free ratio'),
             ('literature/literature_row_contract.py',
              'QUANTITATIVE_STRENGTH (the formula), QUANTITATIVE_STRENGTH_ANCHORS (per method), ACTIVITY_, '
              'TRANSPORT_, ENDPOINT_, PRODUCT_DISTRIBUTION_ and COUPLING_STRENGTH_ANCHORS (per quantity), '
              "each class's EFFECT_ORDER and QUANTITY_OF_KIND, QUALITATIVE_LOG_RATIO (each method's "
              'ceiling), STATED_ONLY_STRENGTH with stated_strength and OBSERVATION_RESULT_TYPES, '
              'SUPPORT_FACTORS; every end and every order has its reason in the comment beside it. The ends '
              'live here, on the scoring side, and in no grader or converter, which hand over only the '
              "stated value in the anchor's unit; TRANSPORT_KIND_OF_QUANTITY gives a transport converter the "
              'record kind of the quantity it chose'),
             ('literature/literature_page_update.py',
              '_results_of_grader: the class of the experiment picks the function, called only for a result '
              "on the claim's row; the activity class is handed converted['enzyme_mass_g_per_mol']"),
             ('literature/literature_*_converter.py',
              "where the effect is filled: in the anchor's own unit by exact factors, its kind named in "
              'quantity_kind, with direction_field_support. Most converters of the five measuring classes '
              "offer the class's select_*_effect only the quantities their method can state, so a method's "
              "effect is the first of its own in the class's order; the binding converters report one "
              'constant, and a few others (the chiral distribution converter, the cofactor, '
              'electron-balance, isotope-label and mass-balance coupling converters) state one quantity or '
              "name its kind themselves. The distribution converters' forms refuse a share that is not above "
              "0, so 'not detected' is the fact; the radiometric, colorimetric and HPLC end-point converters "
              "fill no effect when the net conversion is at or under the paper's own control")),
 'leads_to': [('literature/lessons/literature_row/merge_row/results_of_one_kind_become_one_row_where_evidence_resting_on_one_thing_counts_once.py',
               'what is done with the direction next: each result counts its log ratio times its weight and '
               'effect support on its row'),
              ('literature/lessons/literature_resolution/criterion_resolution/one_verdict_read_as_weight_for_the_score_and_as_resolution_for_credit.py',
               'the other half of a result: the quality verdicts, which lower its weight and never touch its '
               'direction'),
              ('literature/lessons/experimental_activity_evidence_literature_assay_grading/grade_assay/a_converter_puts_one_kind_onto_the_common_sheet_of_its_class.py',
               "the converter that fills what this reads: the effect in the anchor's unit, the support of "
               'the field that fixed it, and the stated fact when no effect is stated'),
              ('literature/lessons/literature_page_update/page_update/from_finalized_graders_to_scores_in_one_awaited_call.py',
               'why the direction function is chosen by class and not by kind, and what is settled about the '
               'target before a direction is worked out at all'),
              ('literature/lessons/literature_pulldown_converter/convert_pulldown/a_result_that_is_an_observation_fills_no_effect_and_travels_beside_the_sheet_at_its_full_value.py',
               'a method whose own result is a yes or no observation, and so keeps its full value in words')],
 'says': 'The point. One result gives {direction, log_ratio, effect_support}. A measured number supports by '
         'how strong it is on its own scale and can fall no lower than neutral; a sentence in words supports '
         'or opposes at a fixed low value; silence is unknown. So the only thing that opposes a claim is the '
         'paper stating that it looked and saw nothing. Six functions do this, one for each class of '
         'evidence, and they share the whole design; what each class adjusts is which quantity is read, '
         'which way is stronger, where the ends of the scale lie and what happens past a physical limit.\n'
         'What all six do. (1) A measured effect: its position on the log10 scale between the two ends, p = '
         '(log10 e - log10 noise_end) / (log10 strong_end - log10 noise_end), clipped to 0..1, then the '
         'strength s = (3p^2 - 2p^3) / (1 + r^2), with r = sqrt(variance) / e the relative uncertainty (0 '
         "when none is stated). s > 0 supports with log_ratio = the method's ceiling (QUALITATIVE_LOG_RATIO) "
         'times s; s exactly 0 is neutral with log_ratio exactly 0.0. A number beyond the strong end sits at '
         '1; a number beyond the noise end sits at 0, never below. (2) No effect but a statement: detected '
         'supports and not detected opposes, both at the ceiling times stated_strength. (3) Neither: unknown '
         'with null numbers. effect_support is the factor of the support word of the field that fixed the '
         'direction (direct 1.0, implied 0.7, about something else 0.3), required whenever the direction is '
         'known, with no default. The five class functions hand cases (2) and (3) unchanged to '
         'direction_and_ratio and check what they return with its _check_output, so words and silence are '
         'read in one place for every class. An effect must be a positive, finite point value in the '
         "anchor's own unit and a variance a positive point in that unit squared; nothing is converted here, "
         'and anything else is an error of the converter that filled it and raises. Because zero is not a '
         'positive value, a measured zero is never an effect: a paper that saw nothing above its own control '
         'or detection limit reaches here as a stated non-detection, which is the opposing path.\n'
         'Why it is built so. The two ends are the ends of a gray scale, never thresholds: no value between '
         'them is called good or bad, so a measurement counts by degree and no cut turns it into a pass or a '
         'fail. The claim is not an argument: a claim names molecules only and carries no physical '
         'prediction or threshold, so the scale comes from the measurement and its method, and whether the '
         "result is on the claim's target and tested its question is settled before this is called. A stated "
         'spread lowers the strength without refusing the number (a spread as large as the value halves it). '
         "The controls, blanks, regimes and every other quality check of the sheet lower the result's weight "
         'and never its direction, so a doubt about an assay can never make a measured number count against '
         'the claim; a missing result and a weak number are never opposition either. A result stated in '
         'words alone says nothing of where on the scale the effect sits, so for a method that can measure '
         "it counts STATED_ONLY_STRENGTH = 0.25 of the method's ceiling; 0.25 keeps the bare sentence of the "
         'strongest method (1.5 x 0.25 = 0.375) under the observed result of the weakest (0.4), and a '
         'measured surface-binding constant outweighs that sentence whenever it is tighter than about 11 uM. '
         'A method whose own result is a yes or no observation keeps its full ceiling in words, because '
         'there the observation is the measurement: pulldown, two-hybrid, proximity labelling, proximity '
         'ligation and colocalization in binding, and the in-gel activity stain (OBSERVATION_RESULT_TYPES) '
         'inside the rate class.\n'
         'Adjustment 1, where the ends live. For binding constants every converter reports one constant, and '
         'the ends are set per method, because methods resolve different ranges: surface binding from 1e6 to '
         '1 nM, direct calorimetry from 1e5 to 10 nM. For the other five classes the ends are set per '
         'quantity and every method of the class shares them, because a kcat, a Km, a fraction converted or '
         'a coupling fraction means the same in every assay; methods then differ only in their ceiling. A '
         'designer sets ends per method when the effect is one constant whose resolvable range depends on '
         "the instrument, and per quantity when the quantity's meaning does not.\n"
         'Adjustment 2, one effect among several stated. A class whose result can be stated in several '
         'quantities has a select_*_effect: the first quantity of a fixed order whose operand is a point '
         'value is the effect; a bound or a range is passed over; the others are not combined with it: one '
         'quantity carries the result. Each order is the order of what the number depends on that the paper '
         'may not have established, with its reasons in the contract: rates kcat/Km (two fitted constants at '
         'low substrate), kcat (needs the active-site amount and saturation), specific activity (counts '
         "inactive protein, one substrate concentration), fold over the paper's own control (that control "
         'differs between papers); transport the Km (intensive, needs no amount and shows a saturable '
         'signal), turnover, unitary conductance, charge rate (driving force not removed), fold over '
         'control, rate per mass (depends on expression, substrate and normalizer); end point the fraction '
         'net of the control, the raw fraction (holds spontaneous conversion), the ratio of completion '
         "times, a bare time, an amount (depends on loading); product distribution the claimed product's "
         'fraction, the same as a ratio (its numerator must be right), then the two equilibrium forms (an '
         'equilibrium is the same with any catalyst or none); coupling the productive fraction (it carries '
         "the reaction's own coefficient) before the bare ratio. The converter makes the choice from what "
         'the paper states; no Episode decides it. A new class needs its own order with its own reasons.\n'
         'Adjustment 3, which way is stronger. One formula serves both senses: where smaller is stronger the '
         'noise end is the larger number, so p still runs from 0 to 1. Smaller is stronger for binding '
         'constants, the transport Km (10 mM to 1 uM) and the completion time (1440 to 1 minute); larger for '
         "everything else. A fold over the paper's own control or reference has 1 as its noise end (activity "
         '1 to 1e3, the practical dynamic range of most activity assays; transport 1 to 30, where the '
         'control holds about 3 percent of the signal and no longer limits the reading; the end-point time '
         'ratio 1 to 1e3, the practical range of a time comparison), so a fold at or under 1 is neutral, '
         'never opposition.\n'
         'Adjustment 4, past a physical limit. Most quantities have none and a value past the strong end '
         "simply sits at 1. The end-point fractions carry a 'maximum' of 1 and the product-distribution "
         'fractions are checked against 1: a value above it raises, because a fraction converted or a share '
         "above the whole can only be a converter's error. The coupling productive fraction is also 0..1 by "
         'definition, but a value above 1 is read at the strong end, because whether a reported link exceeds '
         'the stoichiometric bound is a question about the measurement, which the stoichiometry and '
         'matched-window criteria answer by lowering the weight. A designer refuses where a value past the '
         'limit cannot be a real report, and reads it at the top where it is a real report whose doubt a '
         'criterion already weighs.\n'
         'Adjustment 5, ends worked out rather than set. A specific activity (U/mg) has no ends of its own: '
         "they are the kcat ends times 60 s per minute times 1000 umol per mmol, divided by the enzyme's "
         'molar mass, the mass the record states or else a 50 kDa reference, so the same U/mg is a stronger '
         'rate for a heavier enzyme (0.012 to 120 U/mg at 50 kDa). That is why the rate class alone is '
         'handed the molar mass. The product-distribution ratio ends are the fraction ends carried through r '
         '= f / (1 - f), so the two forms meet at both ends, but between them the fraction is read on log f '
         'and the ratio on log r: a share of 0.5 grades about 0.95 and the equal ratio 1 about 0.75. The '
         'transport charge-rate ends are the conductance ends read at 100 mV, so the two channel scales '
         'agree, and the activity ends of kcat and kcat/Km are chosen so that a median natural enzyme sits '
         'at p = 0.75 on both scales. The two coupling scales are not matched: the ratio with no coefficient '
         'has 1 (one product per partner, the usual coefficient) as its top, against 0.9 for the productive '
         'fraction, so a reaction that takes two partners per product reads 0.5 at full coupling and sits at '
         'p = 0.85, a small loss and the reason that ratio ranks second. Some quantities get no scale: a '
         'coupling balance residual is an amount, and amounts have no common scale, so a converter states a '
         'closure as a productive fraction instead. The equilibrium forms keep entries of their own, with '
         'the same ends as the product forms, so they can be tuned apart; that an equilibrium does not show '
         'this enzyme made the product is carried by the attribution criterion, through the weight.\n'
         'The ends, noise end first. The noise end is where a value cannot be told from background, the '
         "method's floor or chemistry without the enzyme; the strong end is the strong end of real systems "
         'or the most the method resolves. Rates: kcat/Km 1e2 to 1e6 M^-1 s^-1 and kcat 1e-2 to 1e2 s^-1 '
         '(promiscuous activity to the upper quartile of natural enzymes). Transport: Km 1e4 to 1 uM (a Km '
         'of 10 mM is not told from linear uptake), turnover 1e-2 to 1e2 s^-1, unitary conductance 1 to 100 '
         'pS (1 pS is about the least a single-channel recording resolves), charge rate 6e5 to 6e7 per s, '
         'rate per mass 1e-3 to 10 nmol/min/mg (weak evidence). End point: the net fraction 0.02 to 0.9, the '
         'raw fraction 0.05 to 0.9 (its noise end is higher because it still holds spontaneous conversion), '
         'the amount 1 to 1000 uM (the weakest scale, as it depends on what was loaded). Product '
         'distribution: a fraction 0.01 (the smallest component an ordinary mixture analysis quantifies) to '
         '0.9 (beyond it a share speaks of selectivity, not of whether this product is made), a ratio 0.01 '
         'to 9. Coupling: the productive fraction 0.01 to 0.9, the coefficient-free ratio 0.01 to 1.\n'
         'Fixed numbers. The ends of every scale, the ceilings of the methods (0.4 for a two-hybrid growth '
         'to 1.5 for surface binding, calorimetry or proteoliposome transport), STATED_ONLY_STRENGTH, the 50 '
         'kDa reference mass and the orders are settings of automatic scoring, kept in the contract beside '
         'their reasons and marked for an expert to confirm. 60 and 1000 are fixed by the definition of the '
         'unit. The smooth step and the 1 / (1 + r^2) damping are the shape of the scale. No decision of an '
         'Episode turns on any of them.',
 'shows': 'from function_library.literature.literature_direction import direction_and_ratio\n'
          'from function_library.literature.literature_activity_direction import '
          'activity_direction_and_ratio, specific_activity_ends\n'
          'from function_library.literature.literature_transport_response_direction import '
          'transport_direction_and_ratio\n'
          'from function_library.literature.literature_reaction_coupling_direction import '
          'coupling_direction_and_ratio\n'
          'from function_library.literature.literature_endpoint_conversion_direction import '
          'endpoint_strength\n'
          'from function_library.literature.literature_product_distribution_direction import '
          'product_distribution_strength\n'
          '\n'
          'def converted(kind_of_test, value, unit, kind=None, variance=None):\n'
          "    return {'experiment_type': kind_of_test, 'direction_field_support': 'direct',\n"
          "            'extraction': {'quantity_kind': kind, 'quantities': {\n"
          "                'effect': {'status': 'point', 'unit': unit, 'value': value}, 'effect_variance': "
          'variance}}}\n'
          '\n'
          '# binding constants: ends per method, smaller is stronger; 1 uM sits half way on the '
          'surface-binding scale (1e6 nM to 1 nM)\n'
          "assert direction_and_ratio(converted('spr', 1000.0, 'nM')) == {'direction': 'supports', "
          "'log_ratio': 0.75, 'effect_support': 1.0}\n"
          '# a spread as large as the value halves the strength\n'
          "noisy = direction_and_ratio(converted('spr', 1000.0, 'nM', variance={'status': 'point', 'unit': "
          "'nM_squared', 'value': 1e6}))\n"
          "assert abs(noisy['log_ratio'] - 0.375) < 1e-9\n"
          "# only a stated non-detection opposes, at a quarter of the method's value; nothing stated is "
          'unknown\n'
          "words = {'experiment_type': 'spr', 'direction_field_support': 'direct', 'extraction': "
          "{'quantities': {'effect': None}},\n"
          "         'qualitative_effect': {'statement': 'interaction_not_detected'}}\n"
          "assert direction_and_ratio(words) == {'direction': 'opposes', 'log_ratio': 0.375, "
          "'effect_support': 1.0}\n"
          "words['qualitative_effect'] = {'statement': 'interaction_not_stated'}\n"
          "assert direction_and_ratio(words)['direction'] == 'unknown'\n"
          '\n'
          '# a rate: ends per quantity, larger is stronger, and a rate far under its noise end is neutral, '
          'never opposing\n'
          "assert abs(activity_direction_and_ratio(converted('radiometric', 1.0, 's^-1', "
          "'turnover'))['log_ratio'] - 0.65) < 1e-9\n"
          "assert activity_direction_and_ratio(converted('radiometric', 1e-6, 's^-1', "
          "'turnover'))['direction'] == 'neutral'\n"
          '# a rate per mass borrows the turnover ends through the molar mass: 50 kDa when none is stated\n'
          'noise, strong = specific_activity_ends(None)\n'
          'assert abs(noise - 0.012) < 1e-9 and abs(specific_activity_ends(25000.0)[1] - 2 * strong) < 1e-9\n'
          '\n'
          '# a transport Km runs the other way: 100 uM sits half way between 10 mM and 1 uM\n'
          "km = transport_direction_and_ratio(converted('transport_proteoliposome_tracer', 100.0, 'uM', "
          "'transport_parameter'))\n"
          "assert km['direction'] == 'supports' and abs(km['log_ratio'] - 0.75) < 1e-9\n"
          '\n'
          '# past a physical limit: a coupling fraction above 1 is read at the strong end, a converted '
          'fraction above 1 is refused\n'
          "past = coupling_direction_and_ratio(converted('coupling_oxygen_product', 1.4, 'fraction', "
          "'productive_fraction'))\n"
          "assert past['log_ratio'] == coupling_direction_and_ratio(converted('coupling_oxygen_product', "
          "0.9, 'fraction', 'productive_fraction'))['log_ratio']\n"
          'try:\n'
          "    endpoint_strength('conversion_fraction', {'status': 'point', 'unit': 'fraction', 'value': "
          '1.2}, None)\n'
          'except ValueError:\n'
          '    pass\n'
          'else:\n'
          "    raise AssertionError('a fraction above 1 is refused')\n"
          '\n'
          '# a share and the equal ratio meet at both ends but not between them\n'
          "share = product_distribution_strength('product_fraction', {'status': 'point', 'unit': 'fraction', "
          "'value': 0.5}, None)\n"
          "ratio = product_distribution_strength('product_fraction_ratio', {'status': 'point', 'unit': "
          "'dimensionless', 'value': 1.0}, None)\n"
          'assert abs(share - 0.953) < 1e-3 and abs(ratio - 0.754) < 1e-3\n',
 'runs': 'python'}
