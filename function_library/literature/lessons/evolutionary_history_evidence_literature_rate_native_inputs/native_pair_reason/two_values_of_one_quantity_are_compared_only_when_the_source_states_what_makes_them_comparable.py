LESSON = {'topic': 'Two printed values of one quantity are compared (difference, ratio, log ratio, inverse) only when '
          'the source states what makes them comparable; each value keeps its own cell whatever the pair, '
          "and each kind of quantity adjusts what 'comparable' requires, which values the arithmetic may "
          'take, and what the comparison is not',
 'use_when': 'comparing two numbers read from documents (a reference arm and a test arm, a numerator and a '
             'denominator, two shares of one whole, an expected and a found amount, two ligands or two '
             'forms) by a difference, a ratio, a log ratio or an inverse, where the numbers are worth '
             'comparing only if the source says they measure the same thing in the same terms, where one '
             'printed number must never become two observations, and where an unmet condition should leave '
             'an explained empty cell rather than a guess or a refusal of the whole sheet',
 'files': ('task.py', 'credit.py'),
 'says': "Point: a calculator that compares two values read from a source fills each value's own cell from "
         'that value alone, and fills the cells that compare them only after an ordered list of checks, the '
         'first failing check being the one reason every pair cell carries. The checks ask whether the '
         'source, through the meanings the Episode selected with quotes, says the two values measure one '
         'quantity in the same terms, and whether they are two observations and not one. native_pair_reason '
         'is the plainest form of it: it returns nothing when two rates may be compared and otherwise the '
         'first of five fixed words. Eight calculators of measurement build the same thing, each adjusted to '
         'its quantity; the calculator pattern itself (cells with formula, origin and reason, no threshold, '
         'no grade, no credit) is the pattern lesson it leads to.\n'
         'What is the same in all of them.\n'
         '(1) Each value stands alone first. Its cell is filled whenever it was read as a usable number and '
         'is empty with its own reason otherwise (not found, no unit, a unit outside the table, a conflict); '
         'nothing about the pair ever empties it, so a missing relationship never erases a number the source '
         'reported. A printed limit is never made a point: its own cell keeps the threshold and its '
         'direction with the value empty, except that the binding contrast holds the printed threshold as '
         'the value with its relation (status reported_limit) and the time sheet holds it as a bounded '
         'interval.\n'
         "(2) The pair is checked in a fixed order (each member's own, close to this one) and every pair "
         'cell names the first failure: an operand unusable on its own; then the stated meanings and '
         'relationships the quantity needs, each a value from a closed list the Episode chose with quotes '
         "behind it, where 'unknown' and 'conflicting' block exactly as 'different' does, because the reader "
         "never assumes two values alike; then that the two operands' kinds, bases or units fit the "
         'comparison; then that they are not one observation. One observation is caught two ways: the same '
         'printed number (a key made from the exact byte positions of the numeral) or the same passage the '
         'Episode named as identifying the physical measurement (a second key, compared only when one was '
         'given). Two equal numbers printed in two places stay two. These are empty cells and not errors, so '
         'whatever does not need the missing fact survives.\n'
         '(3) Nothing is completed by a guess: no relationship, basis, molecular weight, stock or '
         'denominator is inferred from matching units, neighbouring rows or similar names. A shared unit is '
         'a check a pair must pass (amounts, rates), never a reason to compare.\n'
         '(4) What is held the same is what makes the two numbers one quantity (endpoint, normalization, '
         'parameter definition, basis, denominator, dimension of the unit); what the comparison is meant to '
         'vary (the preparation, the arm, the ligand, the form, the substrate) is left free, and at most the '
         "source must say what it is. The rate reader's subject relation, for one, decides only whether the "
         "sheet names one shared subject; a time comparison accepts a preparation relation of 'same' or "
         "'different' and refuses only an unknown or conflicting one.\n"
         '(5) The derived cells are forms of one comparison (a ratio and its inverse, a ratio and its log, '
         'recovery and bias), and the sheets say so among their limits or qualifications, together with what '
         'the numbers are not; where a sheet has a field for annotation credit or for a count of independent '
         'preparations, it is null. Two sheets carry no such mark: the binding contrast says it only in its '
         'docstring, and the rate sheet, whose retained fraction and fractional decrease are one minus each '
         'other, says it nowhere.\n'
         'Why: the modules say that interpretation, custody and unit conversion happen before this boundary '
         'and that the calculator proves neither identity nor protocol comparability; it can only refuse to '
         'compare what the selection did not state. Relabelling one row or one printed number as the other '
         'arm cannot make an independent comparison, even when the values happen to be equal.\n'
         'The variations, quantity by quantity.\n'
         'Rates (native_pair_reason; populate_rate_contrast). From quoted spans: endpoint and normalization '
         "must each be stated 'same' (same, different or unknown; same and different need quotes), then "
         'reused_source_observation; units of two dimensions (amount per time against concentration per '
         "time) give incompatible_rate_dimensions, which replaces any of those reasons. The arms' own "
         "reasons come first, and the pair's first only when the interval arithmetic is asked for "
         '(native_bound_version). From a table the caller mapped the columns, so differing printed endpoint '
         "or normalization text, or units of two dimensions, raise as the caller's error, and two rows that "
         'differ but share one source identity (one row listed under both arms among them) give '
         'conflicting_source_identity; exact copies of a row collapse into one. Cells: the two rates in the '
         'base unit, difference, retained fraction, fractional decrease; a reported SEM of an arm is kept '
         'without a model, while the standard error of the difference and the profile need a declared '
         'dependence and observation model.\n'
         "Amounts. Only two kinds of comparison, a closed list: a target protein's mass estimate over the "
         'total protein mass estimate of one stock (both mg/ml, measured or estimated, stock_relationship '
         "'same'), or the nominal molar amounts put into two arms (both uM, both nominal). Before the kind's "
         'own check: each qualification known, the comparison kind and pair_relationship known, each basis '
         'supported, one unit, two observations. Values are not clamped: a target-over-total ratio above one '
         'or a negative noisy estimate stays. Not purity, an active fraction, a contaminant concentration, a '
         'correction of the response to amount, or isolation of the effect. The stock kind alone gets the '
         'reciprocal as a mass-denominator factor, only for positive estimates, never applied to a rate '
         'here: the factor is conditional on a rate of the same stock whose denominator is the total protein '
         'mass. Uncertainty comes only from a supplied full covariance. The experiment grader routes the two '
         'amounts, the difference and the two ratios; variances and the factor are not measured effects. The '
         'compiled assay takes the two amount cells as its amount operand and refuses them again when a '
         'qualification or basis is unknown or conflicting. Another kind of amount comparison is one more '
         "branch of _pair_reason, with that kind's units, roles and kinds, and one more interpretation "
         'limit.\n'
         "Completion times. endpoint_relation 'same' ('different' gives different_endpoints), "
         "preparation_relation known, pair_relationship 'supported', each qualification known, each "
         "operand's preparation and endpoint meanings present, two observations. What the source says of "
         'other protocol changes (other_changes_status) is kept in the extraction and is no check; the sheet '
         'says the comparison does not isolate the intended change. A time is strictly positive, so a '
         'printed limit is an interval whose lower edge is an open zero, and a ratio of two limits keeps a '
         "bound; the cell is 'point' or 'bounded'. Not a rate, a retained activity or the effect of the one "
         'intended change. The grader takes these cells only as completion_time or completion_time_ratio.\n'
         'Shares of one whole (product partition). same_preparation, same_endpoint and shared_denominator '
         "all 'supported'; each qualification and basis known, and the two bases equal (an amount fraction "
         'is never summed with a signal fraction: incompatible_fraction_bases); two observations. Cells: '
         'sum, deviation from one, a over b. A share printed outside 0 to 1 is kept and flagged '
         'outside_reported_fraction_range; a limit empties its share cell and the pair. A sum of one is '
         'closure of the report, not a mass balance; a partition is not a rate, a specificity or an '
         'attribution; no variance is propagated. The grader takes these cells only for a '
         'product_distribution assay.\n'
         "Recovery (an expected and a found amount). The one member where the source's statement does not "
         'gate the arithmetic: the control kind the Episode names decides what the pair means and in which '
         'section it is read (a reporter standard is an amount in nmol, calibration_validity; an enzyme '
         'activity spike an amount per time in nmol/min, matrix_activity_response). An unknown or '
         'conflicting control still gets its recovery and bias, as descriptive numbers with the scope named '
         '(control_kind_unknown), because the module says an unresolved role does not erase a supported '
         'pair; a known control whose unit has the other dimension withholds recovery, the two biases, the '
         'inverse and the discrepancy (control_dimension_mismatch) and keeps the two amounts, their '
         'difference and the spread. Every cell is conditional on source_role_assignments. Cells: signed '
         'difference (found minus expected), recovery (found over expected, needing a positive expected '
         'amount), relative and percent bias, inverse recovery, all four one pair and listing the same keys; '
         'the spread, its SD and CV are the precision of the found amount, kept apart from the bias. Numbers '
         'must be points; an SD and a CV only when the spread is named an SD; the gap between the computed '
         'and the stated recovery is reported, never resolved; a correction of another measurement and the '
         'variance of the recovery are never filled. This calculator has no check that the expected and the '
         'found amount are two printed numbers; its cells list the measurement keys they rest on. The '
         'experiment grader empties a recovery that is not of a reporter standard '
         '(enzyme_spike_is_not_reporter_recovery), and the validation of a measurement takes a recovery and '
         'its bias only from a reporter standard in calibration_validity with no scope reason, so a recovery '
         'scoped by an unresolved control stays a descriptive number.\n'
         'Kinetic parameters (Km, kcat, catalytic efficiency, one molecule). One parameter kind, subject '
         "'same molecule and construct', parameter definition 'same', substrates assayed separately "
         '(mixed_substrates_unsupported), a known comparison scope, and under common conditions the other '
         'conditions matched. The observation check comes first among the pair checks and tells two cases '
         'apart: one observation read the same way twice is reused_source_observation, read two different '
         'ways conflicting_source_observation. A printed limit is kept out of the arithmetic; an approximate '
         'value is used and flagged. Five cells need only these statements (the two values, difference, '
         'ratio, log contrast; the log is taken as log1p of the exact relative difference when the two '
         'differ by at most half the denominator, so near-equal values keep it). Four need a supplied '
         'covariance of the two log estimates whose keys name these two operands in order (another model is '
         'refused): the variance of the log contrast and its root with a status of known or estimated, and '
         'the profile log ratio e|e|/(2V) and its index tanh(x/2) only with status known, the model '
         'known_normal_log_parameters, a positive variance and exact values; with no model they are empty '
         '(kinetic_log_model_unreported). The store saves the five and a model layer adds the four over a '
         "saved sheet; the precision of one reported mean is another calculator's. Not complete specificity, "
         'and a higher Km is not automatically stronger affinity. The grader routes the two parameters, '
         'difference, ratio and log contrast to kinetic or rate quantity kinds (a Km also as a transport '
         'parameter); the model cells route nothing.\n'
         'Fitted binding parameters of two ligands (a table). Comparability is by exact labels: the Episode '
         'names subject, state, experiment and the two ligands, the reader takes the rows whose labels are '
         'exactly those, and one table has one parameter kind (a competition IC50 and a reported Hill Kd are '
         "never converted into each other). The contrast needs the two arms' subject, state and experiment "
         'equal (comparison_context_mismatch). One printed cell is caught by its physical identity: read two '
         'ways anywhere it empties the arm as conflicting_source_identity. One printed limit gives a ratio '
         'that keeps its direction; two give none. The two cells that need an observation model are always '
         'empty here (binding_observation_model_unimplemented): a fit spread to an averaged curve, a stated '
         "minimum number of experiments and a bare 'purified protein' do not give the joint model, so the "
         'uncertainty basis and the minimum count are kept as printed and never read as an exact n, an SD or '
         'an SEM, and the relative spread is only the printed spread over the parameter; a separate model '
         'layer recalculates this sheet before it adds anything. The grader is routed the two parameters, '
         'the ratio and the log ratio.\n'
         'How a ligand preference differs between two forms (four parameters). Inside each form: no source '
         "passage or physical fit used twice (reused_source_token, reused_physical_fit), the form's "
         "relationship stated 'supported' with a witness, the source-assigned identities of subject, "
         'construct, state, parameter definition, readout and normalization known and equal (identities, '
         'never compared spellings), the two ligands known and different. For the interaction, in addition: '
         "ligand correspondence, one parameter definition and separate assays each 'supported', the same "
         'reference and the same test ligand in both forms, and the two forms different. Under '
         'reported_protocols differing conditions are only listed as qualifications; under common_conditions '
         'they empty the cells. Limits are allowed in any number when every one pushes the result the same '
         'way (then the cell is a threshold); opposing limits give opposing_reported_limits. Arithmetic is '
         'exact on fractions and the log is taken of the exact contrast. Four cells (variance, standard '
         'uncertainty, profile log ratio, index) need a supplied covariance of the four log estimates. The '
         'grader takes the four parameters, the within-form ratios, the interaction ratio and its log, and '
         "builds each cell's measurement keys from the physical fits of the roles it uses, so a fit shared "
         'by two cells is counted once.\n'
         'Which adjustment a designer wants. Hold the same what defines the quantity, and let the source '
         'state the thing the comparison varies. Where the operands are passages the Episode quoted, make '
         "each relationship a stated value with quotes and let 'unknown' block; where a table's own columns "
         'name the context and the caller mapped them, comparing the printed labels and raising on a '
         "mismatch is the table route's choice. Let an unresolved meaning scope the result instead of "
         'blocking it only where the arithmetic means something whatever that meaning is (a recovery is a '
         'ratio of two amounts either way); block where an unknown relationship could make the numbers '
         'incomparable (two endpoints). Give a quantity that cannot be zero an open zero edge; allow several '
         "limits only when their directions agree; tell 'one observation read twice' from 'one observation "
         "read two ways' when a conflict is itself worth reporting.\n"
         'Fixed numbers: none takes a decision of an Episode. The lists of relationships, kinds, bases and '
         'reasons are closed vocabularies, the units of each quantity are its definition, and the order of '
         'the checks only decides which one reason is named.',
 'shows': 'from function_library.literature.evolutionary_history_evidence_literature_rate_native_inputs '
          'import native_pair_reason\n'
          'from '
          'function_library.literature.evolutionary_history_evidence_literature_product_partition_inputs '
          'import read_product_partition_inputs\n'
          'from '
          'function_library.literature.evolutionary_history_evidence_literature_product_partition_calculations '
          'import populate_product_partition_components\n'
          'from '
          'function_library.literature.evolutionary_history_evidence_literature_calibration_recovery_inputs '
          'import read_calibration_recovery_inputs\n'
          'from '
          'function_library.literature.evolutionary_history_evidence_literature_calibration_recovery_calculations '
          'import populate_calibration_recovery\n'
          '\n'
          '# rates: unknown blocks like different, and one printed number cannot be both arms\n'
          'def relation(value):\n'
          "    return {'value': value, 'witnesses': []}\n"
          'def rates(endpoint, normalization, rows=()):\n'
          "    return {'native_context': {'comparison': {'endpoint_relation': relation(endpoint),\n"
          "            'normalization_relation': relation(normalization)}}, 'rows': list(rows)}\n"
          "print(native_pair_reason(rates('same', 'same')), native_pair_reason(rates('same', 'unknown')))\n"
          "place = {'source_ref': 's1', 'artifact_ref': 'a1', 'start': 10, 'end': 14}\n"
          "row = {'source': {'location': place, 'measurement_identity': None}}\n"
          "print(native_pair_reason(rates('same', 'same', [row, row])))\n"
          '\n'
          '# shares of one whole: an unstated endpoint empties the pair and keeps each share\n'
          "text = b'At equilibrium product A was 35% and product B was 65% of the total.'\n"
          "ref = 'source_' + 'a' * 24\n"
          'def span(word, inside=None):\n'
          '    base = text.index((inside or word).encode()) + (inside or word).index(word)\n'
          "    return {'source_ref': ref, 'representation': 'original', 'start': base, 'end': base + "
          "len(word), 'quote': word}\n"
          'def share(passage, number, identity):\n'
          '    place = passage.index(number)\n'
          "    meanings = {name: None for name in ('subject', 'organism', 'construct', 'preparation', "
          "'compound', 'endpoint', 'condition', 'stage', 'time', 'denominator', 'measurement_basis')}\n"
          "    return {'meanings': meanings | {'measurement_identity': span(identity)},\n"
          "            'measurement': {'number': {'witness': span(passage), 'number_start': place, "
          "'number_end': place + len(number)}, 'unit': span('%', passage)},\n"
          "            'basis': {'value': 'amount_fraction', 'witnesses': [span('of the total')]}, 'stage': "
          "{'value': 'equilibrium', 'witnesses': [span('At equilibrium')]},\n"
          "            'qualification': {'value': 'reported_point', 'witnesses': [span('was')]}}\n"
          "supported = {'value': 'supported', 'witnesses': [span('of the total')]}\n"
          "arguments = {'source_ref': ref, 'source_kind': 'synthetic_fixture', 'experiment': None,\n"
          "             'quantities': {'a': share('35%', '35', 'product A'), 'b': share('65%', '65', "
          "'product B')},\n"
          "             'relationships': {name: supported for name in ('same_preparation', 'same_endpoint', "
          "'shared_denominator')}, 'evidence': []}\n"
          "read = lambda reference, representation: {'artifact_ref': 'artifact_' + 'b' * 24, 'content': "
          'text}\n'
          'cells = populate_product_partition_components(read_product_partition_inputs(arguments, '
          "read_source=read))['cells']\n"
          "print(cells['selected_fraction_sum']['value'], cells['partition_a_over_b']['value'])\n"
          "arguments['relationships']['same_endpoint'] = {'value': 'unknown', 'witnesses': []}\n"
          'cells = populate_product_partition_components(read_product_partition_inputs(arguments, '
          "read_source=read))['cells']\n"
          "print(cells['partition_a_fraction']['value'], cells['partition_b_fraction']['value'], "
          "cells['selected_fraction_sum']['unavailable_reason'])\n"
          '\n'
          '# recovery: an unknown control scopes the ratio instead of blocking it; a control of the wrong '
          'dimension withholds it\n'
          "text = b'Spike recovery. Expected 50 pmol. Measured 46 pmol. SD 2 pmol. Reporter standard added "
          "to plasma.'\n"
          'def quote(s):\n'
          '    i = text.index(s.encode())\n'
          "    return {'source_ref': ref, 'representation': 'original', 'start': i, 'end': i + len(s), "
          "'quote': s}\n"
          'def number(sentence, num):\n'
          '    k = sentence.index(num)\n'
          "    return {'witness': quote(sentence), 'number_start': k, 'number_end': k + len(num)}\n"
          'def recovery(control):\n'
          "    args = {'source_ref': ref, 'source_kind': 'synthetic_fixture', 'experiment': quote('Spike "
          "recovery'), 'analyte': None,\n"
          "        'matrix': quote('plasma'), 'endpoint': None, 'blank_treatment': None, "
          "'expected_quantity_basis': quote('Expected 50 pmol'),\n"
          "        'control_kind': control, 'applicability': {'value': 'unknown', 'witnesses': []},\n"
          "        'nominal': number('Expected 50 pmol', '50'), 'measured': number('Measured 46 pmol', "
          "'46'),\n"
          "        'measured_spread': number('SD 2 pmol', '2'), 'reported_recovery': None, 'shared_unit': "
          "quote('pmol'),\n"
          "        'reported_recovery_unit': None, 'spread_kind': {'value': 'SD', 'witnesses': [quote('SD 2 "
          "pmol')]}}\n"
          '    return populate_calibration_recovery(read_calibration_recovery_inputs(args, '
          "read_source=lambda r, rep: {'artifact_ref': 'artifact_' + 'b' * 24, 'content': text}))\n"
          "sheet = recovery({'value': 'unknown', 'witnesses': []})\n"
          "print(sheet['section'], sheet['interpretation_scope_unavailable_reason'], "
          "sheet['cells']['recovery']['value'])\n"
          "sheet = recovery({'value': 'enzyme_activity_spike', 'witnesses': [quote('Reporter standard "
          "added')]})\n"
          "print(sheet['cells']['signed_difference']['value'], "
          "sheet['cells']['recovery']['unavailable_reason'])",
 'runs': 'python',
 'seen_in': (('literature/*_evidence_literature_rate_native_inputs.py',
              'native_pair_reason, the gate of two rates read from quoted spans: endpoint, then '
              'normalization, then one observation (byte span of the numeral or of the measurement-identity '
              'passage); RELATIONS: the subject relation is read but is no gate. The two copies differ only '
              "in the number reader's approximate_point switch, which does not touch this"),
             ('literature/*_evidence_literature_rate_calculations.py',
              'populate_rate_contrast: the table route raises endpoint_mismatch, normalization_mismatch and '
              'incompatible_rate_dimensions and finds arms by source identity (_select, '
              'conflicting_source_identity); the quoted route takes native_pair_reason as a cell reason, and '
              "native_bound_version decides whether the pair's reason or the arms' comes first"),
             ('literature/*_evidence_literature_experimental_contracts.py',
              "RATE_UNITS: each rate unit's dimension, so two rates are compared only inside one dimension"),
             ('literature/*_evidence_literature_amount_calculations.py',
              '_pair_reason: the shared checks, then one branch for each of the two comparison kinds (units, '
              'roles, kinds, stock); the mass-denominator factor and the interpretation_limits'),
             ('literature/*_evidence_literature_amount_inputs.py',
              'COMPARISON_KINDS, RELATIONSHIPS, STOCK_RELATIONSHIPS: the closed lists the Episode chooses '
              'from with quotes; _measurement_key and _physical_key make the measurement key and the '
              'physical observation key the pair check compares'),
             ('literature/*_evidence_literature_completion_time_calculations.py',
              "_pair_reason (endpoint 'same', preparation known, pair 'supported', meanings present, two "
              'observations) and _operand, where a limit on a positive time gets an open zero edge; LIMITS'),
             ('literature/*_evidence_literature_completion_time_inputs.py',
              'COMPARISON_FIELDS and COMPARISON_VALUES: the four stated relationships, other_changes_status '
              'among them but never checked; measurement_location gives the key of a printed number'),
             ('literature/*_evidence_literature_product_partition_calculations.py',
              'the ordered checks inside populate_product_partition_components (relationships, bases, reuse '
              'by key and by measurement-identity span), outside_reported_fraction_range, and the '
              'interpretation_limits'),
             ('literature/*_evidence_literature_product_partition_inputs.py',
              'RELATIONS (same_preparation, same_endpoint, shared_denominator) and BASES: what the Episode '
              'must state for two shares to be parts of one whole'),
             ('literature/*_evidence_literature_calibration_recovery_calculations.py',
              'populate_calibration_recovery: the control kind sets the section and scope instead of gating '
              'the ratio; control_dimension_mismatch withholds only the interpreted cells; no check that the '
              'two roles are two printed numbers'),
             ('literature/*_evidence_literature_calibration_recovery_inputs.py',
              'CONTROL_KINDS, the reading that names what the pair is; APPLICABILITIES, carried with the '
              'sheet and used by nothing in the calculator; numbers refused unless points '
              '(point_calibration_number_required)'),
             ('literature/*_evidence_literature_measurement_validation_inputs.py',
              'recovery_pair_reasons: a recovery pair is taken only from a reporter standard in '
              'calibration_validity with no interpretation scope reason; an enzyme activity spike is named '
              'as not a reporter standard'),
             ('literature/*_evidence_literature_compiled_assay_inputs.py',
              'the amount operand of a compiled assay, read from the two amount cells and refused when a '
              'qualification or basis is unknown or conflicting (molar_amount_basis_not_established)'),
             ('literature/*_evidence_literature_kinetic_calculations.py',
              '_pair_reason: the observation check first, telling reused from conflicting, then kind, '
              'subject, definition, substrate arrangement, scope and conditions; the interpretation_limits'),
             ('literature/*_evidence_literature_kinetic_inputs.py',
              'COMPARISON_VALUES: the five relationships with their closed lists; the measurement id and the '
              'physical measurement id each operand carries'),
             ('literature/*_evidence_literature_binding_reader.py',
              'read_binding_parameter_table: rows taken into two arms by exact labels the Episode named, one '
              'parameter kind per table'),
             ('literature/*_evidence_literature_binding_calculations.py',
              'comparison_context_mismatch; _physical_identity and _conflicting_identities, how one printed '
              'cell in both arms is caught; two_censored_operands_unsupported'),
             ('literature/*_evidence_literature_binding_interaction_calculations.py',
              '_available_reason, _relation_reason, _mapping_reason, _condition_reason, _pair_reason and '
              '_interaction_reason: the gates of the two within-form ratios and of the interaction; '
              '_arithmetic: limits allowed when their directions agree'),
             ('literature/literature_amount_prompt.py',
              'the instruction that tells the model the same limits in words, as the prompts of completion '
              'time, product partition and calibration recovery do for theirs: keep an unknown or '
              'conflicting relationship as it is, clamp nothing, and never read the numbers as purity, a '
              'mass balance, a rate or an isolated effect'),
             ('literature/*_evidence_literature_assay_grading_inputs.py',
              'how the grader of an experiment takes the cells: EFFECT_ROUTES for amounts, binding, '
              'interaction and kinetic cells; completion times only as completion_time kinds; partitions '
              'only for product_distribution; a recovery not of a reporter standard emptied; the rate '
              "contrast's cells (literature_rate_cells) are among its sources with no route and no guard of "
              'what they may be read as')),
 'leads_to': (('literature/lessons/literature_perturbation_calculations/populate_source_restoration/the_calculator_of_a_family_fills_cells_and_judges_nothing.py',
               'the pattern every one of these calculators follows: one cell per component with its reason, '
               'no judging'),
              ('literature/lessons/experimental_activity_evidence_literature_rate_domains/native_domain_trace/a_printed_limit_stays_a_limit_through_the_arithmetic.py',
               'what a pair whose operand is a printed limit can still give: the interval algebra'),
              ('literature/lessons/experimental_activity_evidence_literature_rate_calculations/populate_rate_contrast/the_same_contrast_from_a_table_or_from_quoted_operands_differs_in_who_declares_the_model_and_in_how_limits_travel.py',
               'the table route and the quoted route of the rate contrast side by side, and why one raises '
               'where the other gives a reason'),
              ('literature/lessons/experimental_activity_evidence_literature_amount_calculations/populate_amount_components/the_uncertainty_of_a_difference_and_of_a_ratio_of_two_amounts_comes_from_their_full_covariance_and_is_empty_without_one.py',
               'past comparability: the uncertainty of a comparable pair, from a supplied covariance and '
               'never assumed'),
              ('literature/lessons/experimental_activity_evidence_literature_binding_models/binding_model_operand_keys/a_covariance_belongs_to_named_physical_measurements.py',
               'why two distinct keys never prove two independent measurements, and how a covariance is tied '
               'to the estimates compared'))}
