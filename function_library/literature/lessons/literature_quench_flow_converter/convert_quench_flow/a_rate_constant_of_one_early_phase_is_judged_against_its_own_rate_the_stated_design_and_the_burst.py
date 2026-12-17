LESSON = {'topic': 'A rate constant of one phase taken from the first milliseconds, whether from separately quenched '
          "samples or from a signal followed after mixing, is judged against the paper's own numbers: the "
          'times it was seen at against the rate constant, the enzyme and substrate against the stated '
          'design, the burst against the enzyme; and on the shared rate sheet the steady-state turnover '
          "comes first and the step's rate constant only when nothing better is stated",
 'use_when': 'building the record, questions, grader and judge of a method that reports the rate constant of '
             'one fast phase (a burst, a single turnover, an observed rate constant) and, sometimes, the '
             "steady-state rate after it, where how much the number means depends on ratios the paper's own "
             'numbers give (how much of the phase was over before it was first seen, how much enzyme was in '
             'excess, how much of the enzyme made the burst) and a window fixed in absolute time would be '
             "wrong because the right window moves with the rate; and choosing between two such methods' "
             'adjustments: discrete samples against a continuous trace, a small burst as a weaker result or '
             'as a result against, one design judged or two',
 'files': ('task.py', 'credit.py'),
 'seen_in': (('literature/literature_quench_flow_converter.py',
              'the plainest variant: JUDGES with _judge_time_range and _completed (the share done at the '
              'first and the last sample), _judge_ratio (both designs), _judge_burst (never conflicting), '
              '_judge_time_points; EFFECT_SOURCES (turnover, then chemical_rate_constant) and RATE_FACTORS; '
              'the range review in the docstring gives each constant its reason'),
             ('literature/literature_stopped_flow_converter.py',
              'the variant for a followed signal: _judge_dead_time with _share_seen (only the start of the '
              'phase is lost), _judge_enzyme_excess on the log of E / S, _judge_burst conflicting at its far '
              'end, _judge_series on the fractional saturation S / (S + K) with the count, _judge_shots; '
              'EFFECT_SOURCES and UNIT_FACTORS put kcat/Km first, then the three rates per enzyme; '
              'CRITERIA_MAP selects neither calibration_applicability nor matrix_interference; the '
              "docstring's list of what is not judged (the size of the rate constant is the effect, the fit "
              'error of k_obs is the spread and enters the variance)'),
             ('literature/literature_quench_flow_grader.py',
              '_time_range records the rate constant times the shortest and the longest time; '
              '_enzyme_substrate_ratio needs exactly one of two stated designs; _burst_stoichiometry is '
              'not_applicable under a single turnover and forms the amplitude per enzyme only under a stated '
              'multiple turnover'),
             ('literature/literature_stopped_flow_grader.py',
              '_dead_time_coverage records the dead time against the larger of the single-turnover and '
              'observed rate constants; _enzyme_excess reads one fact (no is multiple turnover, not '
              'applicable; yes with a concentration missing is supported by the statement); _burst_amplitude '
              'forms the burst per site under any design; _spontaneous_reaction_control takes either of two '
              'controls'),
             ('literature/literature_quench_flow_criteria.py',
              'the fifteen questions, among them the zero-time control, the quench test, enzyme dependence '
              'and the product standard; the two exact unit tables'),
             ('literature/literature_stopped_flow_criteria.py',
              'the thirteen questions, among them the phase assigned to the chemical step, the enzyme-only '
              'signal, the substrate series and the shots; the exact unit tables and the spelling of an '
              'amount per active site'),
             ('literature/literature_quench_flow_record.py',
              'two rate quantities each with its spread, the burst as a concentration and as a ratio per '
              'enzyme, the shortest and longest time and their count, two design facts, '
              'product_formed_above_control, and detection_method kept for the record only'),
             ('literature/literature_stopped_flow_record.py',
              'four rate quantities each with its spread, one burst field whose unit says per site or '
              'concentration, the half-saturation concentration, the concentration_series, the dead time, '
              'the shots, one design fact, activity_detected_above_control; no extinction coefficient'),
             ('literature/literature_quench_flow_extraction.py',
              'MEANING keeps the two rates, the two burst fields, the two times and the three checks of the '
              'quench apart; every number above zero'),
             ('literature/literature_stopped_flow_extraction.py',
              'MEANING keeps the four rates, kcat/Km against a binding on-rate, the largest k_obs, the '
              'half-saturation, the one concentration and the series, and the shots against the replicates '
              'apart; an empty series is refused'),
             ('literature/literature_leaf_extraction.py',
              'QUENCH_FLOW_INSTRUCTIONS and STOPPED_FLOW_INSTRUCTIONS: concentrations after mixing; nothing '
              'worked out when the form is filled (no burst per enzyme or per site, no rate constant from a '
              'half-time, no count from a list of times, no kcat/Km from a rate constant and a '
              'half-saturation)'),
             ('literature/literature_row_contract.py',
              'WEIGHT_UNKNOWN_BY_TYPE, WEIGHT_UNKNOWN_BY_CRITERION and QUALITATIVE_LOG_RATIO for quench_flow '
              'and stopped_flow, each with its reason beside it'),
             ('literature/literature_spectro_direct_converter.py',
              'the steady-state slope both were built from: no phase to assign and no window against a rate '
              'constant')),
 'shows': 'from function_library.literature import literature_quench_flow_record as qr\n'
          'from function_library.literature import literature_stopped_flow_record as sr\n'
          'from function_library.literature.literature_quench_flow_grader import grade_quench_flow\n'
          'from function_library.literature.literature_stopped_flow_grader import grade_stopped_flow\n'
          '\n'
          '\n'
          'def empty(form, **own):\n'
          "    return {'experiment_ref': 'e1', 'source_ref': 's1', 'assertion_ref': 'a1', 'preparations': "
          "{}, 'spread_kind': None, **own,\n"
          "            'quantities': {n: form.unavailable(form.UNITS[n][0], n, 'not_stated_in_passage') for "
          'n in form.QUANTITIES},\n'
          "            'facts': {n: form.fact('unknown') for n in form.FACTS}}\n"
          '\n'
          '\n'
          '# One single-turnover run read both ways: a rate constant of 50 per second, 10 uM enzyme, the '
          'substrate\n'
          '# concentration not stated, a burst of 0.3 per enzyme given all the same.\n'
          'quench = empty(qr, detection_method=None)\n'
          "stopped = empty(sr, concentration_series=sr.unavailable('nM', 'concentration_series', "
          "'not_stated_in_passage'))\n"
          "quench['quantities']['chemical_rate_constant'] = qr.point(50.0, 's^-1', 'chemical_rate_constant', "
          "['a'])\n"
          "quench['quantities']['shortest_time'] = qr.point(5, 'ms', 'shortest_time', ['b'])\n"
          "quench['quantities']['longest_time'] = qr.point(100, 'ms', 'longest_time', ['b'])\n"
          "quench['quantities']['enzyme_concentration'] = qr.point(10, 'uM', 'enzyme_concentration', ['c'])\n"
          "quench['quantities']['burst_amplitude_per_enzyme'] = qr.point(0.3, 'ratio', "
          "'burst_amplitude_per_enzyme', ['d'])\n"
          "quench['facts']['single_turnover_conditions'] = qr.fact('yes', ['c'])\n"
          "stopped['quantities']['single_turnover_rate'] = sr.point(50.0, 's^-1', 'single_turnover_rate', "
          "['a'])\n"
          "stopped['quantities']['observed_rate_constant'] = sr.point(20.0, 's^-1', "
          "'observed_rate_constant', ['a'])\n"
          "stopped['quantities']['dead_time'] = sr.point(1.2, 'ms', 'dead_time', ['b'])\n"
          "stopped['quantities']['enzyme_concentration'] = sr.point(10, 'uM', 'enzyme_concentration', "
          "['c'])\n"
          "stopped['quantities']['burst_amplitude'] = sr.point(0.3, 'mol/mol_site', 'burst_amplitude', "
          "['d'])\n"
          "stopped['facts']['single_turnover_conditions'] = sr.fact('yes', ['c'])\n"
          'q, s = grade_quench_flow(quench), grade_stopped_flow(stopped)\n'
          '\n'
          "# The window is the paper's own rate constant times a time, handed on unjudged: quenched samples "
          'have two ends,\n'
          '# a followed signal only the dead time, set against the faster of its rate constants.\n'
          "assert (q['native']['first_point_times_rate'], q['native']['last_point_times_rate']) == (0.25, "
          '5.0)\n'
          "assert (s['native']['dead_time_s'], s['native']['fastest_rate_per_s']) == (0.0012, 50.0)\n"
          "assert q['reasons']['time_range'] == 'time_range_recorded_for_the_sheet'\n"
          "assert s['reasons']['dead_time_coverage'] == 'dead_time_recorded_for_the_sheet'\n"
          '\n'
          '# A stated single turnover with a concentration missing: unknown for quenched samples, the '
          'statement itself for a signal.\n'
          "assert q['criteria']['enzyme_substrate_ratio']['status'] == 'unknown'\n"
          "assert s['criteria']['enzyme_excess'] == {'status': 'supported', 'support_refs': ['c']}\n"
          '\n'
          '# The burst: dropped for quenched samples under a single turnover, recorded for a signal under '
          'any design.\n'
          "assert q['criteria']['burst_stoichiometry']['status'] == 'not_applicable'\n"
          "assert s['reasons']['burst_amplitude'] == 'burst_amplitude_recorded_for_the_sheet' and "
          "s['native']['burst_per_site'] == 0.3\n"
          '\n'
          '# A signal whose passage states the substrate in excess leaves the excess question not '
          'applicable, not failed.\n'
          "stopped['facts']['single_turnover_conditions'] = sr.fact('no', ['c'])\n"
          "assert grade_stopped_flow(stopped)['criteria']['enzyme_excess']['status'] == 'not_applicable'",
 'runs': 'python',
 'says': 'A rate constant of one phase seen in the first milliseconds after an enzyme meets its substrate is '
         "judged against the paper's own numbers, never against a window in absolute time, because the right "
         "window moves with the rate: the grader brings the paper's numbers to like units and a few ratios "
         'by exact unit arithmetic and hands them on unjudged, and the converter judges each against the '
         "paper's own rate constant, its stated design and its own enzyme. Two kinds of experiment report "
         'such a rate. In rapid chemical quench-flow each time point is its own mixing, stopped by a quench, '
         'and the product is separated and counted, so the course is a set of discrete samples. In '
         'stopped-flow the two solutions are driven together in about a millisecond and an absorbance or '
         'fluorescence is followed from then on, so the course is one continuous trace that starts after the '
         "instrument's dead time. The number is absolute in both, but whether it is the rate of the "
         "chemistry depends on ratios that only the paper's own numbers give. Neither grader guesses a "
         'design from the sizes of the concentrations: the design is the one the paper states.\n'
         'The time window. Both turn the rate constant k and a time t into k t, the one number that says how '
         'far a first-order phase has run whatever the rate, and judge it linearly on the share of the phase '
         'that the time shows. Quench-flow has two ends, the shortest and the longest reaction time: the '
         'share done at the first sample, 1 - exp(-k t), is full up to 0.10 and none at 0.95 (three '
         'lifetimes: the phase is over before the first point, conflicting); the share done at the last '
         'sample is full from 0.95 and none at 0.50 (one half-life: amplitude and rate constant of the fit '
         'cannot be told apart, conflicting); either end alone is enough to judge, and the weaker end sets '
         'the degree. Stopped-flow has only a start: the share of the amplitude still left after the dead '
         'time, exp(-k t_dead), full from 0.90 (a half-time of about 6.6 dead times) and none at 0.05 (95 '
         'percent of the phase over before the first observation, the rate extrapolated, conflicting); it is '
         'set against the larger of the single-turnover and observed rate constants, since the faster phase '
         'is the one the dead time hides. A designer takes the two-ended window when the course is a finite '
         'set of samples whose last one must reach the plateau or the steady-state line, and the dead-time '
         'window when a trace is followed on and only its beginning is lost to the instrument. Quench-flow '
         'judges no dead time and no quench chemistry, because the shortest sample time already shows what '
         'the method resolves.\n'
         'The design. Single turnover wants the enzyme in excess, and both judge that ratio, adjusted '
         'differently. Quench-flow reads two facts, single and multiple turnover, and needs exactly one of '
         'them stated yes and both concentrations; else the question is unknown. Under a single turnover it '
         'judges the substrate over the enzyme linearly, full at 0.1 or less and none at 1.0 (conflicting: '
         'nothing is in excess), because the error of the pseudo-first-order reading grows in proportion to '
         'that ratio. It judges the burst design too: the enzyme over the substrate, full at 0.1 and none at '
         '1.0 (conflicting), because the burst uses that share of the substrate and at 1.0 no steady-state '
         'line remains. Stopped-flow reads one fact, single turnover, and judges only that design, on the '
         'log of the enzyme over the substrate, full from 5 (the middle of the two- to tenfold practice) and '
         'none at 1 (conflicting), the log because the share of substrate bound rises with the log of the '
         'excess when binding is not very tight. Its fact stated no means the substrate was in excess, which '
         'makes the question not applicable rather than failed, and a stated single turnover with a '
         'concentration missing is supported by the statement itself, where quench-flow leaves it unknown. '
         'In both a larger excess than the full end is not judged better.\n'
         'The burst. Both read a burst against the enzyme on the log of the amount per enzyme (per site in '
         'stopped-flow), and neither judges an amount above one worse than full agreement. What it guards '
         'differs, and with it whether a small burst conflicts. In quench-flow the burst per enzyme shows '
         'how far a rate per enzyme is from the rate per active site (one over the amplitude): full from '
         '0.8, none at 0.1, never conflicting, because a small burst is a property of the enzyme sample that '
         'a paper reports plainly, not evidence against it; a single-turnover design has no burst and drops '
         'the question; the grader takes the stated amount per enzyme, or forms it from the amplitude and '
         'the enzyme concentration only under a stated multiple turnover. In stopped-flow the burst per '
         'active site shows that the phase belongs to the main population of the enzyme and not to a '
         "contaminant: full from 0.5 (a burst of one half or less is common when the chemical step's "
         'equilibrium is not far to the product), none at 0.02 and conflicting there, since two percent is '
         'the contamination of a good preparation and below it the phase cannot be told from a contaminant; '
         'the log because a contaminant share is multiplicative; it is judged whatever the design, and a '
         'burst given as a concentration is divided by the enzyme concentration when that is stated. A '
         "designer makes a small burst conflicting when it means the observed phase may not be the enzyme's "
         'at all, and keeps it a lower degree when it only scales the rate per enzyme.\n'
         'Counts and the series. Each count only lowers the degree and is never conflicting. Quench-flow '
         'counts time points by the residual degrees of freedom of the burst equation (amplitude, rate '
         'constant, steady-state rate): (n - 3) / (10 - 3). Stopped-flow instead judges the series of '
         'substrate concentrations at which k_obs was measured: the highest and the lowest each on the '
         'fractional saturation S / (S + K), because k_obs / k_max has that form (the highest full from 10 '
         'K, the lowest full up to 0.2 K, each none and conflicting at K; the lowest judged only when it '
         'differs from the highest, since one concentration is a short series and not a badly placed one), '
         'and the count by (n - 2) / (5 - 2), one fewer than a steady-state curve needs because each k_obs '
         'is itself a fit of an averaged trace. Stopped-flow also judges the shots averaged into one trace, '
         'min(1, sqrt(n / 5)), and keeps them apart from replicates: shots of one mixture, like repeated '
         'analyses of one quenched series, are technical repeats; both kinds take the shared replicate '
         'rule.\n'
         "The questions without a number follow each method's own false result. Quench-flow: the zero-time "
         'control (the quench mixed in before the substrate) and the control without enzyme feed '
         'background_alternatives; whether the quench was shown to stop the reaction feeds '
         'matrix_interference, the criterion this method uses for its characteristic artefact, since a '
         'leaking quench gives a false burst; enzyme dependence and product identity feed attribution; the '
         'product standard feeds calibration_applicability; the fit with the time points feeds '
         'kinetic_model. Stopped-flow: either a no-enzyme or an inactive-enzyme control is enough for the '
         'spontaneous change (neither yes and one no conflicts), and the enzyme-only trace covers mixing '
         'artefacts; the phase assigned to the chemical step, not to binding or a conformational change, '
         'with the product identity, feeds attribution; calibration_applicability is not selected, because a '
         'first-order rate constant does not depend on how the signal is calibrated, and matrix_interference '
         'is not selected, because no matrix is part of this kind. In both, the active enzyme determined and '
         'the burst feed normalization_basis.\n'
         'On the rate sheet. The effect is one stated quantity in the anchor unit of its scale, by exact '
         'unit factors: a rate per enzyme in s^-1 on the turnover scale, or, in stopped-flow only, kcat/Km '
         'in M^-1 s^-1. Among the rates per enzyme the steady-state turnover comes first, because the rate '
         'constant of a chemical step is never smaller than kcat and on the kcat scale can only read '
         'generously, and reading the lower of two stated numbers never gives the result more strength than '
         "the paper's own numbers allow; the step's rate constant is taken only when no steady-state "
         'turnover is stated, because it is the number the method exists to measure and nothing better is '
         'stated (the class has no kind for a step rate). Quench-flow reads turnover, then '
         'chemical_rate_constant. Stopped-flow first takes kcat/Km when it is stated, as the class order '
         'puts it first, then steady_state_turnover, single_turnover_rate and observed_rate_constant in that '
         'order. A burst amplitude with no rate fills no effect in either: it is a share of the enzyme, not '
         'a rate. No enzyme mass is passed up (the key stays empty), since neither states a specific '
         'activity. The spread kind is read by both converters to turn a spread into a variance and by no '
         "question. With no rate stated, the paper's own yes or no on product, or a change of signal, above "
         'its control is the result.\n'
         'The forms. Both ask the concentrations as they are after mixing, not the stock or syringe, because '
         'the ratios are of what the enzyme met, and both forbid working anything out when the form is '
         'filled: the burst per enzyme or per site, a rate constant from a half-time, a count from a list of '
         'times and kcat/Km from a rate constant and a half-saturation concentration are formed later, if at '
         'all, by the grader. Quench-flow keeps the fast-phase rate and the steady-state turnover as two '
         'fields, and the burst as a concentration and as moles per mole of enzyme as two fields; how the '
         'product was separated and counted is recorded only. Stopped-flow keeps four rates (kcat/Km, never '
         'a binding on-rate; the steady-state turnover; the limiting single-turnover rate; the largest '
         'k_obs), one burst field whose unit says per site or concentration, and the half-saturation '
         'concentration, one substrate concentration and the series as three fields; it asks no extinction '
         'coefficient and no signal amplitude.\n'
         "How much an unstated check counts is set where each method's own false result lies. Quench-flow: "
         '0.85 by default, level with the absorbance rate kind; 0.80 for background_alternatives and '
         'matrix_interference, the zero-time control and the quench test being its safeguards; 0.90 for '
         'attribution, calibration, normalization and sampling, since the product is separated and counted, '
         'not read from an optical proxy; its evidence magnitude (QUALITATIVE_LOG_RATIO: the most a measured '
         'rate of the kind counts, and, times the shared factor for a result in words alone, what such a '
         "result counts) is 1.3, above the absorbance kind's 1.2. Stopped-flow: 0.80 by default, under the "
         'absorbance kind because the phase must be assigned; 0.65 for attribution, because an unassigned '
         'phase may be a true rate constant of something else and the direction of the claim is at stake; '
         '0.85 for rate_regime, because the dead time is usually about a millisecond and the enzyme excess '
         'of a single-turnover design is usually apparent from the text; 0.90 for normalization and '
         'sampling, because a first-order rate constant does not scale with the enzyme amount at saturating '
         'substrate and replicates are usual; its evidence magnitude is 1.0, because a fast optical change '
         'counts as chemistry only when assigned to it. Every one of these numbers, and every end of the '
         'ramps above, is a setting inside scoring code marked for expert review with its reason beside it: '
         'it trades how strictly the kind is graded and how much its unstated evidence counts against other '
         "methods', and no decision of an Episode turns on it. The unit tables are exact.",
 'leads_to': (('literature/lessons/literature_populated_grader/literature_populated_grader/the_judge_of_a_kind_makes_researched_values_gradual.py',
               'why every judged number is a researched value made gradual, the shared replicate rule and '
               'the questions asked of each value; not repeated here'),
              ('literature/lessons/literature_populated_grader/literature_populated_grader/a_grader_for_each_kind_records_facts_and_judges_no_number.py',
               'what every grader does with a fact, a number and a silence'),
              ('literature/lessons/experimental_activity_evidence_literature_assay_grading/grade_assay/a_converter_puts_one_kind_onto_the_common_sheet_of_its_class.py',
               'the combining rule, quote support, variance rules, null reasons and stated-result fallback '
               'both converters share'),
              ('literature/lessons/literature_row_contract/weight_unknown/how_much_an_unstated_check_counts_is_set_per_kind.py',
               'how the unknown weights set for these two kinds are read'),
              ('literature/lessons/literature_spr_record/fact/the_experiments_stated_result_as_a_yes_or_no_fact.py',
               'the stated-result fact each form carries (product_formed_above_control, '
               'activity_detected_above_control)'),
              ('literature/lessons/literature_spectro_direct_converter/convert_spectro_direct/one_steady_state_regime_for_every_live_readout_and_each_readout_adjusts_only_its_conversion.py',
               'the design for a rate read as the steady-state slope of a signal, where no phase is assigned '
               'and no window is set against a rate constant'))}
