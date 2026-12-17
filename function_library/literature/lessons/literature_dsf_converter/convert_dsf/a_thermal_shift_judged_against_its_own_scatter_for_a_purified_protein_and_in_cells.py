LESSON = {'topic': 'A thermal shift, built once for a purified protein and once in cells: the shift of the melting '
          "temperature is judged by its size against the experiment's own scatter and the conditions it was "
          'read at, a constant from a series stays an apparent one, and a result with no constant travels '
          'beside the sheet as a statement; what was adjusted for cells and when a designer wants each '
          'adjustment',
 'use_when': 'grading or reading evidence from a method whose result is a difference from a reference (a '
             'melting temperature read alone and with a partner, a stabilisation against heat), mostly a '
             'yes/no statement and only sometimes a constant fitted from a series; deciding how such a '
             'difference is told from noise, what conditions it must be read under, what a form must keep '
             'beside it, and how the same piece is adjusted when the measurement moves from a purified '
             'protein into cells, a lysate or a tissue',
 'files': ('task.py', 'credit.py'),
 'seen_in': (('literature/literature_dsf_converter.py',
              'the purified-protein judge: _judge_shift lowers the clear-shift end with ln(1 + [L]/KD) '
              '(SHIFT_REFERENCE_OVER_KD); _judge_shift_over_spread is a criterion of its own; _judge_range '
              "adds KD over the protein concentration; _judge_heating_rate; the docstring's questions give "
              'the reason of every value'),
             ('literature/literature_cetsa_converter.py',
              'the in-cell judge: _judge_shift folds the shift over its scatter into one criterion as a '
              "second degree; _judge_temperatures (count and the Tm's distance from the ends of the sampled "
              "range); _judge_window (isothermal temperature against the unbound Tm); the docstring's "
              "'grader gaps' say why the occupancy scaling and the titration limit were left out"),
             ('literature/literature_dsf_grader.py',
              'what is recorded for the sheet: the signed shift (stated, else the two Tm values subtracted), '
              "the shift over the Tm's deviation with the basis of that deviation, the shift's ligand "
              "concentration over the KD, a stated 'no titration' recorded as one concentration, the heating "
              'rate, KD over protein'),
             ('literature/literature_cetsa_grader.py',
              'the same recording for cells: _format_fact and _counted_fact make the melt-curve, isothermal '
              'and cell-integrity questions not_applicable from the stated format or sample, only when the '
              'fact is unknown and no count (for the window, not both temperatures) is stated; the '
              'temperature margins and the isothermal distance are recorded as differences of stated '
              'numbers'),
             ('literature/literature_dsf_criteria.py',
              'eleven questions; shift_observed, shift_size and shift_over_spread are three separate '
              'questions; concentration_range is not_applicable with no KD'),
             ('literature/literature_cetsa_criteria.py',
              'thirteen questions; one thermal_shift question reads the shift and its scatter together; five '
              'control questions; three questions that belong to one format only'),
             ('literature/literature_dsf_record.py',
              'the declaration of the purified-protein form: SIGNED_QUANTITIES holds delta_tm alone; '
              'shift_ligand_concentration, protein_concentration and tm_spread_over_independent_experiments '
              'are kept because the judge needs them; Tagg, readout and tm_method are kept for the reviewer '
              'only'),
             ('literature/literature_cetsa_record.py',
              'the declaration of the in-cell form: no signed quantity, tm_shift being the stabilisation and '
              'above zero; sample_format and experiment_format as choices; the temperature range ends and '
              'count, the isothermal temperature; heating and incubation times kept for the reviewer only'),
             ('literature/literature_dsf_extraction.py',
              'validate_answer lets delta_tm alone be zero or negative; the MEANING of '
              'thermal_shift_observed leaves a fall unavailable, and delta_tm forbids subtracting two Tm '
              'values; shift_ligand_concentration is given only when the passage ties one concentration to '
              'the shift, and stays a field apart from the two ends of a series even when it is one of them'),
             ('literature/literature_cetsa_extraction.py',
              'validate_answer refuses any number at or below zero; the MEANING of tm_shift sends a fall '
              "away from the field, and melt_curve_measured keeps an isothermal run's single temperature "
              'from being answered no; isothermal_temperature is not the 37 degrees of the incubation, and '
              'vehicle_control_done needs a control sample named as run'),
             ('literature/literature_leaf_extraction.py',
              "INSTRUCTIONS['dsf'] and INSTRUCTIONS['cetsa']: the method described to the model and the "
              'look-alike numbers named as different fields'),
             ('literature/literature_row_contract.py',
              'WEIGHT_UNKNOWN_BY_TYPE and _BY_CRITERION (dsf 0.70, controls 0.80, regime 0.65; cetsa 0.65, '
              'controls 0.55), QUALITATIVE_LOG_RATIO 0.6 for both, the strength anchors of the two '
              'constants')),
 'leads_to': (('literature/lessons/literature_populated_grader/literature_populated_grader/the_judge_of_a_kind_makes_researched_values_gradual.py',
               'why every researched value here is the end of a gradual curve and carries its reason'),
              ('literature/lessons/experimental_activity_evidence_literature_assay_grading/grade_assay/a_converter_puts_one_kind_onto_the_common_sheet_of_its_class.py',
               'the combining rule, the variance rules, the empty roles and the qualitative effect, which '
               'both converters use as every kind does'),
              ('literature/lessons/literature_spr_record/fact/the_experiments_stated_result_as_a_yes_or_no_fact.py',
               'the stated-result fact, here shift_observed and engagement_observed, which alone makes the '
               'direction'),
              ('literature/lessons/literature_row_contract/weight_unknown/how_much_an_unstated_check_counts_is_set_per_kind.py',
               'how the weight an unstated check still counts is set per kind and per criterion, lower where '
               'an unstated control can leave the number uninterpretable'),
              ('literature/lessons/literature_page_update/page_update/from_finalized_graders_to_scores_in_one_awaited_call.py',
               "the whole scoring of a document this converter is one step of: each kind's grader, then its "
               'converter through one table, then who was measured and what was asked, the direction by '
               'class, the rows, the score and the credit'),
              ('episodes/lessons/gene_annotation/build_each_part_for_the_decision_it_serves.py',
               "step 3, choosing what each piece is judged against from what you actually have: the paper's "
               'own scatter as a question of its own where replicate wells give one, a second check used '
               'when given where a blot seldom does')),
 'says': 'The point. A thermal shift shows binding only indirectly: a partner that binds the folded protein '
         'more tightly than the unfolded one raises the melting temperature Tm, but a ligand can raise it '
         'without binding the site of interest, one that binds both forms equally shifts nothing, and a fall '
         'is a destabilisation, not a stabilisation. So the shift is judged as a difference from a '
         "reference: by its size, against the experiment's own scatter of the Tm, and under the conditions "
         'it was read at. A constant fitted from a series (an apparent KD of a purified protein, an '
         'engagement EC50 in cells, which moves with the heating temperature and time) is the effect, kept '
         'apart from a true dissociation constant by its measurement key (dsf_kd, cetsa_apparent_kd) and its '
         'native component; with no constant the effect stays empty '
         '(qualitative_assay_reports_no_binding_constant) and the result travels beside the sheet as '
         'qualitative_effect: the statement, the spans that state it, and the shift in degrees, which never '
         'becomes the effect because it is not on the nM scale. The piece is built twice: for a purified '
         'protein followed with a dye or its own fluorescence (dsf) and for cells, a lysate or a tissue '
         'where the soluble target is read after heating (cetsa). Both feed the ligand-binding sheet.\n'
         'What both do the same way. The shift is the stated one, else the Tm with the partner minus the Tm '
         'without (a stated shift wins; the form tells the model never to subtract the two itself). A shift '
         "at or below 0 is conflicting, because the paper's own numbers show no rise. A positive shift up to "
         "0.5 degrees is supported with degree 0: no credit, and not opposition, because only the paper's "
         'own scatter can call a shift no larger than the noise. Above it the degree rises linearly to the '
         'clear-shift end; linear because the shift grows with ln(1 + [L]/K), so equal steps of shift are '
         "equal fold steps of concentration over affinity, the same log scale as the constant's strength. "
         'When the paper states a standard deviation of the Tm, the shift over it is judged too: full at 3 '
         '(the usual three-deviation hit call; the deviation of a difference of two Tm values is the root of '
         'two times that of one, which 3 absorbs), conflicting at 1 or below, linear between. Whether that '
         'deviation is over independent experiments is a fact of the form of its own '
         '(tm_spread_over_independent_experiments): a deviation the paper says is only over wells or '
         'technical repeats leaves out the scatter between experiments, so a typical between-experiment '
         'deviation is added in quadrature before the quotient; one over independent experiments, or of '
         'unstated basis, is used as stated, because unknown is never opposition. A series is kept as its '
         'two ends and its count (a passage that gives only one concentration, or in cells only one heating '
         'temperature, states neither end); the count is judged against what the result asks of it: 3 '
         'concentrations show a dose dependence (proportional below), 5 are needed when a constant was '
         "fitted from them (convex below, (n / 5) ** 2, since below the fit's parameter count the data do "
         'not fix the constant). The range around the constant is judged on the occupancy x / (1 + x) of the '
         'lowest and highest concentration: full at 0.2 and 5 times the constant, conflicting at 1 on either '
         'side, the weaker side deciding; the occupancy scale is symmetric in fold distance (half and twice '
         'the constant both give 0.5) and steepest near the constant. The statement comes from the one '
         'stated-result fact alone, which is also a question of its own (shift_observed, '
         'engagement_observed): a shift stated as a number with that fact unknown is judged for its size but '
         'gives the statement not stated, so the number never makes the direction. A constant is only one '
         'this experiment gives; one cited from earlier work or another method, or several with no result '
         'named, leaves the field unavailable.\n'
         'What was adjusted for cells, and when a designer wants each adjustment.\n'
         '(1) The clear-shift end and the widening: 2.0 degrees and 0.5 degrees between experiments for a '
         'plate Tm; 3.0 and 1.0 in cells, because a blot or mass-spectrometry Tm scatters more than a plate '
         'Tm. A designer sets both from how well the readout reproduces.\n'
         '(2) The conditions of the shift. For a purified protein the clear-shift end falls with how far '
         'along the binding curve the shift was read: when shift_ligand_concentration and a KD are both '
         'stated it becomes 0.5 + 1.5 * ln(1 + x) / ln(1 + 5), x the concentration over the KD, and 2.0 from '
         'x = 5 up (the five times the constant at which the range takes a series as saturated), so a shift '
         'read at the KD is clear from about 1.1 degrees; the noise end stays absolute, since the '
         'reproducibility of a Tm does not depend on the ligand. In cells there is no such field: a melt '
         'curve is run at one, usually saturating, dose and its EC50 comes from a separate isothermal run, '
         'so the pair is almost never stated, in-cell shifts are known not to rank affinity, and a field '
         'almost always unavailable would only add a quote for the model to get wrong. A designer adds the '
         'field where the record often holds both the concentration of the result and a constant, and leaves '
         'it out where it does not.\n'
         '(3) Where the sampled temperatures can miss the transition. In cells the temperatures are a short '
         'chosen series, so the count is judged on a four-parameter sigmoid ((n / 5) ** 2, five leaving one '
         'residual degree of freedom) and, when the count, both ends of the range and a Tm are stated, each '
         "end's distance from the Tm values: full at 5 degrees (a transition runs from 10 % to 90 % soluble "
         'over about 10 degrees), linear below, conflicting at 0 or beyond, where the Tm was extrapolated '
         '(that 0 is fixed by definition). The isothermal temperature of a dose-response is judged against '
         'the unbound Tm: full within 5 degrees, conflicting at 12, where the unbound target sits on a '
         'plateau and no window is left; when both numbers are stated they decide over a stated yes. The '
         'purified kind judges instead the heating rate (full up to 2 degrees per minute, conflicting from '
         '10, where unfolding kinetics make the Tm depend on the rate; gentle because the shift is a '
         'difference of two scans at the same rate) and a clean single sigmoid as a fact.\n'
         '(4) Two formats in one kind. Cells are read as a melt curve, an isothermal dose-response, or both; '
         'the choices experiment_format and sample_format make the melt-curve question, the two isothermal '
         'questions and cell integrity not_applicable for the format or sample they do not belong to, only '
         'when the fact is unknown and no count (for the window, not both temperatures) is stated; a stated '
         'no always decides. A choice holds no span in the record, so such a not_applicable carries no '
         'references and says nothing of quality. The field text of melt_curve_measured keeps an isothermal '
         "run's single temperature from being answered no.\n"
         "(5) One concentration. For a purified protein a stated 'no titration' is recorded as one "
         "concentration (or the stated count) and gets the series' low partial credit, because a "
         'single-concentration screen is the commonest format of the method: a weakness, not opposition. In '
         "cells a dose dependence stated as absent is conflicting, as is the purified kind's "
         'shift_dose_dependent stated no.\n'
         '(6) The titration limit. For a purified protein a stated protein concentration joins the range as '
         'min(1, KD / [P]): a KD below it is only an upper bound, so credit falls in proportion and never to '
         'conflicting. In cells it is left out, because the cellular target concentration is almost never '
         'stated.\n'
         '(7) The controls. For a purified protein: the protein alone in the same buffer and vehicle (a '
         'solvent moves the Tm) and the ligand with the dye and no protein (a ligand can fluoresce, quench '
         'or bind the dye). In cells: vehicle, loading, and three that separate a direct engagement from a '
         'stabilisation that comes through the cell (a negative compound, a specificity control such as a '
         'binding-site mutant, competition or knockdown, and the total amount of the target), with cell '
         'integrity under calibration. An unstated control weighs 0.55 in cells and 0.80 for the purified '
         'kind (an unstated check of any other criterion: 0.65 in cells; 0.70 for the purified kind, 0.65 '
         'for its regime). The purified kind weighs more because a purified protein makes the reading '
         'cleaner; its apparent KD is still model-dependent and refers to the Tm, not to 25 degrees.\n'
         '(8) The sign of the shift. The purified form keeps delta_tm signed (the one quantity that may be '
         'zero or negative), so a stated fall reaches the judge with its own quote and is conflicting, while '
         'the stated-result fact is left unavailable for a fall and the statement is not stated. The in-cell '
         'form takes only numbers above zero: a fall is routed to target_engagement_shown = no (statement '
         'not detected), and a fall computed from two stated Tm values stays conflicting; its code comment '
         'says a fall in a one-target paragraph cannot be told from an indirect effect without a further '
         'control.\n'
         "(9) The scatter's place in the sheet. For a purified protein shift_over_spread is a member of its "
         'own in binding_parameter_definition, so a paper that states no deviation leaves that sheet '
         'criterion unknown; in cells the scatter is a second degree inside thermal_shift, and with none '
         "stated the shift's size alone decides. Build it from what the sources of your kind routinely give. "
         'Where the readout comes with replicate measurements as a matter of course (wells of a plate), the '
         "paper's own scatter is its control and a paper that leaves it out has left out something it had: "
         'make the difference over the scatter a question of its own, and let its absence leave the '
         'criterion unknown. Where the readout seldom yields a stated scatter (a Tm read from blots), fold '
         'the scatter in as a second degree used when given and let the size decide otherwise, because a '
         'question of its own would leave nearly every result unknown for want of a number its sources do '
         'not report.\n'
         'Beyond the verdicts, in the row contract: the evidence of both kinds is 0.6 in log terms (an '
         'effect on stability, not binding at a site; in cells possibly secondary to other targets); a '
         'statement in words alone counts a quarter of it, 0.15; a constant has no strength at 100 uM or '
         'weaker and full strength at 10 nM or tighter. The dependence keys differ: the purified kind hands '
         'the protein as the analyte, the in-cell kind the compound.\n'
         'Fixed numbers: every researched value above is a setting inside scoring code that trades how '
         "strictly the method's quality is graded; each is a named constant with its reason beside it, and "
         'no choice of an Episode turns on them. NM_PER_UNIT, the 0 of the temperature margin and '
         'SD_MIN_EXPERIMENTS (2: a between-experiment deviation needs two experiments before it becomes a '
         'variance) are fixed by definition.\n'
         'A designer facing another method whose result is a difference from a reference makes the same '
         "moves: judge the difference against the experiment's own scatter and widen a scatter that leaves "
         'out the variation between experiments; let the size that counts as clear follow the conditions it '
         'was read at where those are stated; check that a reported value lies inside what was sampled; '
         'choose the scale of a count from what the result needs; keep a constant derived from the '
         'difference apparent in its key; and let only the stated-result fact make the direction.',
 'shows': 'from function_library.literature import literature_dsf_extraction as dsf\n'
          'from function_library.literature import literature_cetsa_extraction as cetsa\n'
          'from function_library.literature.literature_dsf_grader import grade_dsf\n'
          'from function_library.literature.literature_cetsa_grader import grade_cetsa\n'
          '\n'
          'def blank(form):\n'
          "    return {name: {'status': 'unavailable', 'value': None, 'quote': None, 'support': None,\n"
          "                   'reason': 'not_stated_in_passage', **({'unit': None} if name in form.UNITS "
          'else {})}\n'
          '            for name in form.field_names()}\n'
          'def stated(answer, form, name, value, quote, unit=None):\n'
          "    answer[name] = {'status': 'stated', 'value': value, 'quote': quote, 'support': 'direct', "
          "'reason': None,\n"
          "                    **({'unit': unit} if name in form.UNITS else {})}\n"
          '\n'
          "chunk = 'The protein melted at 48.2 C alone and at 51.0 C with 50 uM of the ligand, a shift of "
          "2.8 C (SD 0.4 C over wells of one plate).'\n"
          'answer = blank(dsf)\n'
          "stated(answer, dsf, 'tm_apo', 48.2, '48.2 C alone', 'C')\n"
          "stated(answer, dsf, 'tm_ligand', 51.0, '51.0 C with 50 uM', 'C')\n"
          "stated(answer, dsf, 'delta_tm', 2.8, 'a shift of 2.8 C', 'C')\n"
          "stated(answer, dsf, 'shift_ligand_concentration', 50, '50 uM of the ligand', 'uM')\n"
          "stated(answer, dsf, 'tm_spread', 0.4, 'SD 0.4 C', 'C')\n"
          "stated(answer, dsf, 'tm_spread_over_independent_experiments', 'no', 'over wells of one plate')\n"
          'native = grade_dsf(dsf.record_from_answer(dsf.validate_answer(answer, chunk), chunk, 0, '
          "'dsf:paper:0-140', 'paper', 'claim'))['native']\n"
          "print(native['thermal_shift_c'], round(native['shift_over_spread'], 2), "
          "native['tm_spread_independent'])   # recorded for the sheet, which widens a wells-only scatter "
          'before judging\n'
          "print(native['interaction'])   # None: the shift is a number, but no fact states its direction\n"
          "answer['delta_tm']['value'] = -2.0\n"
          "print(dsf.validate_answer(answer, chunk)['delta_tm']['value'])   # the purified form keeps a "
          'stated fall\n'
          '\n'
          "chunk = 'Cells were heated from 40 C to 64 C at 8 temperatures; the Tm was 48.0 C with vehicle "
          "and 52.5 C with the compound.'\n"
          'answer = blank(cetsa)\n'
          "stated(answer, cetsa, 'temperature_lowest', 40, 'from 40 C', 'C')\n"
          "stated(answer, cetsa, 'temperature_highest', 64, 'to 64 C', 'C')\n"
          "stated(answer, cetsa, 'temperature_count', 8, 'at 8 temperatures', 'count')\n"
          "stated(answer, cetsa, 'tm_vehicle', 48.0, '48.0 C with vehicle', 'C')\n"
          "stated(answer, cetsa, 'tm_ligand', 52.5, '52.5 C with the compound', 'C')\n"
          'native = grade_cetsa(cetsa.record_from_answer(cetsa.validate_answer(answer, chunk), chunk, 0, '
          "'cetsa:paper:0-120', 'paper', 'claim'))['native']\n"
          "print(native['shift_celsius'], native['temperature_margin_low_c'], "
          "native['temperature_margin_high_c'])   # the shift worked out by code, and each end of the range "
          'from the Tm values\n'
          "stated(answer, cetsa, 'tm_shift', -2.0, '52.5 C with the compound', 'C')\n"
          'try:\n'
          '    cetsa.validate_answer(answer, chunk)\n'
          'except cetsa.ExtractionRefused as refused:\n'
          '    print(refused)   # the in-cell form takes only numbers above zero\n',
 'runs': 'python'}
