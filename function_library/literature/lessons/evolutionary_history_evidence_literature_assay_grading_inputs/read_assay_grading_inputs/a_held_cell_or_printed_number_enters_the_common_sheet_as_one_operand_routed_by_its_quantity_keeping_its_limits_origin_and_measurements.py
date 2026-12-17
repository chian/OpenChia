LESSON = {'topic': 'A number reaches the common grading sheet only as an operand code made from something held (a '
          'saved cell of a reader, the bytes of a printed number and its unit, a retained database row), '
          'routed by the quantity it measures, keeping its limit, its origin, the physical measurements '
          'under it and its caveats as words, with a refusal at reading and an empty ratio in the grader '
          'that keep an estimated variance from passing as known; a family of measurement may instead hand '
          'its cells over already in the operand form',
 'use_when': 'a judge of an experiment takes numbers that other pieces read or calculated, and must know of '
             'each whether it is a point, a limit or nothing, where it ultimately came from, which physical '
             'measurements it shares with the numbers it is compared with, and what it must not be used as; '
             'the Episode chooses which evidence stands for each role, code fetches it, and no number is '
             'typed by a model',
 'files': ('task.py', 'messages/read_from_child.py'),
 'with': ('assay_grading_population_schema', 'source_schema'),
 'says': 'read_assay_grading_inputs(arguments, read_source=, read_cells=, read_record=, '
         'read_database_request=) turns the closed form an Episode filled for one experiment into the '
         "grader's input. The form (assay_grading_population_schema) is the grader's own input form copied "
         'and changed where the Episode chooses: the version is dropped, the source and its kind are added, '
         "the experiment reference is required, and each role holds one of: a received component (a reader's "
         'namespace, a sheet reference and a component name), a source_number (a selector of a printed '
         'numeral and a separate witnessed span for its unit, with an origin of reported, proposed or '
         'synthetic), for the effect only a database_measurement selector, or null. There is no field in '
         'which a value can be typed: a number reaches the grader from a cell another piece calculated or '
         'from the bytes of a source, and a role the Episode cannot fill is null, which the grader keeps as '
         "missing. Each verdict's supporting references must be anchored reference records.\n"
         'Authentication comes first. The experiment reference must be an anchored reference record of type '
         "'assay', the assertion a hypothesis record, and every supporting reference a reference record "
         "whose anchor's quote is found again at its span in the source's bytes and whose artifact is the "
         'one that span lies in. The callbacks are the custody: the store refuses what the Episode does not '
         'hold.\n'
         'A received cell (_component). read_cells must return exactly the one row asked for, of that sheet '
         'and component, and it is checked against the schema of the kind of sheet its namespace names '
         '(source_schema, from the closed table SOURCE_SCHEMAS, imported only when asked; the same table is '
         'the list of namespaces the form offers, so a model cannot pick a kind the reader would not know). '
         "Its status is then decided from what the reader's sheet says, in this order: a reported censoring "
         "becomes 'bounded' with its limits (unless the reader marked its meaning unknown or conflicting); a "
         "reported non-detection, negligible, unknown or conflicting meaning becomes 'unavailable' "
         "('native_<meaning>_is_not_point'); any other limit is 'bounded' without a usable bound "
         "('bounded_component_requires_bound_model'); a cell not populated or without a value is unavailable "
         "with the reader's reason; an approximate cell is unavailable "
         "('approximate_component_requires_uncertainty_model'); only what is left is a point. Reading a "
         'printed limit or an approximation as the number it prints would make a limit into a measurement. '
         'Units are scaled to their canonical form by exact factors, a bound with them; a unit the table '
         "does not know is kept as the reader gave it. The origin is the reader's, except that any "
         "synthetic, then proposed, then graph-derived input followed through the reader's own records "
         "overrides it, with 'contains_<origin>_inputs' said. The measurement keys are gathered from "
         'everything the row names as a physical owner (input keys, covariance owners, canonical keys, '
         'dependency spans; for a kinetic cell only the arm it uses; for an interaction cell only the ligand '
         'and subject roles it uses), because the grader can only ask whether two operands share a '
         'measurement of keys that were kept. A cell with no physical owner gets an identity made from its '
         "sheet and component and 'physical_measurement_identity_unknown': a saved component records reuse, "
         "never independence, so it is not silently given independent noise. The reader's caveats travel as "
         "words: what the cell is conditional on, its limitations, the parameter's definition and the "
         "endpoint, 'estimated_covariance' or 'unknown_covariance' where the variance or covariance behind "
         'it is estimated or unknown, an unsettled reader interpretation, and the notes of a namespace (a '
         'gel display is not a calibrated occupancy and region alternatives are not sampling variance; a '
         'partner change keeps its non-partner control in scope).\n'
         'A printed number (_literal). The numeral is read from the bytes at its selector and its unit from '
         'a span of the same source, representation and artifact that follows it with nothing but white '
         "space between and is not cut short; a unit in a shared table header is not this shortcut's case "
         'and goes through the typed reader of that table, and a single reported Km, kcat or catalytic '
         'efficiency is read by the kinetic reader, which hands back a received component for this form (the '
         "form's own description says both). A plain numeral is a point; an explicit observed lower limit "
         "('>', 'at least', 'or more') or an upper limit is a bounded operand; an approximation, an interval "
         "or a limit with no stated direction is kept as unavailable with the reader's reason code, and so "
         'is a unit the table does not know. A numeral cut short, a comma inside it, a unit away from its '
         'numeral or from another source refuses the call. The measurement key is the physical byte span of '
         'the numeral, so the same number selected twice is one measurement. A database row is read by the '
         "database reader, with the value, unit and physical identity the row holds. Where the form's source "
         'is a synthetic fixture, a number read from that source is marked synthetic whatever origin the '
         'form gave.\n'
         "Routed by the quantity, not by the source. EFFECT_ROUTES gives, for each reader's namespace, the "
         'one kind of experiment whose grading may take its cells as the measured effect and, per component, '
         'the quantity kinds it may be graded as; a received effect from a routed namespace is refused '
         "(assay_grading_native_quantity_mismatch) unless the form's kind and quantity are the route's. The "
         "code's comment gives the rule: measurements are routed by scientific quantity, not by source case, "
         'and a variance, an error bar or an earlier evidence score is not a measured effect. Two crossings '
         "are written in because the cell is rightly judged as another kind: a controlled gel's display "
         "fractions may be graded as ligand binding with the quantity a band's display fraction, and a "
         "kinetic reader's Km as a transport parameter. Completion-time cells can only be a completion time "
         'or its ratio, and product-partition cells only a product distribution. A namespace not in the '
         "table is not routed and the form's choice stands.\n"
         'Two guards at reading time, because they depend on what the cells say. A prediction model that '
         "declares the variance known, with an effect variance that carries 'estimated_covariance' or "
         "'unknown_covariance' or whose contribution says it is estimated, refuses the call: a "
         'known-variance comparison must not quietly take an estimated uncertainty as known. A recovery '
         'whose control is anything but a reporter standard (an enzyme spike) is kept as unavailable '
         "('enzyme_spike_is_not_reporter_recovery'), so the recovery cell stays empty instead of passing on "
         'the wrong control (this one is not a refusal). The grader then reads the words again on each '
         'operand the ratio rests on: unknown, unresolved or conflicting empties the evidence ratio under '
         'any model, an estimated variance or covariance empties it under the known-variance model only, and '
         'the keys are compared so that a prediction resting on the observed measurement leaves its error '
         'empty.\n'
         'Unavailable and refused are kept apart: what the source does not let the reader read stays as an '
         'operand with its reason, and the grader leaves what depends on it empty; what the call was wrong '
         'to select refuses it.\n'
         'Variation: the six-kind copy. The other copy of this file is the same code; its table of '
         "namespaces takes each schema from that kind of evidence's own modules. Its EFFECT_ROUTES still "
         'send ratio, gel, amount and active-site cells to protein_signal and protein_amount, kinds its '
         'grader does not have, so there such a cell cannot stand as the measured effect at all; only a '
         "gel's display fraction enters, by the crossing into ligand binding. A designer who drops kinds "
         "from the grader keeps this in mind: the routing table, not the grader, decides which readers' "
         'cells can still be graded.\n'
         'Variation: the operands made by the sender. literature_perturbation_operands does the same job '
         'from the other side. LiteraturePerturbationOperandProjection is a second view over the sheets the '
         'intervention family already saved, not a second sheet: project_cells reads each saved sheet '
         "(checking that its saved artifact's bytes hash to the artifact's name) and returns, per requested "
         'component (the three endpoints, the perturbation and restoration differences, and the variance of '
         "the mean of each), a row whose cell is already the grader's operand_schema, with its quantity kind "
         '(a native endpoint or a difference of endpoints), the effect a variance belongs to, and the '
         'original cell kept whole beside it. No new arithmetic is done. The restoration index and the other '
         'readings of the calculation are not offered: they stay diagnostics, and the grader works from the '
         'measured values with its own comparison. A sheet of points only has no variance cells, and their '
         "absence is passed over, never filled. The operand keeps each arm's measurement key and adds a "
         "second key made from the source artifact and the measurement's own id, because the first holds the "
         'identity of the acquisition and the same bytes acquired again would otherwise look like a new, '
         "independent observation; an arm without a key adds 'physical_measurement_identity_unknown'. Its "
         "caveats are words the grader reads: '<status>_variance' on a variance ('estimated_variance' "
         "empties the ratio under the known-variance model only, 'unknown_variance' under any), the "
         "variance's scope, 'conditional_sampling_assumption_unresolved', "
         "'statistical_interpretation_unresolved' and 'conditional_covariance_assumption_unresolved' (each "
         "empties the ratio under any model), and 'reported_bound_is_not_sampling_variance' (which does "
         "not). Unit spellings are folded to the grader's (minutes as min, mg_per_mL as mg/ml, and their "
         'squares), each with a multiplier of one. The view is received on its own (received_table): holding '
         'the older point or summary views of a sheet does not grant it, a sheet not permitted is refused, '
         'and validate_returned_values recomputes each returned row from the saved cells and refuses one '
         'that differs or comes twice. read_operand is the receiving side: it takes a component only in a '
         'role its quantity fits (an effect, the variance of an effect of the same kind, a prediction of the '
         'same kind), needs exactly one received row, and appends '
         "'perturbation_measurement_requires_intervention_design_assessment' to every operand; it checks the "
         'kind and not which difference or which endpoint, so a variance of one difference passes beside an '
         'effect that is the other. In this library no file calls read_operand, and its namespace and '
         'quantity kinds are not among those of the reader above: the view fixes the operand form, and the '
         'grader that takes it is not here. A designer makes the operands on the sending side when the '
         'family knows best which arms a number rests on and what its variance covers, and on the receiving '
         'side, as above, when one grader takes cells from many readers.\n'
         'Fixed numbers: none takes a decision. The unit factors are exact equivalences (60 minutes to the '
         'hour, 1000 micromolar to the millimolar, squared units by the square), a percent becomes a '
         'fraction, and the routing and namespace tables are closed lists of names.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_assay_grading_inputs.py',
              'read_assay_grading_inputs, _support, _component, _literal, EFFECT_ROUTES, SOURCE_SCHEMAS and '
              'the two guards'),
             ('literature/experimental_activity_evidence_literature_assay_grading_inputs.py',
              'the same code; its routes to protein_signal and protein_amount name kinds its own grader does '
              'not have'),
             ('literature/literature_perturbation_operands.py',
              '_operand makes the operand on the sending side; project_cells and validate_returned_values; '
              'read_operand receives it and appends the design caveat'),
             ('literature/evolutionary_history_evidence_literature_assay_grading.py',
              'operand_schema, the one operand shape; _uncertainty_qualification and the key check that read '
              'what the operands carry'),
             ('literature/experimental_activity_evidence_literature_assay_grading.py',
              'the same operand shape and checks in the six-kind copy'),
             ('literature/evolutionary_history_evidence_literature_assay_grading_storage.py',
              'populate supplies the four callbacks that are the custody of this reader'),
             ('literature/experimental_activity_evidence_literature_assay_grading_storage.py',
              'the same callbacks for the six-kind copy'),
             ('readers/experimental_activity_evidence_experimental_database_measurements.py',
              'read_measurement: the operand made from a retained database row, offered for the effect only'),
             ('forms/evolutionary_history_evidence_communication.py',
              'a report field bound to the perturbation operand cells must carry exactly their '
              'cells_schema')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_assay_grading/grade_experimental_measurement/one_experiment_on_a_common_sheet_of_nine_cells_each_from_what_it_names_with_a_log_evidence_ratio_only_under_a_declared_model.py',
               'what the grader makes of these operands, and which of their words empty which cell'),
              ('literature/lessons/literature_perturbation_inputs/read_perturbation_inputs/the_reader_of_a_family_reads_every_number_from_the_bytes.py',
               'the reader of a family of measurement, whose saved cells this reader takes'),
              ('literature/lessons/experimental_activity_evidence_literature_rate_domains/native_domain_trace/a_printed_limit_stays_a_limit_through_the_arithmetic.py',
               'how a printed limit is carried through arithmetic as an exact interval, which is neither a '
               'point nor a confidence interval'),
              ('readers/lessons/experimental_activity_evidence_experimental_database_measurements/read_measurement/a_model_names_the_place_of_a_database_cell_and_code_reads_it_from_a_complete_request_keyed_by_the_providers_own_identifiers.py',
               'the third source of an operand: a cell of a retained database record'),
              ('literature/lessons/literature_perturbation_calculations/populate_source_restoration/a_restoration_index_is_the_product_of_factors_each_needing_a_fact_the_caller_supplies.py',
               'the cells the operand view copies, and the index it does not offer'),
              ('literature/lessons/evolutionary_history_evidence_literature_active_site_storage/LiteratureActiveSiteRepository/what_a_returned_row_carries_beside_its_value_and_how_numbers_nobody_asked_for_are_kept_out_of_it.py',
               "the sending side: what a family's row carries beside its value, and why the row form a store "
               'returns is the very schema this reader checks it against'))}
