LESSON = {'topic': "The instruction of a family of measurement: one text for the model that fills the family's form, "
          'written in one manner for every family (what the experiment and each reading are, then how the '
          'readings relate, then the look-alike quantities to keep apart, and only then which printed spans '
          'hold the numbers, which code reads and computes), ending with what comes back and what the '
          'numbers never establish; the families differ in the misreadings each names and in a few '
          'adjustments for another kind of input',
 'use_when': 'writing the instruction a model reads before it fills the form of a reader of reported '
             'measurements (a rate, an amount, a binding constant, a time, a ratio, bars or levels on a '
             'picture, rows of a spreadsheet), where code reads the numbers from the source and does the '
             'arithmetic, and the danger is that a true number is read as something it is not: a look-alike '
             'quantity, an independent repeat, an isolated effect, a measured correction, or evidence of '
             'function',
 'files': ('task.py', 'episode.py'),
 'says': 'Point. Each family of measurement has one instruction (the TASK text of '
         "literature_<family>_prompt.py), plain text that the model reads when the family's population tool "
         'is offered. Every one is written the same way, and a designer writing the instruction for another '
         'reader keeps the manner and changes only the quantity and its misreadings:\n'
         '1. What the work is for and where it starts: what the selected experiment establishes about the '
         'studied molecule, from the supplied material and the evidence actually received. Thirteen of them '
         'add that a candidate annotation or a searchable name is not required; no code reads that sentence, '
         'it only widens where the model may begin.\n'
         '2. What the experiment actually was, before any number: organism, molecule, construct, '
         'preparation, experimental system, conditions and endpoint; the source organism kept from the '
         'expression host and the assayed construct from an inferred native protein; whether compared '
         'molecules replace one another or coexist; the intended change told from every other change. A '
         'shared paper, name, method, unit, figure or an equal value never shows that two numbers belong to '
         'one experiment, one measurement or one comparison.\n'
         '3. How the readings relate, each relation stated from the source and kept unknown or conflicting '
         'where the source does not settle it; a relation that is missing never erases a number that is '
         'usable on its own. Comparability outside the intended change is a separate question from isolation '
         'of the effect, and the intended change is never counted against the comparison.\n'
         '4. The look-alikes this family must keep apart, each named beside the confusion it guards (listed '
         'per file below).\n'
         '5. The numbers: the model nominates exact number and unit spans as printed; a limit keeps its '
         'direction, an approximation stays approximate, a printed zero is a report and a non-detection with '
         'no stated limit is neither zero nor a bound; no unit, spread, count, control or fit is borrowed '
         'from a neighbouring parameter, table or experiment; a missing operand stays null and is never '
         "filled with zero or one. Parsing, unit conversion, validation and arithmetic are code's, and "
         'nearly every instruction says so outright.\n'
         '6. Uncertainty and dependence: an SD, an SEM, a confidence interval and an untyped spread keep '
         'their own meanings; repeated representations, time points, aliquots and technical repeats are not '
         'independent preparations; equal values prove neither identity nor independence; a missing '
         'covariance stays unknown and is never zero; an estimated variance is not a known one; a model '
         'assumption is kept as an explicit conditional interpretation. Seven of them add that an exact '
         'quotation proves the source holds those words, not that the interpretation or the link is true.\n'
         '7. What comes back and what it is not: only the components the parent requested, with the '
         'qualifications they need and any useful partial result; a missing source fact told apart from a '
         'calculation not built; dependent representations (a ratio, its difference and its log; a '
         'reconstruction of a number from its own operands) counted as one contribution; and no probability '
         'of function, quality grade, target-transfer weight or annotation credit (every instruction says '
         "this but the gel's and the active-site's, whose operation descriptions say it). Continuing the "
         "work stays with the Episode's ordinary controller: no instruction offers a choice to stop, several "
         'name the ordinary controller or the parent as the owner of continuing, and four forbid a model '
         'call made only to compose a report.\n'
         'How the code meets it. The instruction is text only, no reader or calculator imports it, and most '
         "of the modules' docstrings say it is kept apart from the sheet, the readers and the calculators "
         "(the assay module's: importing it performs no reading, interpretation or model call). The family's "
         'form holds each meaning as a closed list in which unknown and conflicting are always open, tied to '
         'quotes, and has no field in which a measured number could be typed; the calculator fills a cell '
         'only when the relations it rests on are stated, so an unknown costs only the cells above it. The '
         "closed lists are written twice, in the instruction's words and in the reader's lists (for the "
         'assay family ENDPOINTS, ARRANGEMENTS, ASSAY_LITERAL_FIELDS and PRIMITIVE_ORDER); as read they '
         "agree, and a designer who adds a value changes both. The other design is the grader's instruction, "
         "whose questions are generated from the grader's own declaration. The stores of thirteen families "
         'keep back a quoted passage that shows a number the parent did not request (dropped whole in some, '
         'its numbers masked in others, and in some only the windows of a passage that the request names '
         'come back); the active-site, completion-time and product-partition instructions therefore ask for '
         'narrow meaning spans, so that a passage too wide costs the Episode the passage and not the parent '
         'a number.\n'
         'Why it is built so. The text guides what the model selects; what the reader accepts, the numbers '
         "and the formulas are code; the ion-discrimination store's own note says the numerical definitions "
         'are never prompt instructions. A sentence can therefore be changed to steer which passages the '
         "model selects without changing the reader's acceptance rules, the numerical values or the scoring "
         'formulas. What no code can check (what a printed interval means, which passage states a relation, '
         'which look-alike threatens this number) is said where the model reads it. Some instructions ask '
         "for distinctions that no field or cell holds (the channel's ion release and occupancy, the gel's "
         "competitor sequence and concentrations, the summary precision's purification tag, the endpoint "
         "signal's path length and dose, the product coupling's peroxide, the depletion family's identity of "
         'the arms): there the instruction is the only place the distinction lives, and a designer knows '
         'which distinctions a form or a cell will carry and which only the text holds.\n'
         'The adjustments, each with the circumstance that wants it.\n'
         '- A model layer over a saved sheet (binding model, binding interaction model, kinetic model). '
         'Wanted where a second operation applies a supplied statistical model to numbers a first operation '
         'already saved. The operation is chosen only for the committed sheet actually received and one '
         'scoped model source; the covariance must belong to the exact ordered estimates on the stated '
         'natural-log scale (a covariance on the concentration scale is not a log covariance); known, '
         'estimated and unknown covariance are kept apart, an estimated one giving a variance and a standard '
         'uncertainty and a likelihood or signed index needing a known one; no covariance or normal model is '
         'made from an error bar, a fit spread, a count or a claim of purity; the direction of the contrast '
         'is stated; unrequested operands stay behind scoped access. The plain kinetic instruction tells the '
         'model not to reach for its layer merely because a parameter or a contrast was asked.\n'
         '- Operands that are saved cells of other families (compiled assay, and its two-arm variant). '
         'Wanted where numbers already read by different readers are joined. The model names saved cells and '
         'declares, stage by stage, which corrections each number already carries (a net rate or a gross '
         'signal; contamination measured or background removed; an instrument recovery or an enzyme spike; a '
         'total or an active-site amount), so nothing is subtracted, calibrated or normalized twice; an '
         'operand that cannot be combined stays as evidence and only the combined result is empty; the '
         'uncertainty of a partial result is that of its own operands. The two-arm variant compares two arms '
         'on endpoints kept distinct, names an alternative explanation and its physical model, and sorts '
         'each assumption as supported or stipulated: a number resting on a stipulation is a conditional '
         'value, never a measured correction or proof of a cause.\n'
         '- A reader bound to one layout (parent depletion, stoichiometric balance, spreadsheet entries, raw '
         'replicate table). Wanted where the reader takes one workbook layout or mapped columns. The '
         'spreadsheet and raw-replicate instructions say which layout the reader takes, the raw-replicate '
         'one adding that it is not a general table parser; for depletion and the balance it is their '
         'operation descriptions that say so. The model names a row or cells and the file supplies every '
         'number; what the row cannot say stays unknown. The three rate instructions vary one reading by '
         'what the source carries: entries with no unit identity are counted as entries and get no standard '
         "error; a table that names each reading's unit and measurement has readings averaged inside their "
         'unit and a dependence (paired, independent, unknown) chosen before any standard error; a reported '
         'curve has its estimator chosen before any uncertainty is attached.\n'
         '- Reading a picture (figure bars, levels marked on a trace, gel lanes, a value printed in a '
         'figure). Wanted where code measures pixels the model points at. What the experiment is comes '
         'before any pixel; the instruction gives no value for a region, colour threshold, tolerance or axis '
         'point, because the Episode that has seen the picture chooses them; a bound from digitization or '
         'from the choice of boxes is never a sampling interval; darkness is not an amount; a printed value '
         "is nominated from the Episode's own view with how sure the reading is, and no character "
         'recognition or densitometry is done.\n'
         '- Many readings, each with its own misreading (measurement comparison). Wanted where one paragraph '
         'would bury the warnings. The questions and their closed answers are kept as data '
         "(INTERPRETATION_QUESTIONS, seventeen entries, each answer list equal to the form's list for that "
         'reading) and SCOPE_NOTES appends them after the instruction; the reported curve likewise gets its '
         'scope paragraph appended.\n'
         '- Sharing. BINDING_TASK is the instruction of two families (two ligands in one form, and four '
         'parameters in two forms); four tools each fill two families (kinetic and summary precision; figure '
         'and endpoint signal; spreadsheet entries and reported curve; compiled assay and two-arm '
         'assessment), so both instructions are shown wherever such a tool is offered, and each instruction '
         'says which question is its own.\n'
         '- Kept whole as a proposal (channel): seven paragraphs, wider than the cells built, which its '
         'docstring asks to be supplied whole wherever it is bound.\n'
         'Where it is shown: only when its tool is offered (the lesson on family_tasks); the experimental '
         'activity head calls grading_section with no tools, so its credit form shows no family '
         'instruction.\n'
         'Fixed numbers: none is a setting. The range from zero to one of a fraction (active site) defines '
         "the quantity; 'at least three titrations' (binding) is an example of a count that is not exact; "
         'the figure instruction gives no value on purpose.',
 'shows': 'from function_library.literature.literature_assay_prompt import ASSAY_TASK\n'
          'from function_library.literature.literature_kinetic_prompt import NATIVE_KINETIC_TASK\n'
          'from function_library.literature.literature_transport_prompt import TRANSPORT_TASK\n'
          '\n'
          "for paragraph in ASSAY_TASK.split('\\n\\n'):\n"
          "    print('-', paragraph.split('. ')[0])\n"
          "for name, text in (('kinetic', NATIVE_KINETIC_TASK), ('transport', TRANSPORT_TASK)):\n"
          "    sentences = text.replace('\\n\\n', ' ').split('. ')\n"
          "    print(name, '| starts:', sentences[0])\n"
          "    print('   ends:', sentences[-1])\n",
 'runs': 'python',
 'seen_in': (('literature/literature_assay_prompt.py',
              'ASSAY_TASK, the fullest of them: the endpoint list with what each is not (growth or abundance '
              'is not transport flux, binding is not catalysis, oxygen consumption shows neither product '
              'identity nor a coupling ratio), the arrangement list (a single preparation shows no purity; '
              'an abundance fraction is no universal reliability multiplier), the six operands q, g, k, E, '
              'u, v each with what it is not (a no-inhibitor reference is not a no-enzyme blank; a per-mg '
              'specific activity cannot supply an unnormalized rate or a molar amount), and the whole set of '
              'uncertainty sentences, among them that a distinct residual variance is only an additional '
              'component on the corrected scale (the reader refuses one that is the same measurement as an '
              'operand: residual_not_distinct_measurement)'),
             ('literature/experimental_activity_evidence_literature_assay_inputs.py',
              "ENDPOINTS, ARRANGEMENTS, ASSAY_LITERAL_FIELDS and PRIMITIVE_ORDER: the instruction's words "
              "typed again as the reader's closed lists"),
             ('literature/literature_amount_prompt.py',
              'AMOUNT_TASK: two circumstances, each with its rule: target and total protein of one stock '
              '(their ratio is a mass fraction under a same-stock relation, never validated purity or an '
              'active fraction, kept above one if it comes out so, and a nonpositive ratio is no denominator '
              'conversion) and nominal amounts in two arms (the difference qualifies comparability and is no '
              'amount-response correction or isolation); nothing is inferred from matching units; a '
              "mass-denominator factor is used only once the saved rate is shown to rest on this stock's "
              'total mass, and never twice'),
             ('literature/literature_active_site_prompt.py',
              'ACTIVE_SITE_TASK: a molecular weight per monomer or per complex, never a made-up coefficient; '
              'a nominal titrant kept from a standardized one, and chemical purity is not its active '
              'fraction; a fitted intercept may already count active sites and is not divided again by '
              'stoichiometry; sites per monomer is a fraction only with one site per monomer, intersected '
              'with zero to one, never clamped and unavailable when empty; a turnover already normalized to '
              'active sites gets no factor again; narrow meaning spans asked for'),
             ('literature/literature_binding_prompt.py',
              'BINDING_TASK (the text of two families): a competition IC50, a direct Kd, a Hill-fit Kd, an '
              'occupancy and a catalytic rate kept apart, no IC50 turned into a Kd without a supported '
              'competition model, binding is not activation, catalysis or transport; a greater-than '
              "parameter is not exact, not no binding, not infinity and not the top concentration; 'at least "
              "three titrations' is no exact count; a retained transcription is not character recognition. "
              'BINDING_MODEL_TASK: the model layer for two log estimates, with a censored likelihood only '
              'where the source states a threshold reporting mechanism; a larger IC50 is not automatically '
              'greater affinity'),
             ('literature/literature_binding_interaction_model_prompt.py',
              'the model layer for four estimates (two forms, two ligands each): the contrast direction '
              'stated as log(test/reference ligand) in the reference form minus that in the test form; '
              'shared fits stay shared; printed limits are not point observations, confidence bounds or '
              'bounds on the true parameters. Unlike the two-estimate layer, its calculator gives no '
              'censored likelihood (censored_joint_likelihood_unimplemented), so the instruction asks only '
              'that a source-defined reporting event be kept and an unknown one stay unknown'),
             ('literature/literature_kinetic_prompt.py',
              'NATIVE_KINETIC_TASK: Km, kcat and kcat/KM kept apart; one parameter answers a magnitude '
              'question with no second arm, and a missing denominator is kept, never a made-up reference, '
              'zero or preference; a ratio of reported protocols is not a common-condition preference; a '
              'higher Km is not automatically stronger affinity; a preparation count is not a statistical n; '
              'the model layer is not invoked without need'),
             ('literature/literature_kinetic_model_prompt.py',
              'KINETIC_MODEL_TASK: the layer over the plain kinetic sheet; selected only for the committed '
              'sheet and scoped model source actually received; native contrasts and their log-model forms '
              'are one dependent contribution'),
             ('literature/literature_kinetic_summary_precision_prompt.py',
              'KINETIC_SUMMARY_PRECISION_TASK, the plain kinetic reading adjusted to how precise one '
              'reported mean is (filled through the same tool): the physical preparation count kept from the '
              "statistical count; assumptions kept as explicit conditional interpretations; a mean's "
              'precision needs no normality, a Student-t interval does; a purification tag is not an assayed '
              'tag state; a control on another construct is no matched blank; an artificial substrate is no '
              'physiological preference'),
             ('literature/literature_calibration_recovery_prompt.py',
              'CALIBRATION_RECOVERY_TASK: a reporter-standard recovery told from an enzyme-activity spike; a '
              'common unit or a nearby row does not make the pair; an inverse correction needs a positive '
              'recovery and, for another measurement, evidence that matrix and endpoint are the same; '
              'precision, bias and attribution kept apart; a reported recovery that disagrees with the '
              'displayed amounts is kept, not reconciled. What the model states here decides whether the '
              'check is used at all: the compiled-assay reader takes a received recovery as the '
              'instrument-recovery operand only when its control is a reporter standard and its '
              'applicability is supported for the same matrix and endpoint (_intrinsic_reason in '
              'experimental_activity_evidence_literature_compiled_assay_inputs.py)'),
             ('literature/literature_channel_prompt.py',
              'CHANNEL_TASK, the proposal kept whole: current, current step, applied and reversal voltage, '
              'conductance and occupancy apart; salt-gradient and biionic measurements apart; an insertion '
              'packet, a conducting unit, a polypeptide and a pore apart; accumulated release, release '
              'fraction and initial flux apart, and a response faster than the dead time gives a bound; a '
              'closed-channel baseline is no protein-free control; current is charge flow, not flux of one '
              'ion'),
             ('literature/literature_compiled_assay_prompt.py',
              'COMPILED_ASSAY_TASK (operands are saved cells; which corrections each already carries) and '
              'COMMON_ASSESSMENT_TASK (two arms, product formation, reporter turnover, binding, saturation '
              'turnover and low-substrate efficiency kept apart, a named alternative with its physical model '
              'and its assumptions supported or stipulated): two families, one store and one tool'),
             ('literature/literature_completion_time_prompt.py',
              'COMPLETION_TIME_TASK: a time to an endpoint is not an incubation, a sampling time, a rate '
              'constant or a turnover; every other protocol change kept; a time conditioned on being a '
              'positive duration, an open zero as the lower edge of an upper limit, a printed zero allows no '
              'division; the ratio and its inverse say nothing of activity retained; narrow meaning spans '
              'asked for'),
             ('literature/literature_concentration_window_prompt.py',
              'CONCENTRATION_WINDOW_TASK: total reaction extent is not the fate of one product; agreement of '
              'two readouts is not attribution of catalysis to one molecule; an interval average is not an '
              'initial rate or a turnover constant; time points are not independent experiments; signs and '
              'disagreements kept and coordinates never moved; a timing sensitivity stays conditional'),
             ('literature/literature_controlled_response_prompt.py',
              'CONTROLLED_RESPONSE_TASK: the route covers only protein-present against protein-free or '
              'empty-vector arms, and a substrate or cofactor omission or an inhibitor reference goes to '
              'another route, never relabelled (the calculator empties a cell whose control is of any other '
              'arrangement: incompatible_control_arrangement); companion readings of one quantity are kept '
              "apart, never averaged or chosen favourably; a designated reading needs the source's "
              'statement; uncertainty from reading a graph is not sampling uncertainty; no Cartesian set of '
              'alternatives; the covariance roster kept whole; a shared control keeps its meaning when its '
              'number cancels; a derived-only return discloses no hidden raw value'),
             ('literature/literature_endpoint_signal_prompt.py',
              'ENDPOINT_SIGNAL_TASK: levels marked on a trace; an initial rate, an accumulated amount, an '
              'optical change and an equilibrium composition apart; reporter reduction is not product '
              'identity; a detected protein does not measure its activity and a limiting control does not '
              'report zero; a baseline extrapolation needs what defines it and whether the fast part '
              'completed; a correction already applied is not applied twice; graph resolution, physical '
              "variability and a fit's uncertainty apart; no missing path length inferred, and no nominal "
              'protein dose put in place of an unknown active amount; shares its tool with the figure '
              'family'),
             ('literature/literature_figure_prompt.py',
              'FIGURE_TASK: bar heights; coexisting sequential catalysts, a complex and a single molecule '
              'apart; a partner swap is not an omission or addback; a final coupled product is not an '
              'isolated upstream activity; the mean edge and axis before coordinates, a linear axis only, no '
              'value given for region, colour, tolerance or axis points; a crop inside a bar hides its edge; '
              'percentages not renormalized; no partner necessity from coupled bar differences'),
             ('literature/literature_gel_prompt.py',
              "GEL_TASK: each lane's actual composition; displayed intensity is not a calibrated amount and "
              "a negative corrected signal is kept; for competition, the competitor's sequence and "
              'displacement against sequence specificity; repeated displays, alternative boxes, several '
              'bands and independent preparations apart; numbers printed in tables go to other readers'),
             ('literature/literature_ion_discrimination_prompt.py',
              "ION_DISCRIMINATION_TASK: a paper-level summary does not become a construct's measurement; ion "
              'appearance, charge flow, author-inferred turnover and inferred permeability apart, and '
              'current identifies neither the ion nor the pore count; a threshold is not an observed rate or '
              'a confidence bound, and arithmetic on approximate thresholds is not a physical bound; a '
              'disagreement needs compatible endpoints before it is a contradiction'),
             ('literature/literature_measurement_comparison_prompt.py',
              'MEASUREMENT_COMPARISON_TASK: the model says what each of two estimates is and how they relate '
              'and never compares them in numbers, which the calculator does; an identical unit is not an '
              'identical estimand; a conversion between detected species needs a stated direction and '
              'coefficients, never an assumed one; protocol comparison, common-condition consistency and a '
              'conditional explanation of a discrepancy apart; a weak estimate can still show existence or '
              'dependence. INTERPRETATION_QUESTIONS: the readings kept as data'),
             ('literature/experimental_activity_evidence_literature_measurement_comparison_inputs.py',
              "the form's closed lists, which each answer list of INTERPRETATION_QUESTIONS equals value for "
              'value'),
             ('literature/literature_measurement_validation_prompt.py',
              'MEASUREMENT_VALIDATION_TASK: three links stated one by one (mean and precision of one '
              'population; the CV over that mean; the recovery pair of the same standard), never inferred '
              'from adjacent rows; arithmetic on displayed summaries is an estimate, never a reported or '
              'known error; within-run and between-run precision are not added; a reported Z-prime kept as '
              'printed, its re-expression one contribution, a value above one incompatible with the formula; '
              "a CV is not a control's SD; a precise reporter response is not product identity"),
             ('literature/literature_parent_depletion_prompt.py',
              'PARENT_DEPLETION_TASK: parent disappearance is not product formation, a rate or turnover; '
              'whether the controls isolate catalysis or only bound alternatives; no spread of a difference '
              'from per-arm spreads; the two contrasts reuse one active estimate; product and mass balance '
              'are other measurements'),
             ('literature/literature_product_coupling_prompt.py',
              'PRODUCT_COUPLING_TASK: product identity needs a standard, separation or mass spectra, and a '
              'reporter response or cofactor loss does not give it; a ratio of rates is a productive '
              'fraction only under a stoichiometric convention the source states, never a substituted one; '
              'the stoichiometric number is the one number its form takes, as an exact value with a status '
              "and quotes and marked an interpreted reaction account, not a measurement; the authors' "
              'percentage and the calculated one both kept, no rounding explanation assumed; the ratio times '
              'the same cofactor rate gives back the product rate, no new evidence; a residual by '
              'subtraction is no mass balance'),
             ('literature/literature_product_partition_prompt.py',
              'PRODUCT_PARTITION_TASK: an amount composition, a signal partition or unresolved; a '
              'composition is not a formation rate, a specificity or an attribution to one enzyme, and '
              'coexistence is not replacement; a sum of one is closure of the report, not a mass balance; '
              'one measurement identity per species; asking for a derived cell does not ask for its '
              'operands, so witnesses are kept short; an unbuilt propagation is no proof that the source '
              'gave no uncertainty'),
             ('literature/literature_rate_observation_prompt.py',
              'RATE_OBSERVATION_TASK (entries of a spreadsheet counted as entries, never experiments; the '
              'supported block layout; the same cells twice are one entry, equal values two; a cached '
              'formula result is no measured number; a CV needs a positive mean) and REPORTED_CURVE_TASK '
              'with REPORTED_CURVE_SCOPE_TASK (the estimator chosen before the uncertainty; four estimators '
              'apart; a covariance stays with its estimator; an amount-rate amplitude is not a turnover); '
              'one tool for both. The display and legacy_task_relevant in this file are taught in their own '
              'lessons'),
             ('literature/literature_rate_replicate_prompt.py',
              "RATE_REPLICATE_TASK: a table that names each reading's unit and measurement; readings "
              'averaged inside their unit and unit means weighted equally; a paired or independent model '
              'only when the experiment justifies it, never from row grouping; a group name with no rows is '
              'a request, not a fact; the display in this file is taught in its own lesson'),
             ('literature/literature_ratio_source_prompt.py',
              'SOURCE_RATIO_TASK: a wild-type label may be a tagged copy put back on a plasmid (the form '
              'holds it as a closed reference role: tagged_wt_complementation, endogenous_wt, '
              'other_reported_reference); a band or antibody signal can show comparable expression without '
              'measuring active amount or the endpoint; growth recovery and survival are different '
              "endpoints; a printed figure value nominated from the Episode's own view with its regions and "
              'a reading state (exact, ambiguous, unreadable, conflicting); a pair needs a common signal '
              'scale; a printed zero is not zero molecules; an unbuilt capability is not a finding that the '
              'source lacks the information'),
             ('literature/literature_stoichiometric_balance_prompt.py',
              'STOICHIOMETRIC_BALANCE_TASK: reported measurements kept apart from sums, weighted sums, '
              'ratios and remainders; a remainder is an inference under a stated one-phosphate-per-transfer '
              'premise, not an observation; two accounts sharing the same products are one measurement seen '
              'two ways; an in-range measurement is not a recovery score'),
             ('literature/literature_transport_prompt.py',
              'TRANSPORT_TASK: decide first whether both substrate conditions lie on the one fitted curve of '
              'the reported Km, never borrowing a fit; whole-cell uptake is not reconstituted transport and '
              'accumulated tracer is not initial flux; the shared Km is one uncertain quantity; the response '
              'is an operand for a correction, never a grade, and no reliability multiplier is added for a '
              'correction already applied'),
             ('literature/literature_task_families.py',
              'ROWS registers each instruction with its store, commission field and tool; SCOPE_NOTES '
              "appends the comparison questions and the curve's scope paragraph; family_tasks shows an "
              'instruction only when its tool is offered'),
             ('literature/literature_grading_instructions.py',
              "grading_section places the instructions of the offered tools after the grader's own words"),
             ('episodes/gene_annotation/experimental_activity_evidence/credit.py',
              'grading_section() is called with no tools, so no family instruction is shown'),
             ('literature/experimental_activity_evidence_literature_ion_discrimination_storage.py',
              'the note on the form of the returned cells: the numerical definitions are never prompt '
              'instructions'),
             ('literature/experimental_activity_evidence_literature_completion_time_storage.py',
              'a quoted meaning that overlaps a time the returned cell does not itself carry is withheld '
              'whole (withheld_time_operand), and a ratio cell carries neither time; the active-site store '
              'does the same for an amount (withheld_amount_operand)')),
 'leads_to': [('literature/lessons/literature_task_families/family_tasks/each_family_has_its_own_instruction_shown_only_when_its_reader_is_offered.py',
               'how an instruction is registered with its store and tool, and shown to the model only when '
               "that family's tool is offered"),
              ('literature/lessons/literature_perturbation_inputs/perturbation_population_schema/the_request_form_of_a_reader_has_no_field_for_a_number.py',
               'the form the instruction is filled into: places, quotes and closed meanings, and no field '
               'for a number'),
              ('literature/lessons/literature_gel_prompt/literature_gel_prompt/the_short_description_of_a_family_operation_says_what_it_reads_and_fills_and_last_what_it_never_does_and_no_code_shows_it.py',
               'the short description of the operation that eleven families keep beside this instruction, '
               'and what it adds about the input a reader accepts'),
              ('literature/lessons/literature_grading_instructions/grading_section/the_grading_instruction_is_built_from_the_graders_own_declaration_so_the_kinds_and_questions_it_shows_are_the_ones_the_form_takes.py',
               "the other design: a grading instruction whose questions are generated from the grader's own "
               'declaration instead of being typed twice'),
              ('literature/lessons/experimental_activity_evidence_literature_measurement_comparison_calculations/populate_measurement_comparison/the_path_of_a_comparison_from_a_models_selection_to_a_cell_a_judge_reads.py',
               'the path the stated readings of the comparison family take to a returned cell, where the '
               'seventeen questions are kept as data'),
              ('literature/lessons/experimental_activity_evidence_literature_binding_models/populate_binding_model/a_likelihood_ratio_only_under_a_declared_model_and_a_supplied_covariance.py',
               'what a model layer computes once the model has said which covariance and observation model '
               'hold: a likelihood ratio only under both')]}
