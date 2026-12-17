LESSON = {'topic': 'Transport read as an electrical current (oocyte two-electrode clamp, patch clamp of cells, planar '
          'lipid bilayer, solid-supported membrane): the current is never the effect, the questions tie the '
          "charge to the protein and to the substrate, and each recording's own physics is judged on the "
          'scale it gives; what was adjusted for each of the four and when a designer wants that adjustment',
 'use_when': 'building the record, form, questions, grader or converter of a method whose readout is a '
             'signal that stands for the claimed thing without being it (a current that is charge rather '
             'than the substrate, a signal whose size rides on how much material sits in the instrument), or '
             'adding another kind of an existing family where the same readout is taken in a different '
             'preparation; deciding which reported number can be the result, which other explanations each '
             "question must remove, how the instrument's own limits are judged, and how repeats at two "
             'levels are counted',
 'files': ('task.py', 'credit.py'),
 'seen_in': (('literature/literature_transport_oocyte_two_electrode_converter.py',
              'the plainest of the four: the Km first, else a stated fold over the control oocytes; a '
              'current is context only; JUDGES holds five judges (the share of the current over the '
              "control's that is the protein's, the current the clamp can hold, the series against the Km, "
              'batches, oocytes); the sd becomes a variance over the oocyte count alone; the current over '
              "the control's current is judged as a criterion and not entered as the sheet's attributed "
              'fraction'),
             ('literature/literature_transport_oocyte_two_electrode_criteria.py',
              'fifteen questions: six tie the current to the protein (control oocytes, their current, '
              'inactive mutant, expression, leak, same-oocyte baseline), two tie it to the substrate '
              '(non-substrate molecule, ion dependence), two ask whether the substrate itself moved and is '
              'native, five are the clamp and the sampling'),
             ('literature/literature_transport_oocyte_two_electrode_grader.py',
              'background_current: the control stated to show no current settles it before the two currents '
              "are read; currents put in nA, the series as multiples of the paper's own Km; independence of "
              'batches looked at before their count'),
             ('literature/literature_transport_oocyte_two_electrode_record.py',
              'every number above zero, so a current is a size with its direction as a plain choice and the '
              'holding voltage is only a fact; two facts take yes but never no (YES_ONLY); a turnover, a '
              'unitary conductance and the reversal voltage are deliberately not asked'),
             ('literature/literature_transport_oocyte_two_electrode_extraction.py',
              "MEANING keeps apart the current, the control's current, the fold and the one substrate "
              'concentration, and the oocytes from the batches'),
             ('literature/literature_transport_patch_clamp_converter.py',
              'the effect is a unitary conductance, else a charge rate, else a fold over control cells; '
              'judged: series resistance linear in R, seal linear in the leak conductance 1/R, reversal '
              'against the Nernst potential in mV, cells and preparations together; the response model is '
              'not selected'),
             ('literature/literature_transport_patch_clamp_criteria.py',
              'thirteen questions; two belong only to some effects and their silence is not applicable, not '
              'unknown, when those effects are not stated: single-channel events resolved (needed only by a '
              'unitary conductance) and driving force corrected (needed by a unitary conductance or a charge '
              'rate)'),
             ('literature/literature_transport_patch_clamp_grader.py',
              'a stated series resistance or seal is recorded and the procedure (compensation, leak '
              'subtraction) is read only when no value is stated, and a procedure stated as not done with no '
              'value is unknown, not conflicting; the reversal minus the Nernst potential kept signed'),
             ('literature/literature_transport_patch_clamp_record.py',
              'three voltages keep their sign (holding, reversal, Nernst); the seal may come in MOhm or '
              'GOhm; a current and a current density are not fields at all'),
             ('literature/literature_transport_patch_clamp_extraction.py',
              'the measured reversal potential kept apart from the calculated Nernst potential; cells or '
              'patches, not sweeps, are the count; a rate in ions per second is a charge rate only when the '
              'passage says each ion carries one charge'),
             ('literature/literature_transport_planar_bilayer_converter.py',
              'the effect is the unitary conductance, else a charge rate; judged: a stated conductance '
              'against its own current over the driving force on the log of the ratio, steps against the rms '
              'noise, the permeability ratio on a log scale that never opposes, events and bilayers; quote '
              'support applied to each member before the smallest degree is taken'),
             ('literature/literature_transport_planar_bilayer_criteria.py',
              'eleven questions: six plain facts, two that read a fact and numbers together (driving force, '
              'ion preference), three on numbers'),
             ('literature/literature_transport_planar_bilayer_grader.py',
              'a fact stated no fails first, then the numbers are worked out and handed on whatever the fact '
              'says, then the fact alone; the current over |V - Vrev| times 1000 is the conductance in pS, '
              'worked out only when the two voltages differ (with equal voltages the fact decides)'),
             ('literature/literature_transport_planar_bilayer_record.py',
              'two signed voltages, an unsigned unitary current, a conductance with its driving force '
              'already removed, an event count apart from a bilayer count'),
             ('literature/literature_transport_planar_bilayer_extraction.py',
              'rms noise, not peak-to-peak; a permeability ratio with an orientation (more permeant over '
              'less) that is never inverted for the model (given the other way round it is unavailable; '
              'given only as a bound, the bound is the value); a rate in ions per second is not the charge '
              'rate'),
             ('literature/literature_transport_ssm_electrophysiology_converter.py',
              'the effect is the Km, else the fold over an empty-liposome sensor or a jump without '
              'substrate; peak, charge and decay are context; judged: the decay against the solution '
              'exchange on the fraction of the peak that survives, the series against the Km, sensors, '
              'preparations'),
             ('literature/literature_transport_ssm_electrophysiology_criteria.py',
              'fourteen questions and none on the size of the current; whether transport is stated '
              'electrogenic; a reference jump on the same sensor so amplitudes compare between sensors'),
             ('literature/literature_transport_ssm_electrophysiology_grader.py',
              'specificity_control: any one of three controls stated done is enough; endpoint_stated never '
              'conflicts; sensors and preparations share one count function with independence first'),
             ('literature/literature_transport_ssm_electrophysiology_record.py',
              'the readout (peak or integrated charge) a plain choice that no question reads; the gold '
              'sensor is a preparation key of its own'),
             ('literature/literature_transport_ssm_electrophysiology_extraction.py',
              'seven look-alike numbers of one experiment, a sensor apart from a preparation, six controls '
              'that are different facts'),
             ('literature/literature_transport_response_direction.py',
              'select_transport_effect takes the first stated in TRANSPORT_EFFECT_ORDER; the strength of the '
              'chosen effect is read there, not in these converters'),
             ('literature/literature_row_contract.py',
              'WEIGHT_UNKNOWN_BY_TYPE and WEIGHT_UNKNOWN_BY_CRITERION for the four kinds, their magnitude of '
              'a stated result, TRANSPORT_EFFECT_ORDER and TRANSPORT_STRENGTH_ANCHORS'),
             ('literature/literature_leaf_extraction.py',
              'the instruction text of each of the four kinds: a text that reports no such experiment makes '
              'every field unavailable')),
 'says': 'Four kinds of experiment read transport as an electrical current: a two-electrode voltage clamp of '
         'oocytes that make the protein, a patch clamp of cells that make it, a purified protein in a planar '
         'lipid bilayer, and proteoliposomes on a solid-supported membrane (SSM) hit by a substrate jump. A '
         'current is a flow of charge, not of the substrate, and its size rides on things that are no '
         'property of the protein. All four are therefore built the same way. The current is never the '
         'effect: the effect is a quantity that does not depend on how much protein there is (an apparent '
         "Km, a fold over the paper's own control, the conductance or the charge rate of one channel), and a "
         'current is kept only to judge the recording. The questions each remove one other explanation of '
         'the current: what ties it to the protein and not to the host or the instrument, what ties the '
         'charge to the claimed substrate or ion, and whether the substrate is the native one or was itself '
         "seen to move. The recording's own physics is judged: each number that says whether the current is "
         "the protein's is recorded by the grader and judged by the converter on the scale the physics "
         'gives. And repeats are counted at two levels, the independent unit and the observations within it. '
         "What every kind's record, grader and converter share is taught in the pattern lessons this leads "
         'to; below is what is particular to reading a current, and how each of the four was adjusted.\n'
         '\n'
         'Why the current is never the effect, in each. Oocyte clamp: the size depends on how much protein '
         'the oocyte made, which differs from batch to batch. Patch clamp: on the expression, the cell size '
         'and the voltage; the record does not even hold a current or a current density. SSM: on how much '
         'protein sits on the sensor; the voltage is not clamped and the current is a transient coupled '
         "through the sensor's capacitance. Bilayer: the current depends on the voltage, so the effect is "
         'the conductance with the driving force already removed. Which effect is taken when several are '
         'stated is the class order of select_transport_effect: the Km first (it needs neither the amount of '
         "protein nor a control's background), then the unitary conductance, the charge rate, the fold. A "
         'fold is used only as stated, never worked out from two currents. When no effect is stated, the '
         "paper's own yes or no on a current above its control fixes the direction. The variance of the "
         "effect divides a standard deviation by the count of the method's sampling unit: the oocytes (only "
         'that count is needed, since in oocyte papers the n of a mean is the oocytes and a converted '
         'variance only lowers the strength), the cells (with the replicates verdict supported), the '
         'independent bilayers, the sensors (each with its verdict supported). In the bilayer only the '
         'conductance has a spread field, so a charge rate never gets a variance.\n'
         '\n'
         'Tying the charge to the substrate is where the four differ most, because each method has its own '
         'handle on it. The oocyte clamp asks whether the substrate itself was seen to move (a tracer or a '
         "chemical analysis) and whether it is the native one, both feeding the sheet's question whether "
         'this endpoint addresses the claim that the protein moves the substrate, beside a non-substrate '
         'molecule and an ion dependence. The patch clamp asks for an ion substitution and judges the '
         'measured reversal potential against the Nernst potential of the claimed ion. The bilayer asks for '
         'a bi-ionic gradient and judges the permeability ratio, and asks nothing on the native substrate '
         "(the assertion's relevance is not selected). The SSM asks whether the transport is stated "
         'electrogenic, because an electroneutral transporter gives no current and an absent current is then '
         'not an absent transport; the oocyte converter carries the same remark but asks no such question. '
         'Tying the current to the protein and not to its surroundings follows what else makes a current '
         "there: the host's own channels and transporters (control oocytes or cells that do not make the "
         'protein, an inactive mutant, expression shown, a substrate-free recording, a blocker), a leaking '
         "oocyte or seal, a contaminating channel in a purified preparation (the bilayer's blocker and "
         'purified-protein questions, which a protein-free bilayer cannot answer), or the solution exchange '
         "over a sensor, which gives a transient even without transport (the SSM's empty-liposome sensor and "
         'the measured exchange artefact).\n'
         '\n'
         'The physics judged, kind by kind; every judge is full at a researched good value and falls to none '
         'at the value where the number no longer means what it should, on the scale the harm is '
         "proportional to; a value at or beyond that far end is conflicting, because the paper's own numbers "
         "then show the standard is not met, except the counts and the bilayer's permeability ratio, which "
         'only lower the degree.\n'
         "- Oocyte clamp. The current over the control oocytes' current, on the share that is the protein's, "
         "1 - 1/ratio: full at 10 (the oocyte's own part is then about the spread of expression), none at 1, "
         "and at or below 1 the paper's own numbers show the protein adds nothing, so conflicting. The "
         "current itself, linear in the current, full up to 2 uA and none at 20 uA: the clamp's voltage "
         "error is the current times about 1 kOhm, 2 mV against the 25 to 60 mV that changes a carrier's "
         'current e-fold to tenfold, and 20 uA is twice what the usual amplifiers pass, so at or above it '
         'the clamp did not hold its voltage. The series against the Km, below. Batches min(1, sqrt(n/3)) '
         'when independence is stated yes; oocytes min(1, sqrt(n/6)), not tied to independence, because the '
         'count limits only the within-batch precision.\n'
         '- Patch clamp. The series resistance, linear in R, full up to 5 MOhm and none at 30 MOhm (an error '
         'I x Rs of 5 and 30 mV at an assumed whole-cell current of about 1 nA; the current is not asked, so '
         'a larger one is judged too kindly; a stated compensation does not rescale a stated value, because '
         'its percent is not asked). The seal, linear in the leak conductance 1/R and not in R, full from 1 '
         'GOhm (60 pA at -60 mV) and none at 0.1 GOhm (600 pA, as large as a small whole-cell current); 0.5 '
         "GOhm gets about 0.89. The reversal potential, linear in its absolute distance from the paper's own "
         'Nernst potential, full within 5 mV (junction potentials and solution errors) and none at 60 mV '
         '(about 58 mV per tenfold permeability ratio of a monovalent ion; the valence is not asked). Cells '
         'min(1, sqrt(n/5)) and preparations min(1, sqrt(m/3)), the smaller of those stated, and only when '
         'independent preparations are stated yes.\n'
         '- Planar bilayer. A stated conductance against the one its own unitary current and driving force '
         'give, on |ln| of their ratio in either direction: full up to a factor 1.1 (rounding, and a chord '
         'against the slope of a rectifying channel), none at 3 (what dividing by the holding voltage alone '
         'gives when the reversal potential is two thirds of it), conflicting beyond. The unitary current '
         'over the rms noise, linear, full from 5 and none at 1 (a half-amplitude threshold sits ratio/2 '
         'noise deviations from the baseline), conflicting at or below 1. The permeability ratio, only when '
         'the paper says the named ion is the preferred one, linear in its log from none at 1 to full at 10; '
         'at 1 or below the degree is 0 and the verdict stays supported. Events min(1, sqrt(n/30)), never '
         'tied to independence; bilayers min(1, sqrt(n/3)) when independence is stated yes.\n'
         '- SSM. The decay of the transient against the solution exchange (taken as 10 ms, which most papers '
         'do not state): with r the exchange time over the decay time, a first-order exchange leaves the '
         'fraction r^(r/(1-r)) of the true peak; the degree is linear in that fraction from full at r = 0.1 '
         '(about 0.77 of the peak; a constant loss cancels in a Km, a ratio of peaks) to none at r = 1 '
         '(1/e), conflicting at or above. The series against the Km as in the oocyte clamp (six '
         'concentrations are easy, since one sensor carries many jumps). Sensors min(1, sqrt(n/3)), '
         'preparations min(1, sqrt(n/2)), lower because a reconstitution costs more; each only when its '
         'independence is stated yes. No question asks whether the peak or the charge is large enough: its '
         'size has no scale of its own.\n'
         'The series against the Km, shared by the two kinds whose effect can be a Km: the count of '
         'concentrations is full at 6 and none at 2 (two are used up by the two parameters of the '
         'hyperbola), linear between, and only lowers the degree; the highest and lowest concentration, put '
         "by the grader as multiples of the paper's own Km, are judged on the fractional saturation S/(S + "
         'Km), the top full from 10 Km (10/11; the largest current is a free amplitude known only by '
         'reaching it) and the bottom full up to 0.2 Km (1/6), each none and conflicting at the Km itself; '
         'the bottom is judged only when it differs from the top.\n'
         '\n'
         'Adjustments a designer takes for another method.\n'
         '- The order of a stated fact and the number that tests it is chosen by how the two relate. Where '
         'the paper can state outright what the number only stands in for, the fact settles first and the '
         'number is read only when the fact is silent (the oocyte control stated to show no current). Where '
         'a procedure only makes the number matter less, the stated number ranks and the procedure counts '
         "only without it (the patch clamp's series resistance against compensation, its seal against leak "
         'subtraction). Where the fact and the numbers say the same thing and the numbers can show against '
         'it, a stated no fails first, the numbers are then worked out and handed on whatever the fact says, '
         "and the fact decides alone only without them (the bilayer's driving force and ion preference).\n"
         '- Where several different controls each answer one question, any one stated done is enough and '
         "only all stated as not done conflicts (the SSM's non-substrate jump, blocker and ion "
         'substitution); the oocyte and patch kinds ask each such control as a question of its own, where a '
         'stated no fails.\n'
         '- Where a check belongs only to some of the quantities a paper may report, its silence is not '
         'applicable when none of them is stated, so a paper is not marked down for a check its result never '
         "needed (the patch clamp's single-channel events and driving-force correction).\n"
         '- Where a low value shows only that a thing is not the best and not that the claim is false, the '
         "far end gives degree 0 and stays supported (the bilayer's permeability ratio: no selectivity still "
         'passes the ion).\n'
         '- Where two numbers should agree up to a factor, judge the log of their ratio, not their '
         "difference (the bilayer's driving force); where the harm is proportional to a conductance, judge "
         'on 1/R (the seal); where a number has an additive error, linear (the series resistance, the '
         'reversal distance, the clamp current).\n'
         '- A count of the independent unit counts only when its independence is stated yes and a stated no '
         'fails before the count is read; a count of observations within it is judged on its own and never '
         'conflicts (oocytes within batches, events within a bilayer). The patch clamp ties both its counts '
         'to one independence fact and takes the smaller degree.\n'
         '- A form whose numbers must be above zero keeps a current as a size, with its direction as a plain '
         "choice (oocyte) or with no direction at all (the SSM's peak and charge), or gives the sign only to "
         'the numbers whose sign carries the meaning (the voltages of the patch clamp and the bilayer). A '
         'fact a passage can only state as done takes yes but never no, so a no is never read into silence '
         "(the oocyte's control showing no current and holding voltage stated).\n"
         "- The bilayer converter applies the quote support to each member's verdict before the smallest "
         'degree is taken; the other three apply the weakest support of all members to the combined '
         'verdict.\n'
         '\n'
         'How much an unstated check counts, and the magnitude of a stated result. In all four the '
         'background and the specificity questions are among the lowest weights when unstated, since a host '
         "or instrument current counted as the protein's, or charge counted as the claimed substrate or ion, "
         'gives a wrong direction. Oocyte clamp: default 0.80; background and specificity 0.70, the endpoint '
         'addressing the claim 0.65, attribution 0.75; magnitude 1.2. Patch clamp: default 0.80; background '
         '0.65, attribution 0.70, specificity 0.60, calibration 0.90 (exclusion criteria are often applied '
         'unstated); magnitude 1.2. Planar bilayer: default 0.85 (an intensive readout of a purified protein '
         'in a defined bilayer); background and attribution 0.75 (a contaminating channel), specificity '
         '0.80; magnitude 1.4. SSM: default 0.70 (the amplitude is relative and rests on its controls); '
         'background and specificity 0.60 (a jump over an empty sensor also gives a transient), the '
         'reference jump 0.70; magnitude 1.3.\n'
         '\n'
         'Fixed numbers. Every limit, full-credit count and weight above is a setting inside scoring code, a '
         'named constant with its reason beside it, marked for an expert to correct, with the literature '
         "figures behind it marked as not checked against a paper. Each trades how strictly one method's "
         'recording is graded; no decision of an Episode turns on one, since an Episode sees only the '
         'verdicts and degrees that come out. The unit factors (nM, uM, mM; nA, uA; pA, nA; pS, nS; MOhm, '
         'GOhm; ms, s), the 1000 pS of 1 pA over 1 mV and the 1/e limit of the surviving peak are exact.',
 'shows': 'from function_library.literature.literature_transport_oocyte_two_electrode_grader import '
          'grade_transport_oocyte_two_electrode\n'
          'from function_library.literature import literature_transport_oocyte_two_electrode_record as ooc\n'
          'from function_library.literature.literature_transport_planar_bilayer_grader import '
          'grade_transport_planar_bilayer\n'
          'from function_library.literature import literature_transport_planar_bilayer_record as bil\n'
          '\n'
          '# an oocyte clamp: 0.5 uA over a control of 50 nA; the grader puts both in nA, hands on their '
          'ratio and the current, and judges neither\n'
          "quantities = {n: ooc.unavailable(ooc.UNITS[n][0], n, 'not_stated_in_passage') for n in "
          'ooc.QUANTITIES}\n'
          "quantities['current'] = ooc.point(0.5, 'uA', 'current', ['span_i'])\n"
          "quantities['control_current'] = ooc.point(50, 'nA', 'control_current', ['span_c'])\n"
          "facts = {n: ooc.fact('unknown') for n in ooc.FACTS}\n"
          "record = {'experiment_ref': 'e1', 'source_ref': 's1', 'assertion_ref': 'a1', 'preparations': "
          "dict.fromkeys(ooc.PREPARATION_KEYS), 'quantities': quantities,\n"
          "          'concentration_series': ooc.unavailable('uM', 'concentration_series', "
          "'not_stated_in_passage'), 'spread_kind': None, 'current_direction': 'inward',\n"
          "          'choice_support': {'spread_kind': None, 'current_direction': 'direct'}, 'facts': facts, "
          "'spans': {}}\n"
          'graded = grade_transport_oocyte_two_electrode(record)\n'
          "assert graded['native']['current_over_control'] == 10.0 and graded['native']['current_nA'] == "
          '500.0\n'
          "assert graded['reasons']['background_current'] == 'control_current_recorded_for_the_sheet' and "
          "graded['reasons']['clamp_current_range'] == 'current_recorded_for_the_sheet'\n"
          "facts['control_shows_no_substrate_current'] = ooc.fact('yes', ['span_none'])\n"
          "assert grade_transport_oocyte_two_electrode(record)['criteria']['background_current'] == "
          "{'status': 'supported', 'support_refs': ['span_none']}   # the stated fact settles first\n"
          '\n'
          '# a bilayer recording that states 70 pS where its own 4 pA at 100 mV against a reversal potential '
          'of 20 mV gives 50 pS: both are handed on\n'
          "quantities = {n: bil.unavailable(bil.UNITS[n][0], n, 'not_stated_in_passage') for n in "
          'bil.QUANTITIES}\n'
          "quantities['unitary_conductance'] = bil.point(70, 'pS', 'unitary_conductance', ['span_g'])\n"
          "quantities['unitary_current'] = bil.point(4, 'pA', 'unitary_current', ['span_i'])\n"
          "quantities['holding_voltage'] = bil.point(100, 'mV', 'holding_voltage', ['span_v'])\n"
          "quantities['reversal_potential'] = bil.point(20, 'mV', 'reversal_potential', ['span_r'])\n"
          "facts = {n: bil.fact('unknown') for n in bil.FACTS}\n"
          "facts['driving_force_corrected'] = bil.fact('yes', ['span_d'])\n"
          "record = {'experiment_ref': 'e2', 'source_ref': 's2', 'assertion_ref': 'a1', 'preparations': "
          "dict.fromkeys(bil.PREPARATION_KEYS), 'quantities': quantities,\n"
          "          'spread_kind': None, 'choice_support': {'spread_kind': None}, 'facts': facts, 'spans': "
          '{}}\n'
          'graded = grade_transport_planar_bilayer(record)\n'
          "assert (graded['native']['stated_conductance_pS'], "
          "graded['native']['current_over_driving_force_pS']) == (70.0, 50.0)\n"
          "assert graded['reasons']['driving_force_correction'] == 'driving_force_recorded_for_the_sheet'   "
          '# the numbers are tested although the fact says yes',
 'runs': 'python',
 'leads_to': (('literature/lessons/literature_populated_grader/literature_populated_grader/a_grader_for_each_kind_records_facts_and_judges_no_number.py',
               'the pattern every grader of the four follows: a fact decided only where the source itself '
               'answers it, and every number that would be compared with a limit handed on to the sheet'),
              ('literature/lessons/literature_populated_grader/literature_populated_grader/the_judge_of_a_kind_makes_researched_values_gradual.py',
               'why each judged number is a researched value made gradual, and the questions asked of each'),
              ('literature/lessons/experimental_activity_evidence_literature_assay_grading/grade_assay/a_converter_puts_one_kind_onto_the_common_sheet_of_its_class.py',
               'what every converter does the same: the sheet, the combining of members, the variance rules, '
               'the null roles'),
              ('literature/lessons/literature_itc_criteria/literature_itc_criteria/one_readable_declaration_of_what_a_grader_asks.py',
               "the form every kind's criteria file has"),
              ('literature/lessons/literature_leaf_extraction/leaf_record/the_record_of_one_experiment_keeps_what_was_reported_and_judges_nothing.py',
               "the shape every kind's record shares"),
              ('literature/lessons/literature_leaf_extraction/answer_schema/the_form_a_model_fills_for_a_kind_is_that_kinds_grader_input.py',
               'how each of the four forms is derived from its record'),
              ('literature/lessons/literature_spr_record/fact/the_experiments_stated_result_as_a_yes_or_no_fact.py',
               'the stated-result fact that fixes the direction when no effect is stated'),
              ('literature/lessons/literature_direction/direction_and_ratio/a_measured_result_supports_by_where_its_best_determined_quantity_sits_on_its_own_scale_and_only_a_stated_non_detection_opposes.py',
               'which stated effect is taken, in the class order with the Km first, and how its strength is '
               'read on its own scale'),
              ('literature/lessons/literature_resolution/criterion_resolution/one_verdict_read_as_weight_for_the_score_and_as_resolution_for_credit.py',
               'how the verdicts and degrees made here are read as weight and as resolution'),
              ('literature/lessons/literature_row_contract/weight_unknown/how_much_an_unstated_check_counts_is_set_per_kind.py',
               'where the unknown weights named here are set'),
              ('literature/lessons/literature_transport_cell_tracer_uptake_converter/convert_transport_cell_tracer_uptake/transport_read_as_an_amount_moved_is_judged_on_how_far_its_time_course_had_run_what_ties_it_to_the_protein_and_which_numbers_describe_only_the_preparation.py',
               'the other side of the class: a readout that is the amount of substrate moved, where no '
               'question has to tie charge to substrate'),
              ('literature/lessons/literature_page_update/page_update/from_finalized_graders_to_scores_in_one_awaited_call.py',
               "where each kind's grader and converter are reached through one table keyed by the kind, so a "
               'new kind is scored once it adds its grader, its converter and their two entries'))}
