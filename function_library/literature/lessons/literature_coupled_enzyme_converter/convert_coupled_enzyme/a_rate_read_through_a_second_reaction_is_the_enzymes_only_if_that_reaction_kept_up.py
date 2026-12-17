LESSON = {'topic': 'A rate read through a second reaction (a chain of coupling enzymes, or an artificial dye standing '
          "in for the enzyme's partner) is the enzyme's rate only if that reaction kept up: its own "
          'capacity, lag or saturation is asked, recorded, and judged on the scale its own kinetics give, '
          "relative to the paper's own numbers, in the place where a direct assay judges the enzyme against "
          'its substrate',
 'use_when': 'grading or extracting a measurement whose signal does not come from the quantity itself but '
             'through a second process that must keep up with it (auxiliary enzymes turning a silent product '
             'into a reporter, a surrogate reagent standing in for a natural partner, a delayed or relayed '
             'readout), where a shortfall of that process biases the number in one direction; deciding which '
             'checks to add to those of the direct measurement, on what scale to judge them, which shared '
             'criterion each answers, and how much an unstated one still counts',
 'files': ('task.py', 'credit.py'),
 'says': "Two kinds of the activity-rate class read the enzyme's rate through a second reaction. In a "
         "coupled-enzyme assay the primary enzyme's product gives no signal, and coupling enzymes added in "
         'excess turn it step by step into a change of a reporter (usually NAD(P)H at 340 nm). In a '
         'redox-mediator assay an artificial electron acceptor or donor (DCPIP, ferricyanide, a viologen, a '
         "tetrazolium dye) stands in for the enzyme's natural redox partner and its colour change is read. "
         "Either way the slope is the second reaction's, and it is the enzyme's rate only when the second "
         'reaction did not set it. Both kinds are the direct absorbance assay with that one thing added: the '
         "grader asks the second reaction's own questions beside the direct assay's, records the numbers "
         "that answer them, and the converter judges those numbers on the scale the second reaction's "
         "kinetics give, relative to a number the paper itself states (the primary rate, the lag, the dye's "
         'own Km), and puts them in rate_regime, where the direct assay judges the enzyme over the substrate '
         "plus the Km. That direct question is dropped in both kinds (the coupled converter's reason: a "
         'primary enzyme at nanomolar concentration is the rule in a coupled assay and papers rarely state '
         "it beside the substrate), and the second reaction's judge takes its place.\n"
         'Why the shortfall only lowers the weight. Too little coupling capacity, a rate read inside the '
         'lag, or a dye far below its Km gives a slope that is too low. So a measured positive rate is still '
         'evidence that the enzyme acts, and only its size is in doubt (for the chain the converter adds '
         "that a stated 'no activity' is in doubt too). The controls, blanks and the second reaction's "
         'checks lower the weight of the result only, and the strength scale reads the size of the rate. The '
         "opposite danger is a signal that comes without the enzyme: for the chain, the reporter's own "
         'background or a contaminating activity of the coupling enzymes or the preparation that feeds the '
         'same reporter; for the dye, the dye changing by itself (reduced by thiols or ascorbate of the '
         'buffer, by light, or by a non-enzymatic reaction with the substrate). The background controls '
         'guard against it, which is why an unstated background control costs more than most checks in both '
         'kinds.\n'
         'What both kinds share. The four effect quantities and units of the class; the share consumed, the '
         'substrate series and the replicates judged as in the direct assay; the extinction coefficient '
         'supported only with its wavelength and its value not judged; the background criterion supported by '
         'either of two controls (no enzyme, or an inactive enzyme), as in the direct assay; a stated no on '
         'the linear progress curve is conflicting even when a share consumed is given, and a given share is '
         "recorded while the paper's own yes is then not used. The reagents of the second reaction are never "
         'the analyte: the enzyme preparation is the analyte preparation and the other preparation keys stay '
         'None, and when a text reports several such assays the form asks for the one that measures the '
         'enzyme the text is about on its substrate; its stated result is activity_detected_above_control '
         "(the enzyme's activity, or the dye's change, above the paper's own control). The model never works "
         'a ratio out of two stated values; the grader does. An unstated check counts 0.80 by default in '
         "both, under the direct assay's 0.85, each kind for its own reason below; the background 0.70, "
         'because the blank is what separates the enzyme from that signal without it; the attribution 0.75 '
         '(for the chain the product is known only through the reporter, for the dye a contaminating '
         'dye-reducing activity or a second reaction on the dye is common in the preparations these assays '
         "are used on). The evidence magnitude of a stated result is 1.0 in both, under the direct assay's "
         '1.2: for the chain because a contaminating activity or a coupling-limited slope can look like or '
         'hide activity, for the dye because electron transfer to a surrogate is strong evidence of a redox '
         'enzyme but not of the claimed reaction, and an absent dye change is weaker still, so the one '
         'constant is a compromise.\n'
         'The adjustment for a chain of coupling enzymes. Five questions are added. coupling_capacity: the '
         "excess E of coupling activity over the primary rate, the paper's stated excess when it gives one, "
         'else the lowest coupling activity over the primary rate, both brought to uM/min by exact factors; '
         'this is why the coupled form, unlike the direct and the dye forms, has a field for a plain rate '
         'per volume (primary_rate). It is judged linearly in ln E, full at 10 and none (conflicting) at 1, '
         "because the intermediate standing in the steady state, over the coupling enzyme's Km, is 1 / (E - "
         "1): 0.11 at 10, 0.5 at 3, without bound at 1, where the slope is the coupling enzyme's own maximal "
         'rate; the degree is 0.70 at 5, 0.48 at 3, 0.30 at 2. The stated coupling activity is the '
         "supplier's unit at its own optimum, so the real capacity can be lower. lag_phase: the time the "
         'rate was read from over the lag, judged on the share of the steady rate a first-order delay has '
         'reached, 1 - 0.01^x, full at 0.99 (the end of the lag phase, 4.6 transient times) and none at 0.5 '
         '(half the primary rate), capped at 1 after the lag; the form keeps the lag (the time the signal '
         'takes to become linear) and the start of the read window as two fields, and a paper that gives the '
         'transient time as its lag gives a lag about 4.6 times shorter, which raises the ratio and the '
         'degree. coupling_system_check: was the chain shown to answer at once and fully (product added, or '
         'more coupling enzyme without a change). These three join initial_rate_regime in rate_regime, so a '
         'weak lag is not hidden by a generous excess. reporter_stoichiometry (reporter molecules per '
         'product) joins calibration_applicability. coupling_enzymes_unaffected (the chain shown undisturbed '
         "by an effector, inhibitor, partner or buffer change the experiment adds) is the sheet's "
         'matrix_interference, which the direct assay does not select. The absorbance is full up to 1.5, not '
         "1.0, because the reporter's own start is the highest absorbance of the run (0.2 mM NADH is A340 "
         "1.24) and following its fall is ordinary practice. The highest substrate's rate is the one the "
         "chain must follow. The reporter's own depletion toward the coupling enzymes' Km is not judged: it "
         'needs a start concentration and a Km that papers do not state in a form a quote can carry. '
         'Weights: the default 0.80 because an indirect readout has more ways to be wrong (coupling limits, '
         'contaminating activity, a product seen only through the reporter), rate_regime 0.80 (capacity, lag '
         'and check are common practice but often unstated, and the error is one-sided), calibration 0.85 '
         '(NAD(P)H with a known coefficient is the textbook reporter), matrix_interference 0.90 (it matters '
         'only when something is run through the chain).\n'
         'The adjustment for an artificial dye. No chain stands between the enzyme and the dye, so the dye '
         'kind asks no lag and no capacity; instead the dye has a concentration of its own, set by the '
         'absorbance range rather than by the enzyme, so it is usually the reagent used up first and can sit '
         "below the enzyme's Km for it. mediator_saturation: the dye's concentration over the enzyme's Km "
         'for the dye, judged linearly in the fractional saturation c / (c + Km) because the rate is linear '
         "in it, full at 10 Km, 0.5 at the Km, none (conflicting) at 0.1 Km, relative to the paper's own Km "
         'because no single dye concentration saturates every enzyme; below it the rate is a rate of the dye '
         'and a specific activity or kcat taken there underestimates the enzyme and cannot be compared with '
         "another paper's. It joins rate_regime with initial_rate_regime, whose share consumed is the share "
         'of the dye. With a dye the saturation curve is made at one fixed dye concentration, so its Km is '
         'apparent unless the dye saturates. electron_stoichiometry and oxygen_reoxidation decide whether '
         "the dye's slope equals the enzyme's electron flux and join calibration_applicability. Oxygen has "
         'five outcomes: excluded is supported; otherwise a reduced dye stated not to react with oxygen is '
         'not applicable; a run in air with a dye stated to be re-oxidised is conflicting; a run in air with '
         "the dye's behaviour unstated, or silence, is unknown. native_electron_partner is the bypass "
         'question (can the dye take electrons where the natural partner cannot), so it joins '
         'native_reaction in assertion_relevance: a dye rate that bypasses the partner lowers the weight '
         'there, not the rate. The kind and role of the dye are recorded only, because what differs between '
         'dyes is asked as facts. The absorbance is full up to 1.0, as in the direct assay; a bleached dye '
         'starts at its highest absorbance and a developing one ends there, so the form asks for the highest '
         'reached. The dye kind asks no question of whether what the experiment adds disturbs the dye '
         'reaction, and its matrix_interference is not selected. Weights: assertion_relevance 0.65, the '
         "lowest, because the bypass is the method's main risk; calibration 0.85 (the common dyes' "
         'coefficients and electron counts are well known); the default is 0.80 because a dye rate has no '
         'trusted reference range (the same enzyme can be a hundred times faster or slower with a dye than '
         'with its partner). The form keeps four look-alikes apart: the Km for the substrate, the Km for the '
         "dye, the dye's one concentration in the reaction, and the substrate series (a list of dye "
         'concentrations is not the series); the dye is never the native electron partner, which is answered '
         'no only when the paper says the enzyme was measured only with the dye or does not react with its '
         'native partner in the assay.\n'
         'Which adjustment a designer wants. A chain of enzymes that must keep up with the reaction: judge '
         'the capacity on the log of its excess, the lag on the first-order delay, ask that the chain '
         'answers at once, and ask that the chain is untouched by whatever the experiment adds. A surrogate '
         'reagent that stands in for a partner at a concentration set by the readout: judge its saturation '
         'against its own Km, count the share consumed of that reagent, ask its own background and side '
         'reactions, and put the bypass question under assertion relevance. For any relayed readout: find '
         'what the second process does to the signal, record the ratio that shows it, judge it on that '
         "process's kinetics relative to the paper's own number, and let the shortfall fall gradually. A "
         'second reaction run to completion rather than kept up with is a different design, judged on its '
         'calibration and completion. All these numbers are settings inside scoring code, each a named '
         'constant with its reason beside it; they trade how strictly the second reaction is graded and no '
         'choice of an Episode turns on them. The unit factors are exact.',
 'shows': 'from function_library.literature.literature_coupled_enzyme_grader import grade_coupled_enzyme\n'
          'from function_library.literature.literature_coupled_enzyme_record import FACTS, QUANTITIES, '
          'UNITS, fact, point, unavailable\n'
          '\n'
          "record = {'version': 'v', 'experiment_type': 'coupled_enzyme', 'experiment_ref': 'e1', "
          "'source_ref': 's1', 'assertion_ref': 'a1',\n"
          "          'preparations': dict.fromkeys(('analyte_preparation_ref', "
          "'immobilized_preparation_ref', 'surface_ref', 'dataset_ref')),\n"
          "          'quantities': {n: unavailable(UNITS[n][0], n, 'not_stated_in_passage') for n in "
          'QUANTITIES},\n'
          "          'concentration_series': unavailable('uM', 'concentration_series', "
          "'not_stated_in_passage'),\n"
          "          'spread_kind': None, 'choice_support': {'spread_kind': None},\n"
          "          'facts': {n: fact('unknown') for n in FACTS}, 'spans': {}}\n"
          "record['quantities']['coupling_enzyme_activity'] = point(5.0, 'U/mL', 'coupling_enzyme_activity', "
          "['span_1'])\n"
          "record['quantities']['primary_rate'] = point(1000.0, 'uM/min', 'primary_rate', ['span_2'])\n"
          "record['quantities']['lag_time'] = point(30.0, 's', 'lag_time', ['span_3'])\n"
          "record['quantities']['rate_start_time'] = point(2.0, 'min', 'rate_start_time', ['span_4'])\n"
          "record['facts']['coupling_system_checked'] = fact('no', ['span_5'])\n"
          'graded = grade_coupled_enzyme(record)\n'
          "# the chain's excess (5 U/mL is 5000 uM/min over 1000 uM/min) and the lag ratio (120 s over 30 s) "
          'are recorded for the sheet\n'
          "assert graded['native']['coupling_excess'] == 5.0 and graded['native']['lag_start_over_lag'] == "
          '4.0\n'
          "assert graded['reasons']['coupling_capacity'] == 'coupling_excess_recorded_for_the_sheet'\n"
          "assert graded['criteria']['coupling_system_check'] == {'status': 'conflicting', 'support_refs': "
          "['span_5']}\n"
          '\n'
          'from function_library.literature.literature_redox_mediator_grader import grade_redox_mediator\n'
          'from function_library.literature.literature_redox_mediator_record import FACTS, PREPARATION_KEYS, '
          'QUANTITIES, UNITS, fact, point, unavailable\n'
          '\n'
          "record = {'version': 'v', 'experiment_type': 'redox_mediator', 'experiment_ref': 'e1', "
          "'source_ref': 's1', 'assertion_ref': 'a1',\n"
          "          'preparations': dict.fromkeys(PREPARATION_KEYS),\n"
          "          'quantities': {n: unavailable(UNITS[n][0], n, 'not_stated_in_passage') for n in "
          'QUANTITIES},\n'
          "          'concentration_series': unavailable('nM', 'concentration_series', "
          "'not_stated_in_passage'),\n"
          "          'spread_kind': None, 'mediator_kind': 'dcpip', 'mediator_role': 'electron_acceptor',\n"
          "          'choice_support': {'spread_kind': None, 'mediator_kind': 'direct', 'mediator_role': "
          "'direct'},\n"
          "          'facts': {n: fact('unknown') for n in FACTS}, 'spans': {}}\n"
          "record['quantities']['mediator_concentration'] = point(100, 'uM', 'mediator_concentration', "
          "['span_c'])\n"
          "record['quantities']['mediator_km'] = point(0.1, 'mM', 'mediator_km', ['span_k'])\n"
          "record['facts']['oxygen_excluded'] = fact('no', ['span_o'])\n"
          "record['facts']['reduced_dye_reoxidised_by_oxygen'] = fact('yes', ['span_r'])\n"
          "record['facts']['native_electron_partner_used'] = fact('no', ['span_p'])\n"
          'graded = grade_redox_mediator(record)\n'
          '# the dye over its own Km is recorded for the sheet (100 uM over 0.1 mM), not judged\n'
          "assert abs(graded['native']['mediator_over_km'] - 1.0) < 1e-12\n"
          "assert graded['reasons']['mediator_saturation'] == 'mediator_recorded_for_the_sheet'\n"
          '# a run in air with a dye the paper says air re-oxidises is conflicting; so is a dye shown never '
          'with the native partner\n'
          "assert graded['criteria']['oxygen_reoxidation'] == {'status': 'conflicting', 'support_refs': "
          "['span_o', 'span_r']}\n"
          "assert graded['criteria']['native_electron_partner'] == {'status': 'conflicting', 'support_refs': "
          "['span_p']}",
 'runs': 'python',
 'seen_in': (('literature/literature_coupled_enzyme_converter.py',
              'CRITERIA_MAP (lag_phase, coupling_capacity and coupling_system_check in rate_regime; '
              'coupling_enzymes_unaffected as matrix_interference); _judge_coupling on ln E, _judge_lag on 1 '
              "- 0.01^x, ABSORBANCE_FULL 1.5; the docstring's physics of the chain and its chain of answers "
              'for the unknown weights'),
             ('literature/literature_redox_mediator_converter.py',
              'CRITERIA_MAP (mediator_saturation in rate_regime, electron_stoichiometry and '
              'oxygen_reoxidation in calibration, native_electron_partner in assertion_relevance; no '
              'matrix_interference); _judge_mediator in the fractional saturation; the share consumed read '
              "as the dye's; ABSORBANCE_FULL 1.0; the docstring's reasons for each place and weight"),
             ('literature/literature_coupled_enzyme_grader.py',
              '_coupling_capacity (the stated excess first, else the lowest coupling activity over the '
              'primary rate in uM/min) and _lag_phase (a stated no first, then the ratio, then the stated '
              'yes); no enzyme-over-substrate question'),
             ('literature/literature_redox_mediator_grader.py',
              '_mediator_saturation (the dye over its Km in nM) and _oxygen_reoxidation with its five '
              "outcomes; the dye's kind and role kept in native and read by no criterion"),
             ('literature/literature_coupled_enzyme_criteria.py',
              "the seventeen questions: the direct assay's with enzyme_substrate_ratio left out, and the "
              "chain's five; UM_PER_MIN_PER_UNIT and SECONDS_PER_UNIT, the only constants, exact"),
             ('literature/literature_redox_mediator_criteria.py',
              "the sixteen questions: the direct assay's with enzyme_substrate_ratio replaced by "
              "mediator_saturation, and the dye's electron_stoichiometry, oxygen_reoxidation and "
              'native_electron_partner; no constant'),
             ('literature/literature_coupled_enzyme_record.py',
              "the chain's quantities beside the rate: primary_rate per volume, coupling_enzyme_activity, "
              "coupling_excess, lag_time, rate_start_time, substrate_consumed_percent; the chain's facts"),
             ('literature/literature_redox_mediator_record.py',
              "the dye's quantities beside the rate: mediator_km, mediator_concentration, "
              'dye_consumed_percent; MEDIATOR_KINDS and MEDIATOR_ROLES, recorded only; the oxygen and '
              'native-partner facts'),
             ('literature/literature_coupled_enzyme_extraction.py',
              'MEANING: the Km of the primary enzyme and not of a coupling enzyme, the lowest coupling '
              'activity, the lag against the start of the read window, the excess only when stated'),
             ('literature/literature_redox_mediator_extraction.py',
              'MEANING: the four look-alike concentrations, the series that is not a list of dye '
              'concentrations, the native partner and oxygen answered no only when stated; CHOICES adds the '
              "dye's kind and role"),
             ('literature/literature_leaf_extraction.py',
              'COUPLED_ENZYME_INSTRUCTIONS and REDOX_MEDIATOR_INSTRUCTIONS: each method described to the '
              'model with what decides how much the rate means, and the look-alikes it must keep apart'),
             ('literature/literature_row_contract.py',
              'WEIGHT_UNKNOWN_BY_TYPE, WEIGHT_UNKNOWN_BY_CRITERION and QUALITATIVE_LOG_RATIO for '
              "coupled_enzyme and redox_mediator, set beside spectro_direct's"),
             ('literature/literature_spectro_direct_converter.py',
              'the direct assay both are adjusted from: enzyme_substrate_ratio in rate_regime where they '
              'judge the second reaction, ABSORBANCE_FULL 1.0')),
 'leads_to': (('literature/lessons/literature_spectro_direct_converter/convert_spectro_direct/one_steady_state_regime_for_every_live_readout_and_each_readout_adjusts_only_its_conversion.py',
               'the direct live assay these two kinds adjust: the share consumed, the substrate series and '
               'the replicates are taught there'),
              ('literature/lessons/literature_populated_grader/literature_populated_grader/the_judge_of_a_kind_makes_researched_values_gradual.py',
               'the pattern every judge here follows: a researched value made gradual on the scale the '
               'physics gives'),
              ('literature/lessons/experimental_activity_evidence_literature_assay_grading/grade_assay/a_converter_puts_one_kind_onto_the_common_sheet_of_its_class.py',
               'how a converter combines its members into the sheet criteria and fills the rest of the '
               'sheet'),
              ('literature/lessons/literature_row_contract/weight_unknown/how_much_an_unstated_check_counts_is_set_per_kind.py',
               'how the unknown weights given here are set for a kind and for one criterion'),
              ('literature/lessons/literature_endpoint_colorimetric_converter/convert_endpoint_colorimetric/a_fixed_time_end_point_is_one_stated_quantity_and_each_method_varies_how_it_holds_its_control_the_whole_and_its_calibration.py',
               'the other circumstance: a second enzyme run to completion and read at its end, judged on its '
               'calibration rather than on keeping up'),
              ('literature/lessons/literature_page_update/page_update/from_finalized_graders_to_scores_in_one_awaited_call.py',
               "the whole scoring of a document this converter is one step of: each kind's grader, then its "
               'converter through one table, then who was measured and what was asked, the direction by '
               'class, the rows, the score and the credit'))}
