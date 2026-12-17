LESSON = {'topic': 'Estimates from the rows or cells a reader kept are made in the unit the design names (a sampling '
          'unit, a reported entry, a reported curve, one printed row), a whole-set number only when every '
          'member has a number, and an uncertainty only under a dependence that was stated',
 'use_when': 'turning read measurements (repeated readings, a roster of reported replicate values, a grid of '
             'repeated curves, one row of a data file) into means, spreads, differences, ratios or balances, '
             'where repeated readings must not count as independent replicates, a missing value must never '
             'be filled or quietly dropped, and two views that reuse one measurement must not count as two '
             'pieces of evidence',
 'files': ('task.py',),
 'with': ('populate_rate_replicate_contrast',),
 'says': 'Point: a calculation from what a reader kept first fixes what one value is, the unit the design '
         'names, and counts in it: repeated readings are averaged inside their sampling unit and the unit '
         'means count equally; a roster of reported entries counts each distinct entry once; a grid counts '
         'reported curves; a fixed data file gives one printed row. A number over the whole set is made only '
         'when every member of the set has a number; otherwise that cell is empty with the reason, and what '
         'the members that do have numbers show is described apart, never put in its place. An uncertainty '
         'of a mean or of a difference is given only under a dependence stated beside the request, and the '
         'cell carries that condition. Five calculators do this; they differ in the unit, in what a missing '
         'member does, and in which uncertainty they will give. The two kinds of evidence hold the same '
         'code; only their import lines differ.\n'
         '- Raw readings (summarize_rate_replicates, then populate_rate_replicate_contrast). Rows that carry '
         'one observation ID are one physical measurement however many times they are represented, so the '
         'count of measurements and the count of representations are kept apart; the same ID given another '
         'group, unit, basis, value or status is a conflict that is never averaged away, while one quantity '
         'written in two equivalent units is one measurement (values are exact fractions of the printed '
         'decimals times exact unit factors). Inside a sampling unit the readings are averaged, because they '
         'are repeated readings of one thing; the unit means then count with equal weight whatever number of '
         'readings each holds; the SD is of the unit means and the SE is that SD over the square root of the '
         'number of units. The instruction of this family asks for exactly this, and says that matching unit '
         'labels or equal values do not establish independence. So the SE is given only with unit_model '
         "'iid_units' (distinct units are independent draws with a common mean and variance) and the cell "
         "says so; with the default 'none' the SD is still given and the SE is empty "
         '(unit_model_unspecified). The sampling basis is kept as the table states it, units of different '
         'bases get no group mean, and different rate dimensions are never averaged together. A unit with '
         'any missing, censored, not-detected or conflicting reading is incomplete: its full-set mean is '
         "empty while its observed-point mean and SD are still filled, and the group's mean, SD and SE are "
         'empty with incomplete_sampling_units, so a mean is never made from the units that happened to be '
         'whole. Between two groups (each named by exactly arm, condition, endpoint and normalization) the '
         'difference, the retained fraction and the fractional decrease come from the exact unit means and '
         'need both group means, one endpoint, one normalization and a compatible dimension; a named group '
         "with no rows is missing_reference_group or missing_test_group while the other group's own cells "
         'stay filled (the contrast of reported entries below does the same), because a group name asked for '
         "with no rows is a requested comparison, not a measured fact, as the family's instruction says. The "
         'SE of the difference needs one more thing, the dependence, a closed choice the Episode makes from '
         "the experiment's meaning: 'paired_units' (the same unit IDs on both sides are the pairs; the SD of "
         'the per-unit differences over the square root of the pairs, conditional on independent pairs; '
         "empty with pairing_incomplete when the two sets of unit IDs differ), 'independent' (the root of "
         'the sum of the two squared SEs, conditional on independent units and groups; empty with '
         "shared_sampling_units if any unit is on both sides) or 'unknown' (empty with dependence_unknown, "
         'everything else still filled). Code checks only that the choice is possible given the unit IDs, '
         'never infers it from matching values, and the sheet lists the shared, reference-only and test-only '
         'units so the pairing can be seen.\n'
         '- Reported entries of a labelled spreadsheet (populate_rate_observation_contrast). The unit is the '
         'distinct reported entry, whose identity is the cells and labels it was read from, so the same '
         'cells selected twice count once. Entries are source-labelled reports, not physical units, so this '
         'sheet gives no standard error at all: the preparation count, the between-preparation SD, the SEs '
         'of the mean and of the difference and a corrected activity are null, and nine qualifications say '
         'what stays unknown (grouping, pairing, physical conversion, method, blank, calibration, product '
         "attribution, comparability). The group's rate, SD and cv are filled only when every distinct "
         'selected entry is observed; one blank, limit, non-detection or unsupported cell leaves them empty '
         '(incomplete_selected_roster), and so every contrast built on them, while the observed_point mean '
         'and SD describe the known entries apart. Two different cells with one label in a group leave their '
         'association unresolved: the entry count is None, the whole-group cells are empty and those entries '
         "are left out of the point summaries, because whether they are one replicate is not the code's to "
         'choose. Entries with one identity and different content are conflicting and excluded from every '
         'summary.\n'
         '- A grid of repeated curves (populate_reported_curve_precision). The unit is the reported curve, a '
         "reporting column and not a physical preparation (each cell's count basis says so). The spread of "
         'the entries at one concentration and the covariance among separately fitted curves describe what '
         'was reported and are ordinary values; the covariance of the mean of the fitted curves and of a fit '
         'to the point means hold only if the curves are independent samples, so they are returned only '
         'under a declared sampling model, in conditional_value and never in value. Each curve is fitted '
         'inside a stated finite range by a search that returns a reason and no number when it cannot '
         'establish a minimum. The two lessons on this calculator, led to below, teach both in full.\n'
         '- One printed row of a fixed data file (populate_parent_depletion_components, '
         'populate_stoichiometric_balance_components). The reader has already refused any row that lacks one '
         'of its numbers, so every cell here is a point and a sheet is whole or does not exist; nothing is '
         'emptied with a reason, and the balance calculator itself refuses the whole sheet when the acceptor '
         'lost, the phosphate or the nominal donor is not positive, since its ratios divide by them. Cells '
         'are carried as printed (an origin that says reported, the formula naming the source column or '
         "saying 'source cell') or calculated in exact decimal arithmetic: the fraction of a parent compound "
         'removed with an active protein minus each control (the inactive protein, no protein); or two '
         'balances of one time point, what the acceptor lost against the soluble products formed (sum, '
         'ratio, remainder) and the released phosphate against the products weighted 1 to 4 by the glucosyl '
         'units each added (sum, ratio, remainder), with that weighted sum over the nominal donor charge. '
         'Each cell lists a measurement key for every source cell it rests on (from the source, the '
         "workbook's hash, the sheet and the address), so views that reuse one measurement show it: the "
         "removal sheet names the active arm's key as shared_active_observation_key, and the keys of the two "
         'balances overlap; the instruction of each family says not to treat such views as independent '
         'experiments. The uncertainty of a difference or a ratio is left null, because per-arm spreads '
         'cannot give it without a covariance the file does not hold. What a number is not is said too: the '
         "balance's cell meanings say a remainder is inferred, not a measurement of insoluble product, and "
         "the removal calculator's docstring and its family's instruction say the disappearance of a parent "
         'is not the formation of a product or a rate. A row that contradicts itself refuses the whole '
         'sheet: the removal calculator compares its two subtractions with the differences the source prints '
         'in its own columns (the only formula results its reader accepts) and refuses on a mismatch; when '
         'they agree the cells hold the recomputed values, the printed ones appear only in the check, and '
         'the sheet keeps the tolerance and each exact discrepancy; the balance calculator refuses a '
         'non-positive donor charge, acceptor loss or phosphate, each a denominator.\n'
         'When a designer wants which: count in sampling units when the table gives the readings and says '
         'which belong together; count reported entries, with no standard error, when a file lists replicate '
         'values whose physical grouping it does not state; count curves when the source reports a series '
         'per run; take one row whole when the reader can refuse an incomplete row and the views made from '
         'it share measurements. Where a source prints only a mean with a spread and a count, there are no '
         'units to average, and the printed summary is taken for what it says (the lesson on how precise a '
         'reported mean is).\n'
         'Fixed numbers: none takes a decision of an Episode. The n-1 of a sample SD and the need for two '
         'values follow its definition; the unit factors (nmol to umol, per second to per minute) are '
         'equivalences; the 60 digits of the square roots and quotients of the spreadsheet and grid '
         'calculators and the 50 digits of the balance are the precision of the arithmetic; the removal '
         "check's tolerance of 1e-12 (in fraction units) sits inside code that compares arithmetic with the "
         "source's own arithmetic and is carried on the sheet; the weights 1 to 4 define the weighted sum. "
         'Where several reasons for an empty cell apply, one is named by a fixed order; it is a label code '
         "puts on an empty cell. The fit's own settings are in its lesson.",
 'shows': 'from function_library.literature.evolutionary_history_evidence_literature_rate_replicate_inputs '
          'import read_rate_replicate_table\n'
          'from '
          'function_library.literature.evolutionary_history_evidence_literature_rate_replicate_calculations '
          'import (\n'
          '    populate_rate_replicate_contrast, summarize_rate_replicates)\n'
          '\n'
          'head = '
          "'subject,experiment,arm,condition,endpoint,normalization,sampling_unit,sampling_basis,observation_id,value,unit,origin\\n'\n"
          'def row(arm, unit, obs, value):\n'
          '    return '
          "f'S,E,{arm},c,rate,none,{unit},biological_preparations,{obs},{value},umol/min,synthetic\\n'\n"
          "text = head + row('wt', 'u1', 'o1', '10') + row('wt', 'u1', 'o2', '12') + row('wt', 'u2', 'o3', "
          "'11')\n"
          "text += row('mut', 'u1', 'o4', '5') + row('mut', 'u2', 'o5', '<4')\n"
          "table = {'source_ref': 's', 'artifact_ref': 'a', 'text': text, 'representation': "
          "'synthetic_fixture', 'delimiter': ','}\n"
          "read = lambda text: read_rate_replicate_table({**table, 'text': text}, expected_subject='S', "
          "expected_experiment='E')\n"
          "for group in summarize_rate_replicates(read(text), unit_model='iid_units')['groups']:\n"
          "    print(group['arm'], group['cells']['mean']['value'], "
          "group['cells']['mean']['unavailable_reason'],\n"
          "          [(u['sampling_unit'], u['cells']['observed_point_mean']['value'], u['complete']) for u "
          "in group['units']])\n"
          "whole = read(text.replace('<4', '6'))\n"
          "ref = {'arm': 'wt', 'condition': 'c', 'endpoint': 'rate', 'normalization': 'none'}\n"
          "test = {**ref, 'arm': 'mut'}\n"
          "for dependence in ('unknown', 'paired_units', 'independent'):\n"
          '    cells = populate_rate_replicate_contrast(whole, reference=ref, test=test, '
          "unit_model='iid_units', dependence=dependence)['cells']\n"
          "    print(dependence, cells['rate_difference']['value'], cells['difference_se']['value'],\n"
          "          cells['difference_se']['unavailable_reason'], cells['difference_se']['conditional_on'])",
 'runs': 'python',
 'seen_in': (('literature/evolutionary_history_evidence_literature_rate_replicate_calculations.py',
              'summarize_rate_replicates (readings averaged inside a unit, unit means equally weighted, the '
              'SE only under iid_units) and populate_rate_replicate_contrast (the SE of a difference only '
              'under a stated dependence)'),
             ('literature/experimental_activity_evidence_literature_rate_replicate_calculations.py',
              'the same calculator for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_rate_observation_calculations.py',
              'populate_rate_observation_contrast (distinct reported entries, whole-group cells only from a '
              'whole roster, no SE) and populate_reported_curve_precision with _grid_fit (curves as the '
              'unit, conditional values under a declared sampling model)'),
             ('literature/experimental_activity_evidence_literature_rate_observation_calculations.py',
              'the same calculators for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_parent_depletion_calculations.py',
              "populate_parent_depletion_components: one row, two contrasts sharing the active arm's key, "
              "the check against the source's printed differences at CHECK_TOLERANCE"),
             ('literature/experimental_activity_evidence_literature_parent_depletion_calculations.py',
              'the same calculator for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_stoichiometric_balance_calculations.py',
              'populate_stoichiometric_balance_components: two balances of one time point over overlapping '
              'measurement keys, with DEPENDENCIES, FORMULAS and MEANINGS saying what each cell rests on and '
              'is not'),
             ('literature/experimental_activity_evidence_literature_stoichiometric_balance_calculations.py',
              'the same calculator for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_rate_replicate_inputs.py',
              "the unit and observation IDs the grouping uses are the table's own, and the calculator starts "
              'from the record checked again against its kept table'),
             ('literature/evolutionary_history_evidence_literature_rate_observation_inputs.py',
              "what the roster and the grid hand on: each entry's status and reason, and the sampling "
              'interpretation with its witnesses'),
             ('literature/literature_rate_replicate_prompt.py',
              'RATE_REPLICATE_TASK asks for readings averaged inside units and the dependence chosen from '
              "the experiment's meaning")),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_rate_observation_inputs/read_rate_observations/a_table_or_workbook_is_read_by_code_from_the_places_the_model_names_and_a_fact_that_does_not_fit_refuses_the_read.py',
               'the readers that make what these calculators take, and which of them keep or refuse a cell '
               'without a number'),
              ('literature/lessons/literature_perturbation_calculations/populate_source_restoration/the_calculator_of_a_family_fills_cells_and_judges_nothing.py',
               'the calculator of a family in general: one cell per component, an empty cell with its '
               'reason, no threshold or credit'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_observation_calculations/populate_reported_curve_precision/three_estimators_of_a_curve_are_kept_apart_and_each_cell_says_what_it_rests_on.py',
               'the grid calculator in full: which precision is descriptive, which conditional, and what '
               'each cell rests on'),
              ('literature/lessons/literature_perturbation_calculations/populate_source_summary_restoration/how_precise_a_reported_mean_is_from_its_spread_and_count.py',
               'the other design, for a source that prints only a mean, a spread and a count'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_calculations/populate_rate_contrast/a_rate_contrast_of_two_arms_keeps_every_assumption_it_was_not_given_as_an_explained_empty_cell.py',
               'the calculator of the summary rate table, whose rows carry a printed spread instead of '
               'readings'))}
