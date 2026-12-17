LESSON = {'topic': 'A calculation whose operands are cells other families saved: each operand is named by a sheet and '
          "a component and never by its value, taken through the owning family's own view as exactly one "
          'row, kept unchanged with the sheet and the chain of sources behind it, checked again when the '
          'sheet is read, and known to be the same measurement as another only by where its number was read',
 'use_when': 'building a calculation on numbers that other Episodes or other readers already read and saved '
             '(a rate, a recovery, an amount, a fitted constant, a corrected activity), so that the model '
             'names which saved cell to use instead of typing a value, a reference to an upstream sheet '
             'grants nothing beyond the one cell named, the result can be checked later against exactly what '
             'it was made from, and shared inputs are neither lost nor invented; also choosing between '
             'taking a projected cell and taking the whole saved sheet of a reported number, and between a '
             'result that is refreshed when its operand is saved anew and one whose read refuses it',
 'files': ('task.py', 'messages/read_from_child.py'),
 'says': 'Point: when a calculation rests on numbers that another family has already read and saved, it '
         'takes each of them by naming it, the reference of a saved sheet and one component of that sheet, '
         "and never by its value. The store hands that name to the owning family's own store and accepts "
         'exactly one row back; it keeps the row, unchanged, inside its own saved sheet together with every '
         'source behind it; it checks the operand again when its own sheet is read; and it decides that two '
         "operands are one measurement only from where each number was read in a source's bytes, never from "
         'equal values, matching names or a shared publication. Four families are built this way (the '
         'compiled assay sheet and its two-arm view, the measurement validation, the ion discrimination and '
         'the transport response), and the store of one reported number is built to be such an operand.\n'
         "Why it is built so. The form the model fills has no field in which an operand's number could be "
         "typed, so every number a calculation uses is one that a reader took from a source's bytes, with "
         'its quote and its place, and that a sheet saved with its formula, unit, origin and the reason it '
         'may be empty. The modules say why the operand goes through the owning store: a selected component '
         "is authorized through its own repository's exact fact view, and a source reference alone never "
         'grants the private numerical contents of an upstream sheet; the callbacks enforce receipt, scope '
         'and lineage; a read that is refused stops the action and is never turned into an unknown, while a '
         'scientific unknown keeps its partial result.\n'
         'The path, the same in every member.\n'
         "1. The request names the operand. A selector holds a namespace (the owning family's cells), a "
         'sheet reference and a component, or null. The form offers each role only the components that may '
         "stand for it (the compiled sheet's ALLOWLIST; the two-arm view's three received kinds; the ion "
         "pair's corrected_activity alone; the recovery and the relative bias of a recovery sheet), so a "
         'cell of a family that does not measure the role cannot be named for it.\n'
         "2. The reader is not given the store but callbacks, and the callbacks decide access. The store's "
         "callback refuses a sheet outside the Episode's scope, asks the owning family's store for exactly "
         "that component of that sheet (fact_cells, which reads the sheet through that store's own read "
         'before projecting it), and refuses anything but one row (selected_component_not_received, '
         'selected_activity_not_received, selected_recovery_component_not_received). The reader then checks '
         "the row against the owning family's own closed cell form and that it names the selected sheet and "
         'component.\n'
         '3. Code decides from the labels the row carries whether it may stand for its role: a populated '
         'point, a unit that converts by an exact factor, the formula, meaning and stage declarations the '
         'role needs, and a relationship to this experiment that the model stated with a quoted passage '
         '(matching names, units or one publication establish nothing). A row that cannot stand is, as a '
         'rule, still kept and shown, unavailable with its reason; a row that was not received is refused, '
         'and so, in the two-arm view, is a received row of the wrong kind for its role or one that names '
         'another construct than its arm.\n'
         '4. The saved payload holds the selection, the rows exactly as received (input_snapshots), the '
         'sources read directly, the chain of sources behind them and behind each selected sheet '
         "(parent_source_refs followed up), and the store's own record of each as it was then (the transport "
         'store, below, keeps the whole Km sheet instead of a row, names its direct sources, the Km sheet '
         'among them, with their own parent sources one step up, and keeps no copy of their records). The '
         "sheet's reference is made from that content, so the same work gives the same reference.\n"
         '5. A read of the saved sheet recalculates nothing and reads no source for a number: each snapshot '
         "must still fit the owning family's cell form and name the selected sheet and component, each "
         'operand of the saved extraction must be its snapshot, the chain of sources worked out now must '
         'equal the saved chain, and each record the store holds now must equal its saved copy. The '
         "transport store's read does not do these last two: it checks only that the saved chain is the one "
         'its record names, and instead reads the Km sheet again (below).\n'
         'How two operands are known to be one measurement. Every operand carries keys made from where its '
         'number was read. In the compiled sheet a dependency whose record has an anchor (artifact, start, '
         'end) becomes a canonical key of that span; one without an anchor stays the key it was recorded '
         'under, and an operand none of whose dependencies has an anchor says '
         "'cross_component_identity_unknown', which stays unknown: keys from different key spaces are never "
         'evidence that two cells are independent. A printed number that rests on exactly one span gets a '
         'quantity key made from that span and its unit, so the same number reached through two sheets is '
         "one quantity. The ion reader's canonical_activity_owner gives the whole make-up of an activity "
         'only when every part of it is known, and None otherwise; None is never taken as different and '
         'never as the same. The measurement validation keys a printed statistic by its artifact and byte '
         'positions (a second naming of the same bytes is an alias) and requires the recovery and the bias '
         'to rest on the same measurement keys. The transport reader keys each concentration by where its '
         "numeral lies, and the transport store's callback keys the Km by its source, artifact, section, "
         'paragraph, expression span, quantity and analyte. What follows from one key: two roles on one '
         'measurement must carry equal values and identical rows and columns in a covariance (compiled, '
         'two-arm, transport); a discrimination of one activity against itself is not made: the ratio is '
         'left unavailable with the reason reused_activity_not_ion_discrimination, or '
         'shared_activity_estimator_inconsistent when the values differ; a residual variance that is the '
         'very measurement chosen as an operand is refused (residual_reuses_selected_mean_measurement). A '
         'covariance document names the operands it covers by the keys and units the reader derived itself, '
         'and is refused otherwise; a document that covers fewer operands is a joint block of those alone '
         'and nothing completes it with assumed independence.\n'
         'The maker labels the cell for the next reader. Because the consumer tests labels and not the '
         'source, each saved cell carries what the next reader will test: a compiled cell carries its '
         'formula code (the component with _compiled), its formula, its unit, the dependencies of each role '
         'with their keys and identity status, the relationship meaning of each operand, the correction '
         "stages, the eligibility reason of each operand, and for a primitive the selected row's own value, "
         'unit and bound unchanged beside the value used. The ion calculator takes an activity only if that '
         'row is populated, its formula code is corrected_activity_compiled, its formula is the full '
         "corrected formula or the source's own already corrected value, its unit is per minute and its "
         'endpoint a transport flux, and it reads the dependencies, the stages and the molecular basis from '
         'the same row.\n'
         'What was adjusted in each member, and when a designer wants it.\n'
         'Compiled assay: six roles of one assay (q the net rate, g a contaminating contribution, k the '
         'recovery of the reporter, E the amount of the molecule, u and v the test and reference responses '
         'of a nuisance-condition control), each from a list of families (a net rate of the corrected-rate, '
         'optical, native or replicate sheets; a recovery; an amount or an active-site concentration). A row '
         'must be a populated point; an approximate or bounded row is unavailable with its own reason; units '
         "change only by exact factors (nM to uM by one thousandth, 'fraction' to 'dimensionless'), and a q "
         'already per minute is kept as a native normalized rate. The row must also mean what the role '
         'needs: a recovery stands for k only if its control is a reporter standard of the same matrix and '
         'endpoint (an enzyme-activity spike is not); an active-site concentration stands for E only if it '
         'belongs to the same preparation and assay and the sites were titrated one to one per monomer; an '
         'amount of unknown or conflicting basis does not stand; an endpoint of growth, abundance or ligand '
         "binding needs another model. A role is filled only with a relationship from that role's list, tied "
         'to a quoted passage, and the five correction stages declared. Take this when the numbers one '
         'derived quantity needs were saved by different readers that may disagree about what they measure; '
         'when all six are read straight from one source, the reader of the assay family itself, which reads '
         'them from that source, is the design.\n'
         'Two-arm view of the same store: received components (a product-coupling activity, a kinetic '
         'parameter, a recovery) are mixed with numbers read straight from a table. For a received kinetic '
         "estimate the reader goes to the row's own anchors in the source, checks that the printed token "
         "times the unit's scale is the saved value, and makes the estimate's owner from that anchor's "
         'place; it copies every public record its reader opened into the payload (public_input_records) and '
         'checks each copy against the store on every read. The comparison it serves is taught in the lesson '
         'on the two-arm assessment.\n'
         'Measurement validation: the operands are a recovery and its relative bias from one recovery sheet, '
         'and they must be one pair. recovery_pair_reasons judges the two rows against each other (same '
         "sheet, source, control kind, section and quoted meanings, the family's own formula for each, the "
         'same nonempty measurement keys, fraction units, recovery minus one exactly the bias, a reporter '
         'standard and not an enzyme-activity spike). A pair that fails does not stop the call: its reasons '
         'empty only the cells that need the pair and are copied onto them, the cells that need only the '
         'printed precision stand, and the check of the extraction, which the calculator runs again before '
         'it uses the pair, works the reasons out again from the two kept rows, so an extraction cannot '
         'carry other reasons than its rows give. Take this when two cells of an earlier sheet are '
         'meaningful only together.\n'
         'Ion discrimination: the operands are two corrected activities of compiled sheets, and what is '
         'checked is what ties them together: ownership (above), a two-by-two covariance document named by '
         'the activity keys and dependency keys the reader derived, tested exactly on fractions, with a '
         'synthetic origin only for a synthetic source, and a claim that a difference in conditions was '
         'adjusted for, which is verified inside the saved activity (the stage already applied, or not yet '
         'applied with the roles it uses present and meaning what the correction needs) and is otherwise '
         'adjustment_not_in_compiled_activity. A covariance document that fails records its status and '
         'empties only the variance cells; it never removes the ratio. Take this when a comparison of two '
         'saved results must not compare one result with itself or credit a correction the numbers do not '
         'carry.\n'
         'Transport response: one operand, an apparent Km, is a whole saved sheet of one reported number, '
         'named in the form as km_sheet_ref and nothing else. The store takes it through the quantity '
         "store's full read, not a projected cell, and refuses it unless it is apparent_km in uM, finite, "
         'with a spread of unspecified or unreported kind, read from the source record and artifact the '
         'sheet names, and bound to a subject and an analyte that are records of that source with the '
         "sheet's own labels (literature_transport_apparent_km_required, "
         'literature_transport_km_source_mismatch, literature_transport_km_binding_mismatch). It keeps the '
         "whole saved Km payload, gives the apparent_km cell the origin the Km's own sheet saved (a reported "
         'quantity is never relabelled by the kind of source of this call), and takes its subject and '
         "analyte bindings from the Km's sheet. Its read goes further than the others: it reads the Km sheet "
         'again through the quantity store and refuses the transport sheet when the payload or the bindings '
         'are no longer what was saved. Its other two operands are numerals of the paper itself, and two '
         'readings count as one kinetic curve only when every context passage they quote is the same span. '
         'Its covariance is named only by covariance_source_ref, a retained document, which is taken only '
         'when all three operands exist and only if its measurement keys and units are those of the three '
         'operands just read (covariance_measurement_owner_mismatch). Take this when the operand is a number '
         'whose meaning (which quantity, which unit, bound to which subject and analyte) lives in the sheet '
         'that holds it rather than in one projected cell.\n'
         'Reported quantity: the producer. LiteratureQuantityRepository reads one printed number once, keeps '
         'the literal and leaves every modelled cell empty, so that a later family names the sheet instead '
         'of taking the number as an argument (its own lessons).\n'
         'When the operand sheet is saved anew. The compiled, measurement-validation and ion stores have '
         'providers that begin literature.a105. and name their operand sheets under the key sheet_ref in the '
         'request, which the automatic refresh reads as the inputs of the calculation, so a newer current '
         'version of an operand sheet reruns the calculation above it. The transport store names its Km '
         'under km_sheet_ref and its provider, literature.experimental.transport_response, is outside the '
         'refresh, so a transport sheet is never rerun; what guards it is that its read refuses it once the '
         'Km sheet no longer reads as saved. Choose the refresh where results above should follow their '
         'inputs automatically; choose the re-read where a result must stop reading rather than outlive a '
         'change to its operand.\n'
         'Custody, by kind of evidence. The readers and calculators are the same code in both kinds; the '
         'stores differ only in custody, as the pattern lessons on the store say. Where a store keeps its '
         'own custody, the owning store it asks is built for the same run, and its fact_cells refuses a '
         'sheet the Episode was not given (literature_sheet_not_received); the transport copy refuses a Km '
         'sheet, like any source it reads, that is not among the records the Episode received '
         '(literature_source_not_received); and the two-arm view lets its reader open a record only if the '
         'Episode received it or it is named inside the visible part of a selected row '
         '(common_assessment_public_binding_not_received). Where custody is left to the store the Episode is '
         'given, the same callbacks check scope alone.\n'
         "Fixed numbers: none takes a decision of an Episode. 'Exactly one row' is what a selection of one "
         'component of one sheet must return; the unit factors are equivalences.',
 'shows': 'from '
          'function_library.literature.evolutionary_history_evidence_literature_ion_discrimination_inputs '
          'import canonical_activity_owner\n'
          "def activity(sheet, keys, status='partly_canonical'):\n"
          "    # a corrected_activity row as a saved compiled sheet hands it on: the source's own already "
          'corrected value\n'
          "    return {'sheet_ref': sheet, 'unit': 'per_min', 'formula': "
          "'source_already_corrected_amount_normalized_value',\n"
          "        'correction_stages': {name: 'already_applied' for name in ('background', 'contaminant', "
          "'recovery', 'molecule_amount', 'nuisance_condition')},\n"
          "        'dependencies': [{'role': 'q', 'identity_stage': None, 'quantity_key': "
          "'quantity_of_span_A',\n"
          "            'canonical_physical_keys': keys, 'recorded_dependency_keys': [], "
          "'physical_identity_status': status}]}\n"
          "one = activity('sheet_1', ['physical_span_A'])\n"
          "other = activity('sheet_2', ['physical_span_A'])\n"
          "unanchored = activity('sheet_3', [], 'cross_component_identity_unknown')\n"
          'print(canonical_activity_owner(one) == canonical_activity_owner(other))  # two sheets, one '
          'printed number: one owner\n'
          "print(canonical_activity_owner(unanchored))  # unknown stays unknown, never 'different'\n",
 'runs': 'python',
 'seen_in': (('literature/evolutionary_history_evidence_literature_compiled_assay_storage.py',
              "populate: the component callback (scope, the owning family's fact_cells, exactly one row, the "
              'snapshot kept); _input_repository: which store owns which namespace; _ancestors and the saved '
              "payload; read: each snapshot checked against the selection and the owning family's cell form, "
              'the chain and records compared; _populate_common and _read_common_bound: the two-arm view, '
              'with public_input_records'),
             ('literature/experimental_activity_evidence_literature_compiled_assay_storage.py',
              'the same callbacks with the owning store built for the run; _populate_common narrows '
              'read_record to what was received or named in the visible part of a selected row (for a '
              "kinetic row only the side its component names) or is that row's evidence source"),
             ('literature/evolutionary_history_evidence_literature_compiled_assay_inputs.py',
              'ALLOWLIST and selector_schema: which component may stand for each role; _quantity: exact unit '
              'factors and the quantity key; _dependencies: canonical keys from anchors and the explicit '
              'unknown; _covariance_blocks: a document must name the keys the reader derived, and documents '
              'that overlap must agree on every shared entry and status; _common_received_estimate: a '
              "received kinetic estimate checked against its own anchor and owned by that anchor's place"),
             ('literature/experimental_activity_evidence_literature_compiled_assay_inputs.py',
              'the same code for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_compiled_assay_calculations.py',
              '_role_reason: what each role needs before its value is used; populate_compiled_assay: each '
              'cell given the dependencies of the roles it rests on; _matrix: roles on one quantity must '
              'have equal values and rows'),
             ('literature/experimental_activity_evidence_literature_compiled_assay_calculations.py',
              'the same code for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_ion_discrimination_inputs.py',
              'read_ion_discrimination_inputs: exactly one corrected_activity row of the selected sheet, '
              'checked against the compiled cell form; canonical_activity_owner, activity_key and '
              'dependency_keys; the covariance document named by the derived keys; adjustment bindings '
              'verified inside the saved activity'),
             ('literature/experimental_activity_evidence_literature_ion_discrimination_inputs.py',
              'the same code for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_ion_discrimination_calculations.py',
              '_compiled: the labels it requires of each activity (formula code, formula, unit, endpoint) '
              'and the refusal of one activity compared with itself'),
             ('literature/experimental_activity_evidence_literature_ion_discrimination_calculations.py',
              'the same code for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_ion_discrimination_storage.py',
              'populate: read_component asks LiteratureCompiledAssayRepository.fact_cells for one '
              'corrected_activity; the two snapshots and the chain saved; _validate_bindings and read: '
              'snapshot, operand and selection compared, sources and records compared'),
             ('literature/experimental_activity_evidence_literature_ion_discrimination_storage.py',
              'the same payload with the compiled store built for the same run, so an activity is handed '
              'over only from a sheet the Episode was given'),
             ('literature/evolutionary_history_evidence_literature_measurement_validation_inputs.py',
              'recovery_selector_schema and _operand: the selection and the one row; recovery_pair_reasons: '
              'the two rows judged as one pair; _deduplicate: one measurement named twice is an alias'),
             ('literature/experimental_activity_evidence_literature_measurement_validation_inputs.py',
              'the same code for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_measurement_validation_calculations.py',
              "the pair's reasons copied onto the cells that need the pair, and only those"),
             ('literature/experimental_activity_evidence_literature_measurement_validation_calculations.py',
              'the same code for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_measurement_validation_storage.py',
              'populate: read_component asks the recovery store for one component; the snapshots and the '
              'chain saved; _validate_bindings: the snapshots must be exactly those of the selection'),
             ('literature/experimental_activity_evidence_literature_measurement_validation_storage.py',
              'the same, with the recovery store built for the same run'),
             ('literature/evolutionary_history_evidence_literature_transport_inputs.py',
              '_quantity: the Km comes only from read_quantity and must name the same sheet; the covariance '
              "document's measurement keys must be the three operands'; the curve key made from the quoted "
              'spans'),
             ('literature/experimental_activity_evidence_literature_transport_inputs.py',
              'the same code for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_transport_calculations.py',
              'two operands with one measurement key must have equal values and identical covariance rows'),
             ('literature/experimental_activity_evidence_literature_transport_calculations.py',
              'the same code for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_transport_storage.py',
              "_quantity: the Km sheet read through the quantity store and checked; _quantity_key: the Km's "
              "key from where it was read; populate: the whole Km payload kept, the Km's own origin and "
              "bindings used, and one assay reference published for each role's curve passage; read: the Km "
              'sheet read again and compared'),
             ('literature/experimental_activity_evidence_literature_transport_storage.py',
              'the same, with the quantity store opened for the same run and the Km sheet itself required to '
              "be among the records the Episode received; a replayed operation key goes through the store's "
              'own read before the saved outcome is returned, so a Km sheet that no longer reads as saved '
              'makes the replay fail'),
             ('literature/literature_compiled_assay_prompt.py',
              'COMPILED_ASSAY_TASK: the model is told to nominate the saved operands, their relationships to '
              'the assay and the correction stages, that matching names, units or publication do not '
              'establish applicability, and that deterministic functions do the validation, unit conversion '
              'and arithmetic'),
             ('literature/evolutionary_history_evidence_literature_quantity_storage.py',
              'LiteratureQuantityRepository.read: the read the transport store calls; the sheet of one '
              'printed number that is the operand'),
             ('literature/experimental_activity_evidence_literature_quantity_storage.py',
              'the same sheet in a store that keeps its own custody'),
             ('literature/evolutionary_history_evidence_literature_rate_storage.py',
              "fact_cells projects through the owning store's own read"),
             ('literature/experimental_activity_evidence_literature_rate_storage.py',
              'fact_cells refuses a sheet the Episode was not given and copies only admitted cells of '
              "another Episode's sheet"),
             ('literature/experimental_activity_evidence_literature_sheet_updates.py',
              '_supported and _refs: only literature.a105. providers take part, and the inputs are the '
              'values under sheet_ref in the request'),
             ('literature/evolutionary_history_evidence_literature_calibration_recovery_storage.py',
              'calibration_recovery_cells_schema: the row form a recovery operand is checked against')),
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_rate_storage/LiteratureRateRepository/the_store_of_a_family_saves_once_reads_back_without_recomputing_and_hands_up_only_what_was_asked.py',
               'the store every member subclasses: saved once, read back without recomputing, only the cells '
               'asked for handed up'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_storage/LiteratureRateRepository/the_same_store_with_custody_left_to_a_scoped_store.py',
               'why one copy of each store keeps no ledgers and checks scope alone'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_storage/LiteratureRateRepository/a_saved_sheet_is_taken_again_on_a_replay_and_on_a_read_by_checks_each_family_chose_how_deep_to_make.py',
               'how deep a read goes in each family, of which the operand checks here are one choice'),
              ('literature/lessons/experimental_activity_evidence_literature_compiled_assay_inputs/read_compiled_assay_inputs/a_covariance_document_is_checked_on_floats_with_an_allowance_or_on_fractions_with_none.py',
               'how a covariance document over these operands is tested: floats with an allowance or exact '
               'fractions'),
              ('literature/lessons/experimental_activity_evidence_literature_sheet_updates/publication/saving_a_sheet_refreshes_what_was_calculated_from_it_by_code.py',
               'the refresh that reruns a calculation when an operand sheet is saved anew'),
              ('literature/lessons/evolutionary_history_evidence_literature_compiled_assay_calculations/populate_common_assessment/a_comparison_of_two_arms_carries_a_named_alternative_beside_it_and_a_number_resting_on_an_assumption_never_sits_in_value.py',
               'the two-arm view of the compiled store, whose estimates are taken this way'),
              ('literature/lessons/evolutionary_history_evidence_literature_compiled_assay_calculations/populate_compiled_assay/a_correction_a_measurement_already_carries_is_an_identity_and_every_part_that_can_be_formed_is_kept.py',
               'what the compiled calculator does with the six operands once they are taken'),
              ('literature/lessons/evolutionary_history_evidence_literature_quantity_storage/LiteratureQuantityRepository/the_store_of_one_reported_number_keeps_the_literal_and_leaves_every_modelled_cell_empty.py',
               'the sheet of one reported number that the transport response takes as its Km'),
              ('literature/lessons/evolutionary_history_evidence_literature_active_site_storage/LiteratureActiveSiteRepository/what_a_returned_row_carries_beside_its_value_and_how_numbers_nobody_asked_for_are_kept_out_of_it.py',
               'the labels a recovery row carries, on which the pair is judged'),
              ('literature/lessons/evolutionary_history_evidence_literature_assay_grading_inputs/read_assay_grading_inputs/a_held_cell_or_printed_number_enters_the_common_sheet_as_one_operand_routed_by_its_quantity_keeping_its_limits_origin_and_measurements.py',
               'the grader, the other reader that takes saved cells as received components'))}
