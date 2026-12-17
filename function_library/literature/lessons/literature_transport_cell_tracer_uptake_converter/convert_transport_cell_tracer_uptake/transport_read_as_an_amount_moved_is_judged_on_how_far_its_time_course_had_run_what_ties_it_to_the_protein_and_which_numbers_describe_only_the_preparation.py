LESSON = {'topic': 'Transport read as an amount moved (a label counted in cells or in proteoliposomes, an unlabelled '
          'substrate measured in the medium, a label taken up against a preload, a probe in vesicles, a '
          'fluorescent signal in cells): six builds of one piece that differ in how the time course is read '
          'so that a rate is an initial rate, in which controls tie the movement to the protein, and in '
          'which numbers describe only the preparation',
 'use_when': 'grading a method that shows something crossing a membrane by how much of it moved over time, '
             'read against a matched control, where an average over a time course that has bent toward its '
             'plateau, a leak or a host background, or a number that belongs to the preparation rather than '
             "to one transporter can each pass for the protein's own rate; choosing which stated number is "
             'the effect, what scale judges the time course, a series of concentrations and the repeats, and '
             'which controls are alternatives and which are separate questions',
 'files': ('task.py', 'credit.py'),
 'says': 'Six kinds of experiment show that a protein moves a substrate by the amount that moved: whole '
         'cells take up a labelled substrate and the label kept is counted (cell tracer uptake); one '
         'purified protein in liposomes does the same (proteoliposome tracer); an unlabelled substrate is '
         'measured in the medium at stated times (medium analysis); a preparation loaded with one molecule '
         'takes up a labelled one faster than without the load (counterflow); an electrode or a trapped dye '
         'follows a release from vesicles in real time (vesicle probe flux); a fluorescent analogue, '
         'indicator or sensor is read in cells (fluorescent reporter). Each is built as the same five files '
         '(record, form, criteria, grader, converter) onto the one transport sheet, and what those pieces do '
         'in every kind is taught in the pattern lessons this leads to. Set beside each other, the six '
         'differ in three places only, and each difference follows the physics of the readout: how the time '
         'course is read so that a rate is an initial rate; which controls tie the amount to the protein and '
         'not to leak, the host or binding; and which stated numbers are the effect and which only describe '
         'the preparation. Copy the plainest (the cell tracer uptake) and make the adjustment of the kind '
         'whose readout matches the method in hand.\n'
         '\n'
         'What is the same in all six. The effect is one stated number, the best determined first in the '
         "class order: the Km, then a turnover per transporter, then the fold over the paper's own control, "
         'then the rate per mass. Each kind offers only what its readout can state: cell tracer Km, fold, '
         'rate per mg of cells; proteoliposome tracer Km, turnover, fold over protein-free liposomes, rate '
         'per mg of protein; medium analysis fold, then rate per mass of cells (no Km is reported, so no '
         'series is asked); counterflow Km of the external substrate, fold over the non-preloaded baseline '
         '(the overshoot ratio is used for the fold only when that fold is not stated), exchange rate per '
         'mg; vesicle probe flux turnover, fold over protein-free vesicles, rate per mg of protein; '
         'fluorescent reporter Km, then fold, and nothing else, because a signal in arbitrary units gives no '
         'amount. A turnover per transporter is a field only of the two vesicle kinds, the proteoliposome '
         'tracer and the vesicle probe flux; whole cells and a counterflow give no count of active '
         'transporters (and a passage almost never states one), so no field asks one, and the medium '
         'analysis and the fluorescent reporter hold none either. An amount reached at one time is never a '
         'rate, and a rate per cell, per vesicle or per volume of culture is in no unit list. Every number '
         'of every form must be above zero, so a passage that says nothing moved never gives a 0: that is '
         "the experiment's stated-result fact, which the converter uses only when no number is stated, and "
         'which the class then counts at a quarter of a measured result (stated_strength). The series, where '
         "there is a Km, is judged on the paper's own Km, the grader having put both on nM: each end on the "
         'fractional saturation S / (S + Km), because that is where the rate sits on its hyperbola (full at '
         '0.2 times the Km for the low end, nothing at the Km for either end, an end at or past the Km '
         "conflicting because the paper's own numbers then do not bracket it), the low end judged only when "
         'it differs from the top, and the count full from six and nothing at two (the hyperbola has two '
         'parameters, so two points leave no residual degree of freedom; two or fewer is supported with '
         'degree 0). The unit that makes a repeat a replicate is the unit whose spread one preparation '
         'hides: cultures for cells and the medium, a reconstitution or protein preparation for '
         'proteoliposomes, a vesicle batch for counterflow and probe flux, separate days, cultures or '
         'transfections for a fluorescent reading (wells of one plate are technical repeats). In every '
         'grader independence is asked before the count is used: a stated no is conflicting whatever the '
         'count, even when no count is stated; a stated yes lets the count give min(1, sqrt(n / 3)); '
         'independence not stated leaves the count unjudged (unknown).\n'
         '\n'
         'Variation one: how the time course is read. Every kind asks whether its number was read where the '
         'time course still gives the rate (an initial rate; for a counterflow an overshoot or an initial '
         'rate; for a probe, a release slower than the probe), and wherever a number can show it, the number '
         'is judged on the bias that an average over a bent time course puts in the rate, never on the raw '
         'time or share.\n'
         '- Cell tracer uptake: the interval in seconds, on a first-order approach to a steady state with an '
         'assumed time constant of 300 s: the averaged rate is (1 - exp(-t / tau)) / (t / tau) of the '
         'initial one; full to 60 s, nothing at 3600 s (an accumulation, conflicting), degree linear in the '
         'shortfall, so 120 s gives about 0.90, 10 min about 0.42, 30 min about 0.10. Because the right time '
         "constant is that of the paper's own cells, which the grader cannot know, the paper's stated linear "
         'interval decides first and the time is handed on only when the paper is silent.\n'
         '- Proteoliposome tracer: the share f of the plateau reached, which the paper states against its '
         'own plateau; the averaged rate is f / -ln(1 - f) of the initial one; full to 10 percent, nothing '
         'at 80 (conflicting); 20 percent gives about 0.88, 30 about 0.76, 50 about 0.50. The zero end is '
         "earlier than a pool's because a proton or ion gradient in the small inner volume is used up by the "
         'very flux, and an electrogenic flux builds an opposing potential. Because the share is relative to '
         "the paper's own system, a stated share is recorded for the judge even when a linear interval is "
         'also stated yes.\n'
         '- Medium analysis: the share of the pool moved, the same formula, full to 10 percent and nothing '
         'at 90 (the pool itself is what bends the course, and nothing else runs down); 20 percent about '
         '0.9, 50 about 0.6; a stated share likewise outranks a stated yes. Two more numbers stand beside it '
         'in the same criterion, because an interval balance can go wrong in two more ways: the count of '
         'distinct sampling times, plus one when a zero-time sample was taken (full from five, nothing at '
         'two, never conflicting: two points are an interval average, weaker and not against), and the delay '
         'before the cells were separated as a share of the interval, judged on the share of the signal '
         'gathered after the stop, r / (1 + r) (full to 0.05, nothing and conflicting at a delay as long as '
         'the interval; a 5 min spin after 10 min gives about 0.37), since cooling slows and does not stop '
         'transport. The three combine by the smallest degree, so a stated linear course does not lift a '
         'short series.\n'
         "- Counterflow: no time number is judged (the time of the peak depends on the carrier's turnover "
         "and the vesicles' leak, and no general limit exists). What is measured is either an overshoot over "
         'the later equilibrium level or an initial rate, and either stated yes is enough. In its place '
         'stands the number that decides whether an overshoot is possible at all: the preloaded '
         'concentration over the external one, judged linearly in its log (full from 10, nothing at 1, so 3 '
         'gives about 0.48), because the label inside can rise only until its specific activity equals the '
         "outside's, so the overshoot is capped near that ratio. Below 1 it is supported with degree 0 and "
         'never conflicting: equilibrium exchange is a legitimate design for the fold over the non-preloaded '
         'baseline.\n'
         '- Vesicle probe flux: the probe answers as a first-order lag with a response time t, so a release '
         'of true rate constant k is seen as k_app = 1 / (1 / k + t), and the seen rate is too low by the '
         'fraction k_app t. The judge reads that product, the stated rate constant (or ln 2 over the '
         'half-time) times the response time: full to 0.1, nothing and conflicting at 1 (the stated rate is '
         "all lag), 0.55 gives 0.5. The paper's own word that the flux outran the apparatus decides first; a "
         'turnover or a rate per mg is then a limit, used as the effect at its stated number (its strength '
         'can only be too low) and given no variance, while a fold, a ratio of two fluxes, keeps its '
         "variance. Only when the rate or the response time is missing does the paper's word that the "
         'release was resolved (the same fact answered no) support the question.\n'
         '- Fluorescent reporter: only the stated linear or early part of the signal is asked. Its number is '
         "the assay window, Z' = 1 - 3 (sd_test + sd_control) / |mean_test - mean_control|, judged linearly "
         "in itself (full from 0.5, nothing at 0, since Z' is linear in the summed spread over the "
         "separation); the form refuses a Z' at or below 0, so this is never conflicting. It sits with the "
         "indicator's calibration in one criterion, so a paper that states its calibration but no Z' leaves "
         'that criterion unknown.\n'
         'When to make which adjustment. A number that is an absolute time read against a constant the '
         "grader must assume: let the paper's own statement decide first. A share of the paper's own plateau "
         'or pool: judge the number, even over a stated yes. A driving force or substrate that the flux '
         'itself runs down: put the zero end of the same bias scale earlier. A rate read through a sensor: '
         "judge the bias the sensor's lag makes. A design whose quality is a ratio that sets a cap on the "
         'readout: a log scale, never conflicting where a legitimate design sits at the bottom.\n'
         'The top of the series is the other number that differs: 10 times the Km in cells, in a counterflow '
         'and for a fluorescent signal, because the plateau there is a free amplitude known only by reaching '
         'it (it depends on how much protein each cell holds, or the signal is in arbitrary units); 5 times '
         'the Km for proteoliposomes (0.75 at 3 times, 0.5 at 2), because the labelled substrate is costly '
         'and diluted with unlabelled substrate at high concentration, and a high outside concentration '
         "changes the osmolarity and the vesicles' gradient. A series that stops at 5 times the Km earns "
         'about 0.81 of the top ramp where the top is 10.\n'
         '\n'
         'Variation two: what ties the amount to the protein. Two controls that rule out the same false '
         'positive are read as either one; controls that each rule out a different one are separate '
         'questions, so a yes on one never covers a no on another.\n'
         '- Cell tracer uptake: control cells without the protein, or a sample at time zero or on ice, are '
         "two accepted ways of setting the host's and the filter's background aside, so one yes supports "
         'even beside a stated no. The competitor and the identity of the label (the unchanged substrate, '
         'not a metabolite) make one specificity criterion; the energy test is the driving force; the '
         'specific activity of the label only has to be stated (a wrong one shows as an implausible rate).\n'
         '- Medium analysis: the cell-free blank (loss or gain by chemistry or sticking) and the zero-time '
         'sample are both asked in the background criterion; the control strain and the confirmed expression '
         'tie the signal to the protein and not the host; the identity of the substrate, metabolism excluded '
         'and re-uptake excluded make specificity, and lysis excluded the membrane (a lysed cell looks like '
         'export). An internal standard answers matrix interference and standards in the medium the '
         'calibration, because what is measured is a chemical amount.\n'
         '- Proteoliposome tracer: protein-free liposomes (leak, label stuck to lipid or filter, a '
         'contaminating transporter), a reconstituted inactive protein and the assay without the gradient '
         'are separate questions; the protein-free control is read twice, in the background and, with the '
         "vesicles' tightness, in the membrane criterion; the inactive protein with the protein measured "
         'after reconstitution is attribution; the purified protein answers the condition scope.\n'
         '- Counterflow: the non-preloaded baseline is the background, because the effect is read against '
         'it; the protein-free control is attribution (another carrier or a metabolic trap can mimic '
         "exchange); a preload with a non-substrate, with the label's identity, is specificity; the verified "
         'and the retained preload are the driving force and the membrane. Calibration, matrix and condition '
         'scope are not asked: the result is a ratio of two counts of one label in one preparation, so the '
         'specific activity and the counting calibration cancel. And because the preload contrast is the '
         'effect, it is not also filled as a condition response: that would count one contrast twice.\n'
         '- Vesicle probe flux: the protein-free vesicles are read in the background and the membrane '
         'criteria, and the release over them is judged as a net share in attribution: (release - control) / '
         'release, read from the two percents of the detergent total at one time, full from 0.9, nothing and '
         'conflicting at 0, linear because the share is an additive proportion (80 against 20 gives 0.75 and '
         'a degree of about 0.83). It is a degree, not an attributed and total pair on the sheet. A second '
         "ion and the probe's selectivity make specificity (a probe answers to more than one species); the "
         'ionophore and a defined gradient the driving force; the detergent total and the time resolution '
         'the endpoint (a share is only a rate when the pool is known).\n'
         '- Fluorescent reporter: control cells and a no-substrate control are both asked in the background; '
         'background subtraction and drift (bleaching, leakage) make matrix interference; competition and '
         "the indicator's specificity make specificity. The native substrate question is answered no, and so "
         'conflicting, when the paper itself says what is read is an analogue or a surrogate ion; a stated '
         'substrate concentration is asked only to be stated.\n'
         '\n'
         'Variation three: numbers that describe the preparation. Keep a number out of the effect when it '
         'describes the preparation and not what is claimed of the protein, and use it to judge the effect. '
         'The vesicle rate constant and half-time are the rate of the whole vesicle population, which '
         'depends on how many transporters each vesicle holds, and the sheet reads any s^-1 transport rate '
         'as a turnover per transporter: so they are context for the lag judge and never the effect; the '
         'shares released have no kind of the class. The counterflow overshoot is a ratio of two amounts and '
         'not of two rates; it is given the kind of a rate ratio, because the kind of a substrate response '
         'would make the sheet require a series model for a result that has none. The share of the plateau, '
         'the share moved, the interval, the delay, the two counterflow concentrations and the response time '
         'are all kept as quantities with their own quotes for the same reason: a judge must read them as '
         'numbers.\n'
         '\n'
         'How much an unstated check counts, and the weight of the kind, each set for what an unstated '
         'detail does to that readout (default, then the criteria set apart, then the evidence magnitude): '
         'cell tracer 0.75 (background and specificity 0.65, attribution 0.80, membrane, driving force, '
         'relevance and sampling 0.85, calibration and response model 0.90), 1.0; proteoliposome tracer 0.85 '
         '(background 0.75, membrane and driving force 0.80, specificity, calibration and sampling 0.90), '
         '1.5, the cleanest evidence because only protein, lipid and a gradient define the flux; medium '
         'analysis 0.75 (attribution 0.60, endpoint and specificity 0.65, membrane 0.75, background and '
         'matrix 0.80, driving force and sampling 0.85, calibration 0.90), 0.9, an interval balance on a '
         'living host; counterflow 0.80 (attribution and specificity 0.70, background and membrane 0.75, '
         'driving force 0.85, sampling 0.90), 1.2, direct but inferred from trans-stimulation and relative; '
         'vesicle probe flux 0.80 (background and specificity 0.70, endpoint 0.75, calibration 0.85, '
         'sampling 0.90), 1.2, no host background but only as sure of the species as the probe; fluorescent '
         'reporter 0.65 (background 0.50, matrix, relevance and calibration 0.55, specificity 0.60, membrane '
         '0.65, attribution and driving force 0.70, sampling 0.80), 0.9, an analogue or surrogate and a '
         'relative signal. In each kind the checks set lowest are those against the false transport that '
         'method is most open to: the host background and the species for cells and a fluorescent signal, '
         'the control strain and metabolism for the medium, the protein-free liposomes for proteoliposomes, '
         'the protein-free control and the non-substrate preload for a counterflow, the protein-free '
         'vesicles and the species for a probe. The replicates are set above the default in every kind, and '
         'so is the calibration wherever it is asked except in the fluorescent reporter, where an '
         'uncalibrated relative signal leaves the size of the fold open (0.55). Not judged anywhere: '
         'temperature and pH (the claim carries no condition), the size of the fold (it is the effect, on '
         "the class's own scale), the protein per vesicle (30 to 50 percent of reconstituted vesicles are "
         "empty, so a release below the whole pool is normal), and the label's specific activity in a "
         'counterflow (it cancels).\n'
         '\n'
         'Fixed numbers. Every limit, scale end, assumed time constant and weight above is a setting inside '
         'scoring code, a named constant with its reason beside it and marked there for an expert to '
         "correct; each trades how strictly a method's quality is graded, and no Episode's decision turns on "
         'one, since an Episode sees only the verdicts and degrees that come out. The graders hold none of '
         'them, only exact unit factors (seconds per minute, the nM table, ln 2 for a half-time); the bound '
         'of above zero in the forms refuses a value that cannot be a measurement.',
 'shows': 'from function_library.literature import literature_transport_cell_tracer_uptake_grader as cell_g, '
          'literature_transport_cell_tracer_uptake_record as cell_r\n'
          'from function_library.literature import literature_transport_proteoliposome_tracer_grader as '
          'lipo_g, literature_transport_proteoliposome_tracer_record as lipo_r\n'
          'from function_library.literature import literature_transport_vesicle_probe_flux_grader as ves_g, '
          'literature_transport_vesicle_probe_flux_record as ves_r\n'
          '\n'
          'def record(r, stated, facts, **extra):\n'
          "    quantities = {n: r.unavailable(r.UNITS[n][0], n, 'not_stated_in_passage') for n in "
          'r.QUANTITIES}\n'
          "    quantities.update({n: r.point(value, unit, n, ['span_' + n]) for n, (value, unit) in "
          'stated.items()})\n'
          "    answers = {n: r.fact('unknown') for n in r.FACTS}\n"
          "    answers.update({n: r.fact(a, ['span_' + n]) for n, a in facts.items()})\n"
          "    return {'experiment_ref': 'e1', 'source_ref': 's1', 'assertion_ref': 'a1', 'preparations': "
          "dict.fromkeys(r.PREPARATION_KEYS), 'quantities': quantities, 'facts': answers, 'spans': {}, "
          '**extra}\n'
          '\n'
          '# whole cells: an absolute time is only a stand-in, so a stated linear interval decides before '
          'the time is looked at\n'
          "cell = record(cell_r, {'km': (50, 'uM'), 'time_window': (2, 'min')}, "
          "{'empty_vector_control_done': 'yes', 'zero_time_control_done': 'no'},\n"
          "              concentration_series=cell_r.point([10, 25, 50, 100, 250, 500], 'uM', "
          "'concentration_series', ['span_s']), spread_kind=None, rate_basis=None, "
          "choice_support={'spread_kind': None, 'rate_basis': None})\n"
          'graded = cell_g.grade_transport_cell_tracer_uptake(cell)\n'
          "assert graded['reasons']['initial_rate_regime'] == 'time_window_recorded_for_the_sheet' and "
          "graded['native']['time_window_s'] == 120.0\n"
          "assert (graded['native']['concentration_low_over_km'], "
          "graded['native']['concentration_high_over_km']) == (0.2, 10.0)\n"
          "assert graded['criteria']['background_controls']['status'] == 'supported'      # either "
          'background control is enough\n'
          "cell['facts']['linear_interval_shown'] = cell_r.fact('yes', ['span_lin'])\n"
          "assert cell_g.grade_transport_cell_tracer_uptake(cell)['reasons']['initial_rate_regime'] == "
          "'linear_interval_stated'\n"
          '\n'
          "# proteoliposomes: a share of the paper's own plateau is recorded for the judge even when a "
          'linear interval is stated\n'
          "lipo = record(lipo_r, {'uptake_percent_of_equilibrium': (20, 'percent')}, "
          "{'linear_interval_shown': 'yes', 'empty_liposome_control_done': 'yes', "
          "'inactive_protein_control_done': 'no'},\n"
          "              concentration_series=lipo_r.unavailable('uM', 'concentration_series', "
          "'not_stated_in_passage'), spread_kind=None, driving_force=None, flux_direction=None,\n"
          "              choice_support={'spread_kind': None, 'driving_force': None, 'flux_direction': "
          'None})\n'
          'graded = lipo_g.grade_transport_proteoliposome_tracer(lipo)\n'
          "assert graded['reasons']['initial_rate_regime'] == 'equilibrium_recorded_for_the_sheet' and "
          "graded['native']['equilibrium_percent'] == 20\n"
          "assert graded['criteria']['inactive_protein_control']['status'] == 'conflicting'  # each control "
          'is its own question\n'
          '\n'
          '# vesicles read by a probe: the release and the protein-free release go to the judge as two '
          "percents, the rate and the probe's response time in seconds\n"
          "ves = record(ves_r, {'release_fraction': (80, 'percent'), 'control_release_fraction': (20, "
          "'percent'), 'release_time': (30, 's'), 'rate_constant': (0.5, 's^-1'), 'dead_time': (1000, "
          "'ms')}, {},\n"
          "             spread_kind=None, probe_kind=None, choice_support={'spread_kind': None, "
          "'probe_kind': None})\n"
          "native = ves_g.grade_transport_vesicle_probe_flux(ves)['native']\n"
          "assert (native['release_percent'], native['control_release_percent'], "
          "native['rate_constant_per_s'], native['dead_time_s']) == (80, 20, 0.5, 1.0)\n"
          "ves['facts']['flux_faster_than_apparatus_response'] = ves_r.fact('yes', ['span_fast'])\n"
          'graded = ves_g.grade_transport_vesicle_probe_flux(ves)\n'
          "assert graded['reasons']['time_resolution'] == 'flux_stated_as_a_limit' and "
          "graded['native']['flux_bound'] is True",
 'runs': 'python',
 'seen_in': (('literature/literature_transport_cell_tracer_uptake_converter.py',
              'the plainest build: JUDGES holds the interval judge (TIME_FULL_SECONDS, TIME_ZERO_SECONDS, '
              'TIME_CONSTANT_SECONDS, _average_rate_bias), the series judge with HIGH_FACTOR 10 and the '
              'replicate judge; CRITERIA_MAP joins the competitor and the label identity'),
             ('literature/literature_transport_cell_tracer_uptake_grader.py',
              '_background_controls reads control cells and the zero-time sample as either-or; '
              '_initial_rate_regime lets the stated linear interval decide before the time is recorded in '
              'seconds'),
             ('literature/literature_transport_cell_tracer_uptake_criteria.py',
              'the eleven questions; the specific activity only has to be stated'),
             ('literature/literature_transport_cell_tracer_uptake_record.py',
              'Km, fold and rate per mg of cells with spreads; the interval, the specific activity and the '
              'count; no turnover; plain choices spread kind and rate basis'),
             ('literature/literature_transport_cell_tracer_uptake_extraction.py',
              'MEANING keeps a rate apart from an amount at one time, and the Km, the interval and the '
              'series apart; five controls told apart'),
             ('literature/literature_transport_proteoliposome_tracer_converter.py',
              'the regime judged on the share of the plateau (EQUILIBRIUM_FULL_PERCENT 10, '
              'EQUILIBRIUM_ZERO_PERCENT 80, f / -ln(1 - f)), HIGH_FACTOR 5 with its reason, the turnover '
              'among the effects; the protein-free control read in two sheet criteria'),
             ('literature/literature_transport_proteoliposome_tracer_grader.py',
              '_initial_rate_regime records a stated share even when a linear interval is stated yes; each '
              'control answered by its own fact'),
             ('literature/literature_transport_proteoliposome_tracer_criteria.py',
              'fourteen questions: protein-free liposomes, inactive protein, no gradient, gradient verified, '
              'tightness, competitor, label identity, protein after reconstitution, active fraction, '
              'purified protein'),
             ('literature/literature_transport_proteoliposome_tracer_record.py',
              'Km, turnover, rate per mg of protein and fold over protein-free liposomes; the share of the '
              'plateau as a quantity; driving force and flux direction kept as plain choices read by no one'),
             ('literature/literature_transport_proteoliposome_tracer_extraction.py',
              'MEANING keeps four look-alike quantities apart and takes the share of the plateau only when '
              'the passage states it'),
             ('literature/literature_transport_medium_analysis_converter.py',
              'three judges in one endpoint criterion: _judge_regime (MOVED_FULL_PERCENT 10, '
              'MOVED_ZERO_PERCENT 90), _judge_time_points (MIN_TIME_POINTS 5, a zero-time sample counted as '
              'a point), _judge_separation on r / (1 + r); no series and no Km'),
             ('literature/literature_transport_medium_analysis_grader.py',
              '_initial_rate_regime and _separation_timing record the number over a stated yes; _time_points '
              'never decides and carries the zero-time answer with the count'),
             ('literature/literature_transport_medium_analysis_criteria.py',
              'sixteen questions, among them the cell-free blank and the zero-time sample, both asked in the '
              'background, and metabolism, re-uptake and lysis excluded'),
             ('literature/literature_transport_medium_analysis_record.py',
              'fold and rate per mass of cells (umol/min/g among the units); share moved, interval, '
              'separation delay and count as quantities; the sampling times as a list without time zero'),
             ('literature/literature_transport_medium_analysis_extraction.py',
              'MEANING keeps the interval, the delay before separation and the sampling times apart; a '
              'separation said to be immediate, with no time, is no delay'),
             ('literature/literature_transport_counterflow_converter.py',
              '_judge_preload_ratio on the log of preload over label, never conflicting; EFFECT_SOURCES '
              'tries the fold before the overshoot ratio; condition_test left empty because the preload '
              'contrast is the effect; calibration, matrix and condition scope not selected'),
             ('literature/literature_transport_counterflow_grader.py',
              '_uptake_endpoint reads an overshoot or a linear interval as either-or; _preload_over_label '
              'records the ratio in nM over nM'),
             ('literature/literature_transport_counterflow_criteria.py',
              'eleven questions: the non-preloaded baseline, the protein-free control and the non-substrate '
              'preload as three different controls'),
             ('literature/literature_transport_counterflow_record.py',
              'fold, overshoot, exchange rate and Km with spreads; the preload and label concentrations as '
              'two fields because their ratio caps the overshoot'),
             ('literature/literature_transport_counterflow_extraction.py',
              'MEANING keeps the fold over the baseline apart from the overshoot and from a ratio over '
              'protein-free vesicles; spread kind the one plain choice; in a heterologous exchange the '
              'molecule whose label is counted is the partner of the claim, and a molecule that is only the '
              'preload is not (said to the model in TRANSPORT_COUNTERFLOW_INSTRUCTIONS)'),
             ('literature/literature_transport_vesicle_probe_flux_converter.py',
              '_judge_release_over_control on the net share (NET_SHARE_FULL 0.9, NET_SHARE_ZERO 0) and '
              '_judge_time_resolution on k t (LAG_FULL 0.1, LAG_ZERO 1.0); RATE_QUANTITIES and flux_bound '
              'make a limit carry no variance; no Km and no series'),
             ('literature/literature_transport_vesicle_probe_flux_grader.py',
              '_time_resolution lets the flux called faster than the apparatus decide first, else turns a '
              'half-time into a rate constant by ln 2 (the rate constant is taken first when both are given) '
              'and the response time into seconds; _release_over_control is unknown unless both shares are '
              'stated'),
             ('literature/literature_transport_vesicle_probe_flux_criteria.py',
              "fourteen questions that each remove one other explanation of a probe's signal: leak, another "
              'species, a limiting counter-ion, an unknown pool, a slow probe'),
             ('literature/literature_transport_vesicle_probe_flux_record.py',
              'turnover, rate per mg and fold are effects; the shares released, the release time, the rate '
              'constant, the half-time and the response time are context only'),
             ('literature/literature_transport_vesicle_probe_flux_extraction.py',
              "MEANING keeps four look-alike rates (per transporter, per mg, the population's rate constant, "
              'the half-time) in four fields and leaves a release of nothing unavailable, so a protein-free '
              'control that released nothing gives no net share to judge and release_over_control stays '
              'unknown'),
             ('literature/literature_transport_fluorescent_reporter_converter.py',
              "_judge_window on Z' (Z_PRIME_FULL 0.5, Z_PRIME_ZERO 0), joined with the indicator's "
              'calibration; only the Km and the fold can be the effect; HIGH_FACTOR 10 for a signal in '
              'arbitrary units'),
             ('literature/literature_transport_fluorescent_reporter_grader.py',
              "_assay_window records Z'; _substrate_identity is conflicting when the paper says it reads an "
              'analogue or a surrogate ion; _substrate_concentration_stated only asks that it be stated'),
             ('literature/literature_transport_fluorescent_reporter_criteria.py',
              'fifteen questions: control cells and no-substrate control, background subtraction and drift, '
              'calibration and window, competition and indicator specificity'),
             ('literature/literature_transport_fluorescent_reporter_record.py',
              "fold and Km with spreads, the one measuring concentration, Z' and the count; the dye and its "
              'dynamic range deliberately not held'),
             ('literature/literature_transport_fluorescent_reporter_extraction.py',
              'MEANING keeps a fold apart from a percent change and from raw signal, and the Km, the '
              'measuring concentration and the series apart'),
             ('literature/literature_row_contract.py',
              'WEIGHT_UNKNOWN_BY_TYPE, WEIGHT_UNKNOWN_BY_CRITERION and QUALITATIVE_LOG_RATIO entries of the '
              'six kinds; TRANSPORT_EFFECT_ORDER; STATED_ONLY_STRENGTH read by stated_strength for the whole '
              'class'),
             ('literature/literature_leaf_extraction.py',
              'TRANSPORT_CELL_TRACER_UPTAKE_INSTRUCTIONS and the five other transport instruction texts that '
              'say the look-alikes to the model')),
 'leads_to': (('literature/lessons/literature_populated_grader/literature_populated_grader/the_judge_of_a_kind_makes_researched_values_gradual.py',
               'the pattern every judge above follows: full, falling and zero values on the scale the '
               'physics gives, the replicate rule'),
              ('literature/lessons/literature_populated_grader/literature_populated_grader/a_grader_for_each_kind_records_facts_and_judges_no_number.py',
               'the pattern every grader above follows: facts decided, numbers handed on for the sheet'),
              ('literature/lessons/experimental_activity_evidence_literature_assay_grading/grade_assay/a_converter_puts_one_kind_onto_the_common_sheet_of_its_class.py',
               'what the assembling half of every converter does the same: the sheet, combining members, '
               'variance, null reasons'),
              ('literature/lessons/literature_direction/direction_and_ratio/a_measured_result_supports_by_where_its_best_determined_quantity_sits_on_its_own_scale_and_only_a_stated_non_detection_opposes.py',
               'why the class order puts the Km first and the rate per mass last'),
              ('literature/lessons/literature_row_contract/weight_unknown/how_much_an_unstated_check_counts_is_set_per_kind.py',
               'where the weights of an unstated check listed above are set and read'),
              ('literature/lessons/literature_resolution/criterion_resolution/one_verdict_read_as_weight_for_the_score_and_as_resolution_for_credit.py',
               'how the verdicts and degrees made here become weight in the score and resolution for '
               'progress'),
              ('literature/lessons/literature_itc_criteria/literature_itc_criteria/one_readable_declaration_of_what_a_grader_asks.py',
               'the form every criteria file of the six kinds has'),
              ('literature/lessons/literature_leaf_extraction/answer_schema/the_form_a_model_fills_for_a_kind_is_that_kinds_grader_input.py',
               "how each kind's form is derived from its record"),
              ('literature/lessons/literature_leaf_extraction/leaf_record/the_record_of_one_experiment_keeps_what_was_reported_and_judges_nothing.py',
               'the record shape every kind shares'),
              ('literature/lessons/literature_spr_record/fact/the_experiments_stated_result_as_a_yes_or_no_fact.py',
               "the stated-result fact a passage saying nothing moved is answered in, and why every kind's "
               'form asks for it beside its numbers'),
              ('literature/lessons/literature_transport_oocyte_two_electrode_converter/convert_transport_oocyte_two_electrode/transport_read_as_a_current_is_never_the_effect_the_questions_tie_the_charge_to_the_protein_and_the_substrate_and_each_recording_is_judged_on_its_own_physics.py',
               'the same transport sheet read through a current instead of an amount moved: charge flow is '
               'not substrate flow'),
              ('literature/lessons/literature_page_update/page_update/from_finalized_graders_to_scores_in_one_awaited_call.py',
               "where each kind's grader and converter are reached through one table keyed by the kind, so a "
               'new kind is scored once it adds its grader, its converter and their two entries'))}
