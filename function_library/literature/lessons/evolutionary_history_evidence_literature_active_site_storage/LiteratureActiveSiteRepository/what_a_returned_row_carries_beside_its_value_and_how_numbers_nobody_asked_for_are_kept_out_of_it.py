LESSON = {'topic': "What a family's store hands up is rows, not the sheet: one requested cell each, with only what "
          'that cell rests on, closed statements of what it does not establish, and source context from '
          'which every number the receiver did not ask for is kept out, by one of five adjustments',
 'use_when': "handing a parent or a grader single calculated results out of a child's private sheet so that "
             'each can be judged alone, with the meanings and source places it rests on, while no quoted '
             'text carries across a number nobody asked for; choosing how much source text goes up beside a '
             'number',
 'files': ('messages/final_to_parent.py',
           'messages/read_from_child.py',
           'messages/msg_to_child.py',
           'task.py'),
 'says': "Point. A parent never receives a child's sheet. It receives rows: one per requested cell of one "
         'saved sheet, copied or rebuilt from the saved sheet (never typed by a model), and beside the cell '
         'only what that cell rests on, the statements of what it does not establish, and context the '
         'receiver may read without being handed any other number of the sheet. The row has one closed form '
         'per family (<family>_cells_schema): every field required, no field added, words from closed lists, '
         'records as typed references, a number or null where a number goes. For most families the same '
         "function is what the grader's registry of received cells imports (SOURCE_SCHEMAS in the assay "
         "grading inputs) and what a report field bound to the family's namespace must carry exactly "
         '(forms/evolutionary_history_evidence_communication.py), so what the store returns and what the '
         'receiver accepts cannot drift apart. The form fixes the shape; the saved sheet fixes the content: '
         'validate_returned_values accepts a returned list only if each row equals, in canonical form, the '
         'row projected again from its saved sheet, with no sheet and component twice. A grader then takes '
         'only the components its own table of routes lists as measured effects (EFFECT_ROUTES); the others '
         'reach it as operands or not at all.\n'
         "What the parent asks for. Components by name from the family's closed list; a repeat or an unknown "
         'name is refused before any source is read. Adjustments: when project_cells is given no names, some '
         'stores return every component (binding, binding interaction, printed-signal source, balance, '
         'calibration recovery) and the product-partition store returns none (its comment: parent-owned '
         'selections default to empty; a caller asks for every cell by naming COMPONENTS); the '
         'controlled-response and gel stores have no default, so the parent must always name the keys it '
         'wants. Where populate takes the components from the assignment (calibration recovery, and the '
         'stores below), an assignment that names none is handed up none. Some fix the request when the '
         'sheet is made: every cell is calculated and saved, only those the assignment named are returned, '
         'and a component not named then is refused when asked for later (channel, product coupling, the '
         "curve view of rate observations). Where the request roster must equal the assignment's, a "
         'difference is refused (concentration window, endpoint signal, summary precision, measurement '
         'comparison). Where a sheet holds many cells of several kinds, the parent names views as well as '
         'components and may narrow to exact keys: the controlled-response store has six views with keys '
         'such as final:<component> or joint:<index>:<component>, and a nominated alternative that cannot be '
         'used still comes back, all unavailable with its reason, so the parent sees it was nominated; the '
         'gel store has five views with keys such as lane:<assignment>:<lane>:<component>, every id inside a '
         'key written in percent form so a colon in an id cannot be read as a separator.\n'
         'Only what the cell rests on. Each row names the sheet and its evidence source and the keys of the '
         "measurements it was computed from (input_measurement_refs, measurement_key): an amount's numerator "
         "cell rests on the numerator's measurement only, a corrected activity on all six operands. A "
         'measurement key is made from where the number was read, so two roles read at one place are one '
         'measurement and two equal numbers at two places are two; that is how a grader counts a shared '
         'measurement once. The narrowing is done by a table where the cells differ much: the comparison '
         'store says for each of its 26 components which roles, relationships, model premises and covariance '
         'it uses, and a row carries those only; the coupling store puts the reaction account only on the '
         'five cells whose arithmetic uses it and the covariance (status, keys, basis, never the matrix) '
         'only on the three variance cells; the summary-precision store cites only the route that supplied '
         'the count; the perturbation summary form allows a premise only for the roles its component was '
         "calculated from. The opposite adjustment is to repeat the sheet's context on every row: a recovery "
         'row carries the control kind, section, scope and quoted description of the experiment, so a later '
         'step given two rows can check that they are of one sheet and one meaning and that the bias equals '
         'recovery minus one before combining them (recovery_pair_reasons); a balance row repeats the file, '
         'the source cells, the conditions and the premise it depends on. Repeat the context when rows are '
         'combined downstream; narrow it when one row is judged alone.\n'
         'What the row does not establish, fixed by the form. A statement a row must carry is a field that '
         "can take one value only, or a field typed null, or one constant list: the figure row's six "
         'single-valued fields (bound kind conditional_digitization_not_confidence_interval, evaluation '
         'scope, statistical uncertainty not_extracted, corrections not_applied, target correspondence and '
         "partner necessity not_evaluated); the binding row's confidence and parameter bounds typed null, so "
         "a printed limit cannot be read as either; the balance row's spread, covariance, attribution, "
         "reliability multiplier and annotation credit typed null; the parent-depletion row's 'unknown' "
         "repetition basis and covariance as constants; the channel row's eleven limits, the endpoint row's "
         "dependency statements, the coupling row's fourteen qualifications; a model that is not built is "
         'named as such (model_input_status not_supplied_by_native_operation and model_reader_capability '
         'unimplemented in the binding-interaction and kinetic rows, whose model cells a second sheet over '
         'the saved one makes). A row that left a statement out would not fit the form, so none can be '
         'dropped on the way to a grader. A formula crosses as a code from a closed list with its meaning '
         'kept in the store (FORMULA_MEANINGS); because the form language holds finite lists only, which '
         "code belongs to which component is checked against the saved sheet, not by the form. The Episode's "
         'own readings (assay design, protein arrangement, signal kind) travel on every row marked '
         'episode_source_interpretation.\n'
         'What the references point to. In the transaction that saves the sheet the store saves a record for '
         'each meaning the Episode quoted, so a row points to it rather than repeating it. What names a '
         'record is a choice with a consequence: named by field and exact place (assay, amount, figure, '
         'perturbation, kinetic, optical, binding interaction), the same words quoted elsewhere are another '
         'record; named by source, role and label (binding, ratio), the same label in the same role of the '
         'same source is one record and one label in two roles is two; named by source, role and the whole '
         'stated meaning with its witnesses, and made only when the meaning is known and a witness was '
         "authenticated (printed-signal source); named by the meaning's key and witnesses (gel: "
         'global:<name> or lane:<id>:<name>), so one protein named as the subject of two lanes is two '
         "records, while every witness becomes a record whatever the meaning's state. In each case equal "
         'labels prove no identity. Families that publish no records of meanings at all (active site, '
         'channel, completion time, summary precision, measurement comparison, replicate rates, balance, '
         'parent depletion) send the identity of what was measured only as typed fields, quotes with a '
         'status, or quote windows the parent chose.\n'
         'Keeping out numbers nobody asked for: five adjustments of one rule.\n'
         "(1) An operand's printed number only on its own cell. The reading of a number (its place, text and "
         'unit) is given only in the row of the cell that is that number; a derived cell carries its '
         "operands' keys and no reading. Active site: a total concentration has two operands, a difference "
         "four, each without its numeral. Binding interaction: each role's values part is requested only in "
         "that role's parameter row and not_requested, with nulls, everywhere else. Kinetic: a spread's "
         "numbers only on the row of its parameter. A receiver that needs an operand's number asks for the "
         "operand's own cell.\n"
         '(2) A quoted meaning over a hidden number is withheld whole. A supporting quote whose span '
         'overlaps, in the same artifact, a numeral the row does not expose comes back with a status and no '
         'witness: withheld_amount_operand (active site), withheld_time_operand (completion time), '
         'withheld_electrical_operand (channel, which also withholds a quote holding any number printed with '
         "an electrical unit that is not the cell's own, because a selected quotation can mention another "
         'electrical result, for example both reversal arrangements), withheld_unrequested_numbers with a '
         'null reference (product partition). not_selected means the model quoted nothing. The quote is '
         "never cut or rewritten; the family's instruction asks the model for narrow meaning spans, and a "
         'narrow span comes back where a broad one is withheld.\n'
         '(3) The parent chooses windows by position. The request carries return_context: for each context '
         'field, windows (a start and an end) inside the passage the model quoted; the text of exactly those '
         'windows comes back with its location. Code refuses a window outside its passage, one that cuts a '
         'UTF-8 character, one for a field with no quote, windows that overlap one another (concentration '
         'window), and a window over a number the reader selected (concentration window: '
         'context_overlaps_observation_token; summary precision: '
         'summary_precision_context_overlaps_numeric_operand; measurement comparison: any operand location, '
         'spreads, counts, coefficients and covariance documents included) or taken from the covariance '
         'document; the endpoint store refuses text from the covariance file and over the passage selected '
         'as the correction discussion. Every other passage the sheet rests on goes up as a place only '
         '(withheld_locations), so the receiver knows where the evidence lies without being handed it.\n'
         '(4) Mask in place with a closed grammar. The coupling store shows a passage with each selected '
         "numeral replaced by '[unrequested numerical operand]'; a passage that still holds a number it "
         'cannot classify is marked numerical_scope_unresolved and shown with each such number replaced. '
         'Exempt are the converted unit and a quoted condition that is only settings (a pH, a temperature, a '
         'concentration); the locants of one closed form of chemical name are protected. The curve view of '
         'rate observations shows a workbook label whole only if no unaccounted number is left after figure '
         "references, rate units and a few name forms are set aside; otherwise a fixed notice and the cell's "
         "location. The code's comments: the grammars are presentation grammars and do not identify "
         'arbitrary numbers; the redacted display is neither invented positions nor a rebuilt quotation; the '
         'saved sheet keeps every quotation whole. The cost: a legitimate identifier outside the grammar '
         'arrives with its digits hidden, never shown. The names written into these grammars (a mutation '
         'pattern, a few chemical name forms, one enzyme name) are those of the tables they were built for: '
         'code matching particular words does not decide in general what a number belongs to, so what to '
         "copy is the withholding by default; where a label's numbers must be told apart, that is done by "
         "measuring or by a model's reading.\n"
         '(5) References and places only, no quoted text (rate, amount, assay, optical, binding, ratio, '
         'printed-signal source, figure, gel): the receiver judges from typed fields and follows a reference '
         'to read the quote. The figure row has no field for a region or a pixel, the printed-signal row '
         "none for an image, the gel row gives each box as a region of the picture or 'unresolved'.\n"
         'Which to choose, from what each answers. (1) and (2) where a cell is made of a few printed numbers '
         'that sit near one another in prose and the receiver asks for one of them. (3) where the receiver '
         'needs source words for identity (organism, construct, condition) and only it knows which: it '
         'chooses by position, code refuses any window over a number. (4) where a passage must be shown '
         'though its numbers cannot all be located, as in tables and mixed statistics. (5) where typed '
         'fields are enough and the quote need only be findable.\n'
         'The saved parts stay with their maker. In the stores that keep their own custody for concentration '
         'windows, endpoint signals, summary precision and measurement comparison, receipt_bindings ties '
         'each sheet of the run to the Episode that made it and lists its saved artifacts, and '
         'authorize_source_access and authorize_record_access refuse any other Episode those artifacts and '
         'any record anchored in them; no file of the library calls these hooks. Elsewhere the saved payload '
         'is simply no field of a row. In most stores cell_record_refs lists, for a set of rows, the records '
         'they rest on (sheet, evidence source, witnesses, covariance source); when a parent admits rows, '
         'the automatic refresh run on receipt (sheet_updates.admitted) adds those records to what the '
         'receiving context holds as it refreshes the sheets that depend on them.\n'
         "Fixed numbers: none takes a decision of an Episode. A record's label is the whole quote in the "
         'base store, a preview of at most 120 characters in the binding-interaction store, of at most 512 '
         'in the kinetic, controlled-response and gel stores (the whole quote stays in the saved payload), '
         'and the gel and controlled-response stores keep a quote as an anchor only up to 16000 characters, '
         'beyond that by place alone; these bound a displayed record. Two meanings at most per row in the '
         'meaning view, four operands at most in an active-site row, two quantities in a partition row: each '
         'is the number of roles.',
 'shows': 'from function_library.literature.literature_figure_storage import figure_cells_schema\n'
          'from '
          'function_library.literature.evolutionary_history_evidence_literature_stoichiometric_balance_storage '
          'import stoichiometric_balance_cells_schema\n'
          "figure = figure_cells_schema()['items']['properties']\n"
          "print(figure['statistical_uncertainty'], figure['target_correspondence'])\n"
          "balance = stoichiometric_balance_cells_schema()['items']['properties']\n"
          "print(balance['annotation_credit'], balance['ratio_sd'])\n",
 'runs': 'python',
 'with': ('active_site_cells_schema',),
 'seen_in': (('literature/evolutionary_history_evidence_literature_active_site_storage.py',
              "_project_saved: exposed is the cell's own role; every other numeral's location withholds an "
              'overlapping quote (withheld_amount_operand); reading() returns a number only for the exposed '
              'role'),
             ('literature/experimental_activity_evidence_literature_active_site_storage.py',
              'the same projection; project_cells takes the permitted sheets'),
             ('literature/evolutionary_history_evidence_literature_amount_storage.py',
              'one record per quoted meaning, anchored for a numeral on the numeral alone; '
              'input_measurement_refs per cell; variance units written as closed codes; amount_cells_schema '
              'ends by giving every enum and constant an explicit type, because the return boundary requires '
              'one'),
             ('literature/experimental_activity_evidence_literature_amount_storage.py',
              'the same rows; custody in ledgers'),
             ('literature/evolutionary_history_evidence_literature_assay_storage.py',
              'records named by field and place; project_cells adds the measurements each cell was computed '
              'from'),
             ('literature/experimental_activity_evidence_literature_assay_storage.py',
              'the same rows for permitted sheets'),
             ('literature/evolutionary_history_evidence_literature_binding_storage.py',
              'binding_cells_schema: the two bounds typed null, formula codes with FORMULA_MEANINGS; five '
              'label records named by source, role and label'),
             ('literature/experimental_activity_evidence_literature_binding_storage.py',
              'the same form; receive_cells checks rows against the sheets the rows name, the parent having '
              're-projected them'),
             ('literature/evolutionary_history_evidence_literature_binding_interaction_storage.py',
              "binding_interaction_cells_schema: a role's values part requested only on its own parameter "
              'row; an empty cell keeps two reasons apart (unavailable_reason, why the cell is empty; '
              "calculation_unavailable_reason, the calculator's own); records of every witness with a "
              '120-character preview label, an image witness never given a text anchor (its place in the '
              "picture stays in the sheet's bindings)"),
             ('literature/experimental_activity_evidence_literature_binding_interaction_storage.py',
              'the same rows'),
             ('literature/evolutionary_history_evidence_literature_calibration_recovery_storage.py',
              "calibration_recovery_cells_schema: the sheet's control kind, section and quoted meanings "
              'repeated on every row'),
             ('literature/experimental_activity_evidence_literature_calibration_recovery_storage.py',
              'the same row; the measurement-validation store reads one recovery cell through fact_cells'),
             ('literature/evolutionary_history_evidence_literature_channel_storage.py',
              "_project_saved: a reading only on the quantity's own cell; withheld_electrical_operand also "
              'for any number printed with an electrical unit; channel_cells_schema with its constant list '
              'of limits'),
             ('literature/experimental_activity_evidence_literature_channel_storage.py',
              'the same projection and form; the grader imports the form from here'),
             ('literature/evolutionary_history_evidence_literature_completion_time_storage.py',
              'withheld_time_operand: a meaning over the time not asked for comes back without its witness'),
             ('literature/experimental_activity_evidence_literature_completion_time_storage.py',
              'the same rows'),
             ('literature/evolutionary_history_evidence_literature_concentration_window_storage.py',
              'return_context windows, refused over an observation token or in the covariance document; rows '
              'built once at populate and saved'),
             ('literature/experimental_activity_evidence_literature_concentration_window_storage.py',
              'the same rows; receipt_bindings and the two authorize hooks keep the saved parts private to '
              'the maker'),
             ('literature/evolutionary_history_evidence_literature_controlled_response_storage.py',
              'six views and keyed rows; unusable alternatives returned as unavailable; a native_raw row '
              'carries the reading itself beside its cell, so a reading whose unit is unknown is still '
              'handed over as read; each row keeps the location of every numeral the sheet used; labels cut '
              'at 512 and anchors at 16000'),
             ('literature/experimental_activity_evidence_literature_controlled_response_storage.py',
              'the same rows; validate_fact_values also requires a cell to be among the views and keys the '
              'assignment asked'),
             ('literature/evolutionary_history_evidence_literature_endpoint_signal_storage.py',
              '_context_projection: windows inside the quote, none over the correction discussion or from '
              'the covariance file; the row carries its dependency statements as constants'),
             ('literature/experimental_activity_evidence_literature_endpoint_signal_storage.py',
              'the same rows; privacy hooks'),
             ('literature/evolutionary_history_evidence_literature_kinetic_storage.py',
              "uncertainty_values delivered only on the parameter's own row; model cells named "
              'unimplemented; 512-character labels'),
             ('literature/experimental_activity_evidence_literature_kinetic_storage.py', 'the same rows'),
             ('literature/evolutionary_history_evidence_literature_kinetic_summary_precision_storage.py',
              'a row cites only the route that supplied the count; windows refused over a numeric operand'),
             ('literature/experimental_activity_evidence_literature_kinetic_summary_precision_storage.py',
              'the same rows; privacy hooks'),
             ('literature/evolutionary_history_evidence_literature_measurement_comparison_storage.py',
              'the per-component table of roles, relationships, premises and covariance a row may carry; '
              'windows refused over any operand location'),
             ('literature/experimental_activity_evidence_literature_measurement_comparison_storage.py',
              'the same rows; privacy hooks'),
             ('literature/evolutionary_history_evidence_literature_optical_storage.py',
              'records for every passage, owner and reuse alias; a row says what the rate is conditional on '
              "and carries the covariance's status, never its entries"),
             ('literature/experimental_activity_evidence_literature_optical_storage.py', 'the same form'),
             ('literature/evolutionary_history_evidence_literature_parent_depletion_storage.py',
              'parent_depletion_cells_schema: what the workbook does not establish written as constants'),
             ('literature/experimental_activity_evidence_literature_parent_depletion_storage.py',
              'the same form'),
             ('literature/evolutionary_history_evidence_literature_product_coupling_storage.py',
              '_meaning: masking in place with a closed grammar; product_coupling_cells_schema: account and '
              'covariance only on the cells that use them'),
             ('literature/experimental_activity_evidence_literature_product_coupling_storage.py',
              'the same display; the compiled assay takes two of its rows as operands'),
             ('literature/evolutionary_history_evidence_literature_product_partition_storage.py',
              'withheld_unrequested_numbers: a passage over an unrequested fraction dropped whole; no '
              'components named, none returned'),
             ('literature/experimental_activity_evidence_literature_product_partition_storage.py',
              'the same withholding'),
             ('literature/evolutionary_history_evidence_literature_rate_meaning_delivery.py',
              'the endpoint, normalization and unit added to a row as quoted places, at most one per arm the '
              'cell rests on'),
             ('literature/experimental_activity_evidence_literature_rate_meaning_delivery.py',
              'the same view'),
             ('literature/evolutionary_history_evidence_literature_rate_observation_storage.py',
              "a row of labelled groups with their counts and entries, never the group's other cells; "
              '_grid_scoped_label hides a label that holds an unaccounted number'),
             ('literature/experimental_activity_evidence_literature_rate_observation_storage.py',
              'the same rows and labels'),
             ('literature/evolutionary_history_evidence_literature_rate_replicate_storage.py',
              'a group asked for and absent comes back as an empty cell and not_observed, not as measured'),
             ('literature/experimental_activity_evidence_literature_rate_replicate_storage.py',
              'the same rows; three of its cells are taken by the compiled assay as operands'),
             ('literature/evolutionary_history_evidence_literature_rate_storage.py',
              'rate_cells_schema and rate_source_cells_schema: the plainest closed row; '
              'validate_returned_values and validate_fact_values project again and compare'),
             ('literature/experimental_activity_evidence_literature_rate_storage.py',
              'the same forms; receive_cells and received_cells keep exactly the admitted rows'),
             ('literature/evolutionary_history_evidence_literature_ratio_source_storage.py',
              'records named by source, role and the stated meaning, made only for a known meaning with an '
              'authenticated witness; the row carries no image and uncertainty fixed as unknown'),
             ('literature/experimental_activity_evidence_literature_ratio_source_storage.py',
              'the same rows'),
             ('literature/evolutionary_history_evidence_literature_ratio_storage.py',
              'ratio_cells_schema: candidate values and whether the readings are complete; three label '
              'records named by source, role and label'),
             ('literature/experimental_activity_evidence_literature_ratio_storage.py', 'the same rows'),
             ('literature/evolutionary_history_evidence_literature_stoichiometric_balance_storage.py',
              'stoichiometric_balance_cells_schema: every uncertainty, attribution and credit typed null; '
              'the row repeats what its number rests on'),
             ('literature/experimental_activity_evidence_literature_stoichiometric_balance_storage.py',
              'the same form'),
             ('literature/literature_figure_storage.py',
              'figure_cells_schema: six single-valued fields, a formula code, no pixel field; ten quoted '
              'names saved as records named by quote and place'),
             ('literature/literature_gel_storage.py',
              'cells asked for by name, view and exact key; each meaning a record named by its key and '
              'witnesses'),
             ('literature/literature_perturbation_storage.py',
              'perturbation_cells_schema: the design on every row and single-value labels of what it is not'),
             ('literature/literature_perturbation_summary_storage.py',
              'a premise allowed only for the roles the component used; a covariance interpretation only on '
              'cells using the pair'),
             ('literature/evolutionary_history_evidence_literature_assay_grading_inputs.py',
              "SOURCE_SCHEMAS imports each family's row form; EFFECT_ROUTES lists which components may stand "
              'as a measured effect'),
             ('literature/evolutionary_history_evidence_literature_measurement_validation_inputs.py',
              'recovery_pair_reasons: two rows combined only if they carry one sheet and one meaning'),
             ('forms/evolutionary_history_evidence_communication.py',
              "a report field bound to a family's namespace must carry exactly that family's row form")),
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_rate_storage/LiteratureRateRepository/the_store_of_a_family_saves_once_reads_back_without_recomputing_and_hands_up_only_what_was_asked.py',
               'the store these rows come out of: one call saves a sheet once, reading it back recomputes '
               'nothing, and only the cells a parent asked for go up'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_storage/LiteratureRateRepository/a_saved_sheet_is_taken_again_on_a_replay_and_on_a_read_by_checks_each_family_chose_how_deep_to_make.py',
               'a row must equal what the saved sheet gives; how a saved sheet is trusted again'),
              ('literature/lessons/literature_perturbation_summary_storage/perturbation_summary_cells_schema/a_closed_return_form_grows_beside_the_old_one_so_that_saved_sheets_keep_their_meaning.py',
               "how a row's closed form is widened or given a new view once sheets have been saved under it"),
              ('literature/lessons/evolutionary_history_evidence_literature_compiled_assay_calculations/common_assessment_sheet_schema/numbers_nobody_asked_for_are_masked_in_the_context_a_sheet_hands_up_and_the_sources_stay_with_the_host.py',
               'the same masking in place done again by the sheet of a two-arm comparison, which also keeps '
               'its sources and withheld places in a separate custody section'),
              ('literature/lessons/evolutionary_history_evidence_literature_assay_grading_inputs/read_assay_grading_inputs/a_held_cell_or_printed_number_enters_the_common_sheet_as_one_operand_routed_by_its_quantity_keeping_its_limits_origin_and_measurements.py',
               'the receiving side: a grader checks a received row against the form registered for its '
               'namespace'),
              ('literature/lessons/experimental_activity_evidence_literature_product_coupling_storage/product_coupling_cells_schema/the_two_native_rate_rows_enter_a_later_contrast_as_operands_by_their_measurement_keys_and_keep_their_own_reasons.py',
               'a row taken by a later step that did not make it, through its typed fields and measurement '
               'key'))}
