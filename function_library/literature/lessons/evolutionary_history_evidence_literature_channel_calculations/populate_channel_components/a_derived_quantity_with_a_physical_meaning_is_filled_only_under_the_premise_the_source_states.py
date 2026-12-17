LESSON = {'topic': 'A number worked out from printed readings that would mean something physical (a chord '
          "conductance, an active fraction, a productive fraction, a change over one reaction's window, an "
          'uncertainty) is filled only when the source states the premise that gives it that meaning; the '
          'descriptive numbers stay, and what an unmet premise does to the cell is the variation: an empty '
          'cell, a number kept apart as conditional, or the same number under a weaker label',
 'use_when': 'building a calculator that turns numbers read from a paper into derived quantities, where a '
             'derived number means a physical thing only under a condition the source must state (that a '
             'reversal voltage belongs to this current, that there is one site per molecule, how many '
             'cofactor molecules go with one product, that two readings are of one reaction, that the errors '
             'of the readings have a known joint covariance), so that a missing or contradicted condition '
             'never becomes a default, and the plain arithmetic that needs no such condition is still given',
 'files': ('task.py', 'credit.py'),
 'says': 'Point: a derived number with a physical meaning is filled only under the premise the source states '
         'for it. The model states each premise as a reading from a closed list, with the quotes that '
         "support it, and 'unknown' and 'conflicting' are always on offer (unknown needs no quote, "
         'conflicting two different quotes, any other value at least one). The calculator tests the premise; '
         'it never assumes one. What the premise does not touch (the numbers as read, a descriptive ratio or '
         'density, a change taken as a plain difference) is still filled, and where the source itself '
         'reports the derived figure (a conductance, an active fraction, a coupling percentage) it is kept '
         'in its own cell beside the one worked out, so that a disagreement stays visible. Four families of '
         'measurement are built this way, each twice (one copy for each kind of evidence, the same code); '
         'the pattern of reader, calculator and store is taught in the pattern lessons this one leads to, '
         'and this lesson says what is common to the four and what was adjusted in each.\n'
         'What all four do. Each cell rests on a ladder of what was read and established, and a rung that '
         'fails empties only the cells above it, each with a reason named from a closed list; an unmet '
         'premise never raises, and only a malformed input is refused. Arithmetic is exact, on fractions '
         "made from the printed digits and unit scales that are exact fractions; a cell's float is given "
         'only where it is faithful, and a result that is not finite, or a nonzero result that would round '
         'to zero as a float, is empty with numerical_model_range. Every printed number carries a key made '
         'from where its numeral is printed (its byte span, or for a workbook its cell), so the same printed '
         'number chosen for two roles is known to be one measurement. An uncertainty is itself a derived '
         'quantity with a premise: it is filled only from a joint covariance that a source supplies for '
         'exactly the readings it names (by their keys, in their units), worked through the gradient of the '
         'estimate in exact fractions; a printed spread is kept with its reading and never stands in for a '
         'covariance, an absent covariance is never read as independent errors or as zero, and a variance '
         'status of known or estimated both fill the cell, the status travelling with the sheet. A derived '
         'number is handed on and never applied to another quantity. Every sheet carries its fixed list of '
         'what its numbers do not mean, and judges nothing.\n'
         'What the premise is in each family, and what an unmet premise does.\n'
         'Electrical activity (this file; chord conductance). From a current (pA), an applied and a reversal '
         'voltage (mV) and a conductance the source reports (pS), the chord 1000*|current|/|applied - '
         'reversal| in pS is filled only when the source supports that the reversal conditions apply to this '
         "current and this voltage (arrangement relation 'same electrical arrangement supported'), and the "
         'kind of current (signed or a current-step magnitude) is stated; the absolute driving voltage needs '
         'the two voltages and the relation. That support means only this; it does not assert one '
         'acquisition, one bilayer, independent errors or an ohmic model, and the chord is not a slope of '
         'current against voltage. Unmet, the cell is empty (reversal_condition_applicability_not_supplied, '
         'different_electrical_arrangements, current_kind_not_supplied, zero_driving_voltage) while the four '
         'read numbers stay. The charge-equivalent rate |current|*1e-12/1.602176634e-19 needs only the '
         'current and its kind: it is charge flow, not the flux of a named ion, a pore count or a turnover. '
         'The variance of the chord is J*C*J^T over a 3 by 3 covariance of (current, applied, reversal), '
         "read from its own file that must name the three numbers' keys in that order in pA, mV, mV; it is "
         'empty at zero current (absolute_current_not_differentiable_at_zero), with no covariance, with a '
         'primitive lacking its key, or with status unknown. Its square root is taken at 80 digits.\n'
         'Amounts behind a molecular activity (active site). From a mass concentration, a molecular weight, '
         'a titrated active-site concentration and a reported active fraction: the total monomer '
         'concentration needs a per-monomer molecular weight and the two numbers from the same preparation '
         'and assay; the sites per total monomer (a density, descriptive) adds titrated sites, a titrant '
         'reported to bind one to one and a stated titrant basis (nominal or independently standardized, '
         'carried as a condition of the cell because a nominal titrant is not a standardized one); the '
         'active monomer fraction adds one site per monomer. Without that last premise the density stays '
         'filled and the fraction is empty: an unknown premise empties, never fills. Every cell also needs '
         'each of its operands to have a qualification that is not unknown or conflicting and quotes for its '
         'subject, preparation and assay; the density is empty too where the total may be zero '
         '(zero_total_monomer_concentration). A per-dimer molecular weight is not turned into a monomer one '
         '(no coefficient is invented). The factor from a total to an active-site denominator is a number '
         'with its conditions and is never applied to a rate (rate_factor_applied false; a rate the source '
         'already normalized to active sites must not be corrected again); the step that holds the rate '
         'decides: the store turns the stated normalization stage of the rate into rate_application_status, '
         'and the compiled assay that divides a rate by the amount tests the premises again before it does. '
         "The active-site number is already a titrated estimate and is not divided again by the titrant's "
         "stoichiometry. There is no covariance path: the fraction's uncertainty is always unavailable.\n"
         'Product and cofactor (product coupling). From a product rate, a cofactor rate (both per minute) '
         "and the authors' coupling percentage: the descriptive ratio P/H needs only the two rates and what "
         'each is read as (its endpoint role and measurement meaning), and nu and the relationships do not '
         "touch it; the productive fraction nu*P/H, its percent and its difference from the authors' "
         'percentage need the stoichiometric account nu, the one number the request form takes, stated by '
         'the model as a status (fixed model, uncertain model, unknown, conflicting), an exact value and '
         'quotes, kept with a model key that every cell depending on it names; no default nu is ever put in. '
         'Adjusted here: three outcomes, not two. Where the source contradicts the arithmetic (a '
         'relationship stated as different, incompatible or conflicting, a non-detection, negligible or '
         'conflicting rate, no nu, a nonpositive or conflicting one) or gives what this arithmetic is not '
         'built for (a bounded rate, which the code calls unimplemented, and a rate in any unit but per '
         'minute, which it calls an unsupported dimension) the cell is unavailable; where the source is '
         'silent (a relationship, an endpoint role, a measurement meaning or a normalization unknown, or nu '
         "marked uncertain) the number goes into conditional_value, value stays empty, and the fraction's "
         'cells list the assumption that the unknown relationships were taken as compatible for this '
         'arithmetic only. The relationship of molecular attribution is read and kept but tested by no cell: '
         "the fraction is that of the reaction system, not of one molecule. A printed 'ND', 'N.D.', 'not "
         "detected' is read as a measurement with no value (nondetection_source_text), never zero and never "
         'a bound; a printed 0 is a number, kept as a native zero, and whether it means a non-detection is '
         "the model's reading of the measurement meaning. The variance of the ratio is (1/H, -P/H^2) through "
         'a 2 by 2 covariance from its own file (keys of the two numbers in order, per minute, the joint '
         "basis); the fraction's variance holds nu fixed, and its square root is exact for perfect squares "
         'and otherwise taken at 65 digits with no exact value.\n'
         'Readings at the two ends of a window (concentration window). From up to three analytes (substrate, '
         'total product, one specific product) read at a start and an end, in micromolar, and their times in '
         'seconds, from printed text or from cells of a workbook placed by a grid: a signed change needs the '
         'two readings to be of one series (or separately measured and compatible), a supported window and '
         'concentration basis, and not to be one measurement; the chemical discrepancy and ratio of '
         'substrate loss against product gain, and the fate fraction of the specific product, add compatible '
         'windows, bases and calibrations, a stated endpoint account and a positive stoichiometric '
         'coefficient for each analyte; a concentration whose basis is not the native reaction concentration '
         "(a quenched sample's, another normalization), or whose unit association is unknown, empties every "
         'cell that uses it (normalization_mapping_unresolved). Adjusted here in two ways. First, the label: '
         'a change is a physical_window_change only when the source supports one reaction or paired '
         'reactions, and otherwise a descriptive_change; a cross comparison is a physical_reaction_account '
         "only when the account and the pairing are one reaction's and both changes are physical, otherwise "
         'a descriptive cross-readout comparison. The arithmetic is the same; only interpretation_scope '
         'differs. Second, the timing: an interval average 60*change/span (uM/min; never an initial rate, a '
         'Vmax or a kcat) is filled from the source only when the source says the coordinates are actual '
         'sampling times; when it says nothing of them and the request carries the stipulation that they are '
         'elapsed sampling times, the scenario form gives the number in conditional_value with status '
         "conditional_scenario; a source that calls them a plot's coordinates, or contradicts itself, gives "
         "neither. A non-detection comes from the model's reading of the value (a number printed beside it "
         'as an equality gives no value), and a printed limit is carried as a threshold, never as a value; a '
         "workbook cell that holds a formula's cached result gives no value "
         '(formula_cache_point_unimplemented). Variances are g^T C g with each estimate carrying its '
         'gradient over the eight readings, labelled exact where the estimate is linear and first order '
         'where it is a quotient; a covariance supplied only as a table of observations is not turned into '
         'one (covariance_estimation_from_table_unimplemented). Where variance cells are requested, the '
         'sheet also holds the covariance between those estimates (G C G^T), and all its cells carry one '
         'contribution key, so a later step can see what they share.\n'
         'When a designer wants which adjustment. Empty the cell (active site, electrical) where a number '
         'without its premise would be taken for the physical quantity and keep the descriptive number '
         'beside it, as the density stays while the fraction empties. Keep the number apart as conditional '
         '(product coupling, the timing scenario) where the source is silent rather than contradicting and '
         'the number the arithmetic gives under a named assumption is still wanted: it sits in its own field '
         'with that assumption, and a reader that takes only value never takes it. Silence alone does not '
         'choose between these two: an unknown sites-per-monomer empties the active fraction, while timing '
         'the source does not state gives the scenario average. Where the readers downstream take the number '
         'only as the measured physical quantity (a grader may take the active fraction as a measured active '
         'fraction, and the same premise is what lets an active-site amount stand as the denominator of a '
         'rate per active site), a what-if serves none of them and would be taken for the measurement: leave '
         'it empty until the source states its premise (the density beside it already shows what the '
         'fraction would be under one site per monomer, since the fraction is that density intersected with '
         '[0, 1]). Where a reader wants to see how far the answer moves under an assumption, give the number '
         'as a what-if by construction, in a field of its own with the assumption written beside it (the '
         'timing scenario: asked for under a stipulation the request itself names, its own cell, the '
         'stipulation recorded beside it, status conditional_scenario, scope conditional_timing_sensitivity; '
         'the productive fraction: conditional_value, status conditional, interpretation '
         'conditional_physical_fraction_estimate, its assumptions listed), since no reader can take it for a '
         'measurement. Keep the number and change only its label (concentration window) where the arithmetic '
         'is valid either way and only what it may be taken to mean rests on the premise.\n'
         'Other adjustments between the four, each a choice a designer makes too. A fraction outside zero to '
         "one: the active-site fraction is the density's interval intersected with [0, 1], stated as a "
         'condition, and empty when the intersection is empty, the density kept as read; the productive '
         'fraction is kept and made conditional (outside_reported_model_domain); the fate and depletion '
         'fractions are filled and flagged outside_physical_fraction_range, as a negative change is flagged '
         'and never clamped. One printed number in two operand roles: active site, product coupling and '
         'concentration window empty the cell (reused_source_observation, reused_physical_operand) and also '
         'compare a second key made from a quoted identity of the physical measurement; the electrical '
         'calculator has no second key, accepts a shared key and refuses inputs in which the two roles '
         'disagree in unit, value or covariance row. A unit the table does not know: the electrical reader '
         'refuses the call; the other three keep the reading with no value and a reason. A covariance file '
         'that is wrong: the electrical and window readers refuse it; the product-coupling reader keeps the '
         'reading, records the covariance as unavailable with one reason for each way it can fail, and the '
         'variance cells are empty with that reason. A printed limit: the active-site calculator carries it '
         'as an interval through the arithmetic (the cell is then bounded); the product-coupling and window '
         'calculators make no derived cell from it (bounded_ratio_calculation_unimplemented, '
         'bounded_arithmetic_unimplemented); the electrical reader refuses a number that is not a point.\n'
         'Fixed numbers: 10^6 (mg/mL over kDa into nM), 1000 (pA over mV into pS), 1e-12 (pA into A), the '
         'elementary charge 1.602176634e-19 C, 60 (seconds into minutes), 100 (a fraction into percent) and '
         'the unit tables are definitions of units; zero and one are the definition of a fraction; 80 and 65 '
         'digits are the working precision of one square root; three and two are the readings the electrical '
         "and product-coupling covariances cover, and eight the readings a window's gradient runs over. No "
         'decision of an Episode turns on any of them.',
 'shows': 'from function_library.literature.evolutionary_history_evidence_literature_channel_calculations '
          'import populate_channel_components\n'
          'from function_library.literature.evolutionary_history_evidence_literature_active_site_inputs '
          'import unit_scale\n'
          "none = {'current': None, 'applied_voltage': None, 'reversal_voltage': None, "
          "'reported_conductance': None}\n"
          "inputs = {'values': {**none, 'current': -10.0, 'applied_voltage': -50.0, 'reversal_voltage': 0.0, "
          "'reported_conductance': 150.0},\n"
          "    'exact_values': dict(none), 'measurement_keys': {'current': 'k1', 'applied_voltage': 'k2', "
          "'reversal_voltage': 'k3', 'reported_conductance': 'k4'},\n"
          "    'current_kind': 'signed_current', 'arrangement_relation': "
          "'same_electrical_arrangement_supported',\n"
          "    'covariance': None, 'variance_status': 'unknown', 'origin': 'reported'}\n"
          "cells = populate_channel_components(inputs)['cells']\n"
          "print(cells['chord_conductance']['value'], cells['reported_conductance']['value'], "
          "cells['chord_conductance_variance']['unavailable_reason'])\n"
          "inputs['arrangement_relation'] = 'unknown'\n"
          "cells = populate_channel_components(inputs)['cells']\n"
          "print(cells['chord_conductance']['unavailable_reason'], cells['current']['value'], "
          "cells['charge_equivalent_rate']['status'])\n"
          "print(unit_scale('uM', 'active_site_concentration'), unit_scale('nM', "
          "'protein_mass_concentration'))",
 'runs': 'python',
 'seen_in': (('literature/evolutionary_history_evidence_literature_channel_calculations.py',
              "populate_channel_components: _reason (the arrangement relation as the chord's premise), the "
              'charge-equivalent rate that needs only the kind of current, the reported conductance kept '
              'beside the chord, the variance reasons in order, and _validate, where a shared measurement '
              'key must agree in unit, value and covariance row'),
             ('literature/experimental_activity_evidence_literature_channel_calculations.py',
              "the same code, in the copy for the other kind of evidence; this copy's store is the one the "
              'registry of families binds'),
             ('literature/evolutionary_history_evidence_literature_channel_inputs.py',
              'read_channel_inputs: the three readings from closed lists (arrangement kind, current kind, '
              'arrangement relation), the unit table (pA, nA, A; mV, V; pS, nS, S) that refuses another '
              'dimension or an unknown unit, the unit printed beside a number checked against the one '
              "selected, a spread read in its mean's unit and never used as a covariance, and the covariance "
              "file that must name the three numbers' keys in order"),
             ('literature/experimental_activity_evidence_literature_channel_inputs.py',
              'the same reader, in the copy for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_active_site_calculations.py',
              'populate_active_site_components: the ladder of premises (monomer_fields, active_fields, site '
              "stoichiometry, and in _reason each operand's qualification and its subject, preparation and "
              'assay quotes), the density kept while the fraction empties, the intersection with [0, 1], the '
              'factor never applied (rate_factor_applied false), the conditions each cell lists, and the '
              'fraction uncertainty that is always unavailable'),
             ('literature/experimental_activity_evidence_literature_active_site_calculations.py',
              'the same code, in the copy for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_active_site_inputs.py',
              'the seven readings from closed lists: six that the ladder tests (molecular basis, amount '
              'linkage, what the active-site number means, titrant basis, titrant-to-site stoichiometry, '
              'sites per monomer) and the normalization stage of any rate, which no cell tests and the store '
              'turns into rate_application_status; unit_scale, one table of exact scales per quantity that '
              'gives None for a unit of another quantity; the two keys of each number (measurement_location '
              'and the measurement-identity quote)'),
             ('literature/experimental_activity_evidence_literature_active_site_inputs.py',
              'the same reader, in the copy for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_product_coupling_calculations.py',
              'populate_product_coupling: the descriptive ratio from the rates alone, the productive '
              'fraction under nu, the split of reasons into those that empty a cell (arithmetic, eta_block) '
              'and those that make it conditional (semantic, eta_cond), ASSUMPTIONS and QUALIFICATIONS, the '
              'fraction outside zero to one kept as conditional, and the variance with nu held fixed'),
             ('literature/experimental_activity_evidence_literature_product_coupling_calculations.py',
              'the same code, in the copy for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_product_coupling_inputs.py',
              'the meanings of each quantity and the seven relationships from closed lists, nu as an '
              'interpreted reaction account with its model key, _number (a printed non-detection read as a '
              'measurement with no value), the rate unit table that keeps an unknown unit as unsupported, '
              'and _covariance, where every fault of the file becomes one named reason instead of a refusal'),
             ('literature/experimental_activity_evidence_literature_product_coupling_inputs.py',
              'the same reader, in the copy for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_concentration_window_calculations.py',
              'populate_concentration_window: _operand_reason, _pair_reason and _cross_reason (the three '
              'layers a cell rests on), interpretation_scope (physical or descriptive, the arithmetic '
              'unchanged), the source and scenario interval averages, the flags for a negative change and a '
              'fraction outside zero to one, and _covariance_for'),
             ('literature/experimental_activity_evidence_literature_concentration_window_calculations.py',
              'the same code, in the copy for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_concentration_window_inputs.py',
              '_quantity: a reading from text or from a workbook cell placed by the grid, its unit scaled to '
              'micromolar or seconds by an exact fraction, a non-detection or a limit kept as what it is, an '
              'owner key and a physical key; _coefficients (an implicit coefficient of one only under a '
              'supported meaning); _validate_covariance, which refuses a document whose rows are not the '
              'readings it names'),
             ('literature/experimental_activity_evidence_literature_concentration_window_inputs.py',
              'the same reader, in the copy for the other kind of evidence'),
             ('literature/literature_channel_prompt.py',
              'the instruction in words: a common name does not make two operands one arrangement, current '
              'is charge flow, an unspecified spread is not SD or SEM'),
             ('literature/literature_active_site_prompt.py',
              'the instruction in words: an unknown sites-per-monomer relationship leaves the density useful '
              'while the fraction stays unknown; do not divide a titrated estimate again or clamp a point '
              'above one'),
             ('literature/literature_product_coupling_prompt.py',
              'the instruction in words: identify the stoichiometric convention explicitly and never '
              'substitute one; keep a descriptive ratio apart from a supported physical fraction'),
             ('literature/literature_concentration_window_prompt.py',
              "the instruction in words: total reaction extent is not a specific product's fate, signed "
              'outcomes are kept, an interval average is not an initial rate, a timing sensitivity stays '
              'conditional'),
             ('literature/experimental_activity_evidence_literature_compiled_assay_inputs.py',
              '_intrinsic_reason: where an active-site amount is used as the denominator of a rate, the '
              'premises are tested again (an already active-normalized rate, the amount linkage, titrated '
              'sites, one site per monomer, a one-to-one titrant, a per-monomer molecular weight)'),
             ('literature/experimental_activity_evidence_literature_assay_grading_inputs.py',
              'EFFECT_ROUTES: the electrical and active-site cells a grader may take as a measured effect; '
              'the voltages, the driving voltage, the uncertainty cells, the molecular weight, the factor '
              'and the difference are not routed')),
 'leads_to': (('literature/lessons/literature_perturbation_calculations/populate_source_restoration/the_calculator_of_a_family_fills_cells_and_judges_nothing.py',
               'the pattern every calculator of a family follows (cells with reasons, no threshold, no '
               'credit), of which these four are variations'),
              ('literature/lessons/literature_perturbation_inputs/read_perturbation_inputs/the_reader_of_a_family_reads_every_number_from_the_bytes.py',
               'the pattern of the reader that reads each number and keeps each premise with its quotes'),
              ('literature/lessons/experimental_activity_evidence_literature_rate_domains/native_domain_trace/a_printed_limit_stays_a_limit_through_the_arithmetic.py',
               'how a printed limit stays an interval through the arithmetic of the active-site amounts'),
              ('literature/lessons/evolutionary_history_evidence_literature_concentration_window_inputs/validate_concentration_window_extraction/each_stage_of_a_reading_has_a_closed_form_and_is_accepted_only_if_it_is_what_the_stage_before_gives_again.py',
               "the forms the premises are carried in from the model's request to the sheet, and how each "
               'saved stage is checked against the one before'),
              ('literature/lessons/evolutionary_history_evidence_literature_product_coupling_calculations/populate_product_coupling/the_cells_made_from_one_pair_of_rates_are_one_contribution_and_the_reconstruction_is_the_product_again.py',
               'how the several cells made from one pair of rates are kept from counting as separate '
               'evidence'),
              ('literature/lessons/experimental_activity_evidence_literature_product_coupling_inputs/read_product_coupling_inputs/a_printed_nondetection_is_read_in_one_place_and_the_neighbouring_readers_call_it.py',
               'the one reading of a printed non-detection that neighbouring readers call'),
              ('literature/lessons/evolutionary_history_evidence_literature_assay_grading/grade_experimental_measurement/one_experiment_on_a_common_sheet_of_nine_cells_each_from_what_it_names_with_a_log_evidence_ratio_only_under_a_declared_model.py',
               'what the grader that receives these cells does with the conditions and reasons they carry'),
              ('episodes/lessons/gene_annotation/build_each_part_for_the_decision_it_serves.py',
               'step 5, setting the care by what a mistake costs: a number a later reader would take for a '
               'measurement is left empty, while a what-if no reader can mistake is kept apart as '
               'conditional'))}
