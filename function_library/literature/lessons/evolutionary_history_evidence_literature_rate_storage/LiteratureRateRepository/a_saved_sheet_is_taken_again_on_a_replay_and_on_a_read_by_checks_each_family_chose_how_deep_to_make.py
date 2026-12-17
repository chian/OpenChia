LESSON = {'topic': 'A saved sheet is the numeric result; it is taken again on a replay of the same call and on every '
          'read, and each family chose what makes two calls the same work and how much of the sheet a read '
          'derives again: parts checked against parts, a chain of digests, a seal in the operation row, or '
          'the calculator run again',
 'use_when': 'trusting a stored calculated result later (when a call is repeated, when it is read back, '
             'forwarded or graded) without opening the documents again; deciding what makes a repeated call '
             'the same work, and how much a read of a saved result should check or recompute',
 'files': ('task.py', 'messages/read_from_child.py', 'messages/final_to_parent.py'),
 'says': 'Point. Once a store has saved a sheet, that sheet is the result: no source is opened again for it '
         'and no number is read again. It is taken again at two moments. A replay: the same Episode makes '
         'the same call again, and gets the saved outcome rather than a second sheet. A read: anything that '
         'lists, projects, forwards or grades the sheet reads it first, and the read refuses a sheet that is '
         'no longer what it was saved as. The two copies of each store share this; what differs between '
         'families is what counts as the same work and how deep the read goes.\n'
         'What makes a call the same work. Where the store keeps its own custody, an operation is found by '
         'run, Episode and key, and its signature is a canonical form of what the work was; the same key '
         'with the same signature returns the saved outcome, the same key with another is refused '
         "(operation_key_reused_for_different_work). What goes into the signature decides what 'the same' "
         'means: the arguments with the scope (the base store, figure, binding, corrected rate, ratio); with '
         'the run, the Episode and the key as well (active site, completion time, kinetic, balance, parent '
         'depletion, replicate rates, labelled rows, binding interaction; the amount store adds the run and '
         'the Episode but not the key); with the components the assignment asked for (calibration recovery, '
         'channel, kinetic, optical, product partition, replicate rates, labelled rows); with the role, the '
         'whole assignment and the records the Episode had received (concentration window, endpoint signal, '
         'summary precision, measurement comparison, product coupling, the curve view), so the same '
         'arguments made after the Episode received more or fewer sources are other work and the key cannot '
         'be reused; with the descriptor of the implementation and the kind of evidence (gel, controlled '
         'response; the printed-signal source store signs the kind of evidence), so a request under another '
         "form is other work. A replay is not a blind copy, except on the base store's table route, which "
         'checks its one source and then returns the saved outcome without reading the sheet. Every other '
         'custody store reads the saved sheet back before returning it, and checks that the sources it rests '
         'on are still received by this Episode and in its scope: most after finding the operation, the gel, '
         'controlled-response and printed-signal source stores and the labelled rows before looking it up; '
         'where the signature holds the records the Episode had received (summary precision, product '
         'coupling, the curve view), a replay matches only while the Episode holds exactly those records. So '
         'a store refuses rather than return a sheet whose evidence the Episode can no longer reach. The '
         'operation row is written in the same transaction as the sheet (last in the binding-interaction '
         'store, after the saved check in the printed-signal source store), so a row exists only for a sheet '
         'that was saved. Where custody is left to the store the Episode is given, nothing compares a key '
         "used again; but the request, key included, is part of the content the sheet's record is named by, "
         'so the same call names the same sheet and reports no changed record, a different key gives another '
         'sheet, and nothing refuses a key reused for other work.\n'
         'How deep a read goes. The base read, which the assay, binding and ratio stores of both copies '
         "inherit, checks only that the record is this provider's tool-made sheet with a request, of a "
         "readable version, that its parents and the request's source are the payload's (and, in the custody "
         'copy, that it is the saved outcome of an operation of this run); it does not hash the artifacts. '
         "Most other families' reads also check that the record is named by its own content, that the saved "
         "artifacts are the bytes their hashes name, that the saved selection is the request's arguments, "
         'and that the sources and their ancestors are the ones the store holds. Beyond that, four depths. '
         "None of them shows that the Episode's readings are right: in the figure store's words, custody "
         'validates retained source records and does not establish the truth of supplied experimental '
         'interpretations.\n'
         '(a) Parts checked against parts and against stored records, nothing recalculated (most families). '
         "The saved extraction passes the reader's own validators; each quoted witness lies in a source the "
         'sheet names and in the artifact the store holds for it; each binding record is exactly the record '
         'its quote makes; each cell is empty exactly when its status says so and has a reason exactly then. '
         "Particulars: the channel store derives again each number's raw token, byte span and measurement "
         'key from the saved location; the replicate store checks the retained table by its hash and by '
         'counts of rows, units and representations, and compares no cell value with the rows; the '
         'parent-depletion and balance stores rebuild the rows from the saved payload and check them against '
         'the form, never opening the workbook; the figure store checks the bar sheet part against part and '
         'never opens the picture or digitizes again; the summary-precision store checks that each returned '
         "window's text is the saved quote's bytes at that place.\n"
         '(b) A chain of digests. The concentration-window store saves the extraction, the inputs, the sheet '
         'and the rows to hand up as four artifacts; the inputs name the digests of the selection and the '
         'extraction, the sheet names the digests of all three, and the rows must copy the sheet. Reading '
         "back checks the chain and that each part equals its copy in the next; it opens no source's bytes "
         "and calculates nothing. The module's docstring: only population reads, interprets and calculates "
         'sources; cold reconstruction checks the original receipts and copies their frozen rows without '
         'numerical work.\n'
         '(c) A seal in the operation row. The gel store saves the hash of the whole payload in the outcome '
         'of the operation row; read hashes the payload again, compares, rebuilds the rows and requires them '
         'to equal the rows that call handed up, so a parent cannot be given a cell the original call did '
         "not make; it never decodes the picture. The gel reader's own check of a saved reading says in its "
         'docstring that, without a host comparing the digest of the original record, it shows consistency '
         "and not custody of the pixels; the seal is that comparison. The sheet's reference exists only "
         'after the payload is saved, and the payload holds the roster of keys, so the roster is taken from '
         'rows built with a stand-in reference and the rows are built again with the real one.\n'
         '(d) Part of the arithmetic done again. The completion-time and product-partition stores run their '
         'calculator again on the saved extraction and refuse the sheet unless the result equals the saved '
         "sheet exactly; the code's comments: deterministic algebra on committed operands is permitted, and "
         'no source bytes are read, so the sheet cannot drift from its operands. The rate store, for a sheet '
         'saved with the interval arithmetic, derives the whole trace again and the cells it decides, and '
         'leaves the standard errors and the log ratio as saved.\n'
         'Where the store keeps custody, a read also ties the sheet to its operation: the request names this '
         'run, the operation row of its Episode and key holds the same signature, and the saved outcome '
         'equals what the sheet projects now, so cells once handed up cannot differ from the sheet and a '
         'sheet cannot stand without the operation that made it (the experimental-activity '
         'controlled-response store compares those cells exactly, where its other copy compares only the '
         'list of component keys). received_cells checks each saved delivery against its saved sheet again '
         'whenever it is read.\n'
         'Failing loudly. A difference raises one named code (literature_native_rate_saved_domain_mismatch, '
         'concentration_window_saved_binding_mismatch, parent_depletion_saved_*); a malformed saved record '
         "that would raise a KeyError or TypeError is turned into the store's one named mismatch (kinetic, "
         'figure, concentration window, measurement comparison). Several stores read every sheet before '
         'naming it among the sheets an Episode holds (channel, concentration window, endpoint signal, '
         'product coupling, parent depletion, balance), so a sheet that no longer reads makes that question '
         'fail instead of being left out.\n'
         "What saving also does. Every family store's populate is wrapped at class creation by the automatic "
         'refresh of the sheets calculated from an older version (sheet_updates.publication), but the '
         'wrapper acts only for stores whose provider its policy knows (_supported); the binding, '
         'endpoint-signal, figure, ratio, printed-signal source and perturbation stores pass through it '
         'unchanged, so saving one of their sheets refreshes nothing above it. The receive_cells of the gel '
         'store and of the experimental-activity controlled-response store do not run the refresh that the '
         'base receive_cells runs.\n'
         "Which depth to choose. (a) when a sheet's parts can be checked against one another and against "
         'stored records and the arithmetic is to be taken as made. (b) or (c) when the reader must know '
         'nothing changed since the call and the rows handed up must be exactly the rows of that call. (d) '
         'when the calculator is a pure function of what was saved and runs cheaply and exactly. The '
         'saved-sheet checks of the measurement families (the validation lessons under leads_to) are the '
         'same choice made for one sheet.\n'
         'Fixed numbers: none. The stand-in reference is a placeholder of the right shape.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_rate_storage.py',
              'read and _validate_native_saved: an exact old payload read as saved; only the interval trace '
              'and the binding records derived again'),
             ('literature/experimental_activity_evidence_literature_rate_storage.py',
              '_operation, _save_operation and read: the operation row and its outcome; received_cells '
              're-checks every saved delivery; __init_subclass__ wraps populate with publication'),
             ('literature/experimental_activity_evidence_literature_sheet_updates.py',
              '_supported: the refresh acts only for the providers its policy knows'),
             ('literature/evolutionary_history_evidence_literature_completion_time_storage.py',
              'read runs populate_completion_time_components again on the saved extraction'),
             ('literature/experimental_activity_evidence_literature_completion_time_storage.py',
              "the same recalculation, and the outcome's cells compared with the saved projection"),
             ('literature/evolutionary_history_evidence_literature_product_partition_storage.py',
              'read runs populate_product_partition_components again'),
             ('literature/experimental_activity_evidence_literature_product_partition_storage.py',
              'the same, and the saved outcome compared with the components requested then'),
             ('literature/evolutionary_history_evidence_literature_concentration_window_storage.py',
              'the chain of digests across the four saved parts; no arithmetic on read'),
             ('literature/experimental_activity_evidence_literature_concentration_window_storage.py',
              'the signature holds role, assignment and the received records'),
             ('literature/literature_gel_storage.py',
              'the payload hash in the operation row; rows rebuilt and compared; the two-pass roster; '
              'sources authorized before the replay'),
             ('literature/literature_figure_storage.py',
              '_validate_saved: part against part, picture never reopened; KeyError and the like become one '
              'named mismatch; populate requires the sources the reader touched to be exactly those the '
              'request names directly, and has no evidence profile and no check that a picture is the '
              "Episode's own view, which the gel and printed-signal source stores have"),
             ('literature/evolutionary_history_evidence_literature_rate_replicate_storage.py',
              "_validate_saved_bindings: the retained table's hash and the counts, no value recomputed"),
             ('literature/experimental_activity_evidence_literature_rate_replicate_storage.py',
              'the same, with the outcome in the ledger compared'),
             ('literature/evolutionary_history_evidence_literature_channel_storage.py',
              "_validate_bindings: each number's token, span and key derived again from its location"),
             ('literature/experimental_activity_evidence_literature_channel_storage.py',
              'the signature holds the components asked for'),
             ('literature/evolutionary_history_evidence_literature_parent_depletion_storage.py',
              'rows rebuilt from the payload, workbook never opened'),
             ('literature/experimental_activity_evidence_literature_parent_depletion_storage.py',
              "parent_depletion_saved_* codes; the rows must equal the outcome's cells"),
             ('literature/evolutionary_history_evidence_literature_stoichiometric_balance_storage.py',
              'a repeated call recognised by what it makes: the same key and work name the same sheet'),
             ('literature/experimental_activity_evidence_literature_stoichiometric_balance_storage.py',
              'the replay by ledger and the read agreed with the ledger row'),
             ('literature/evolutionary_history_evidence_literature_kinetic_summary_precision_storage.py',
              "read checks each window's text against the saved quote's bytes"),
             ('literature/experimental_activity_evidence_literature_kinetic_summary_precision_storage.py',
              'the signature holds the received records'),
             ('literature/evolutionary_history_evidence_literature_measurement_comparison_storage.py',
              'every row checked to be what the table, the sheet and the windows would produce now'),
             ('literature/experimental_activity_evidence_literature_measurement_comparison_storage.py',
              'the signature holds the received records; a source record whose id is not its content is '
              'refused'),
             ('literature/evolutionary_history_evidence_literature_endpoint_signal_storage.py',
              "read requires the saved forms to nest and each row's windows to be slices of the saved "
              'quotes'),
             ('literature/experimental_activity_evidence_literature_endpoint_signal_storage.py',
              'the signature holds the received records; a sheet without its operation row is refused'),
             ('literature/evolutionary_history_evidence_literature_product_coupling_storage.py',
              "read derives each number's selector, token, positions and keys again; does no arithmetic"),
             ('literature/experimental_activity_evidence_literature_product_coupling_storage.py',
              'the signature holds the role, assignment and received sources'),
             ('literature/evolutionary_history_evidence_literature_controlled_response_storage.py',
              'read compares the keys of the rebuilt rows with the roster of keys saved in the payload'),
             ('literature/experimental_activity_evidence_literature_controlled_response_storage.py',
              'read compares the cells themselves; the signature holds the descriptor; receive_cells runs no '
              'refresh'),
             ('literature/evolutionary_history_evidence_literature_ratio_source_storage.py',
              'read rebuilds the context from the saved request and authorizes the same roster again'),
             ('literature/experimental_activity_evidence_literature_ratio_source_storage.py',
              'sources and views authorized before the replay; the operation row saved after the saved '
              'check'),
             ('literature/evolutionary_history_evidence_literature_binding_interaction_storage.py',
              'read checks the whole saved sheet and every published record without reading a source'),
             ('literature/experimental_activity_evidence_literature_binding_interaction_storage.py',
              "the signature is the request without the tool's name; the operation row written last"),
             ('literature/evolutionary_history_evidence_literature_kinetic_storage.py',
              "_read: the saved cells must equal the saved calculation's; mismatches become "
              'literature_kinetic_saved_mismatch'),
             ('literature/experimental_activity_evidence_literature_kinetic_storage.py',
              'the ledger checks added to _read'),
             ('literature/evolutionary_history_evidence_literature_calibration_recovery_storage.py',
              '_validate_saved_bindings: every quote, reading, number and unit derived from the selection '
              'and the sources'),
             ('literature/experimental_activity_evidence_literature_calibration_recovery_storage.py',
              'the saved outcome must equal what is projected now'),
             ('literature/evolutionary_history_evidence_literature_active_site_storage.py',
              'read checks every measurement key from the saved locations, the fixed list of limits, a null '
              'annotation credit and preparation count and rate_factor_applied false, and runs neither the '
              'calculator nor the unit table'),
             ('literature/experimental_activity_evidence_literature_active_site_storage.py',
              'the replay re-reads the sheet and re-checks its sources'),
             ('literature/evolutionary_history_evidence_literature_amount_storage.py',
              'read never recalculates; binding records derived again from their quotes'),
             ('literature/experimental_activity_evidence_literature_amount_storage.py',
              'the same, against the ledger'),
             ('literature/evolutionary_history_evidence_literature_assay_storage.py',
              'inherits the base read'),
             ('literature/experimental_activity_evidence_literature_assay_storage.py',
              'inherits the base read; a replay returns the saved sheet only while the Episode still holds '
              'its sources'),
             ('literature/evolutionary_history_evidence_literature_binding_storage.py',
              'inherits the base read'),
             ('literature/experimental_activity_evidence_literature_binding_storage.py',
              'inherits the base read; the replay re-checks every parent source of the saved sheet'),
             ('literature/evolutionary_history_evidence_literature_optical_storage.py',
              'read checks the saved calculation against the saved inputs; does not calculate the rate '
              "again, though the validation of the extraction works each operand's value out again from its "
              'saved numeral and unit'),
             ('literature/experimental_activity_evidence_literature_optical_storage.py',
              'read bound to the ledger; the signature holds the components'),
             ('literature/evolutionary_history_evidence_literature_rate_observation_storage.py',
              "entries' identities derived again; the numbers taken as saved by the artifact's hash"),
             ('literature/experimental_activity_evidence_literature_rate_observation_storage.py',
              "the curve view's request holds the received records and read requires every direct input "
              'among them'),
             ('literature/evolutionary_history_evidence_literature_ratio_storage.py',
              'inherits the base read'),
             ('literature/experimental_activity_evidence_literature_ratio_storage.py',
              'inherits the base read; its provider is not one the refresh knows: saving a sheet refreshes '
              'nothing'),
             ('literature/literature_perturbation_storage.py',
              'read checks the sheet against its request and input source'),
             ('literature/literature_perturbation_summary_storage.py',
              "the view's read checks the artifact's hash and the covariance meanings"),
             ('literature/evolutionary_history_evidence_literature_rate_meaning_delivery.py',
              "reads each sheet once through the store's read before copying meanings out"),
             ('literature/experimental_activity_evidence_literature_rate_meaning_delivery.py', 'the same')),
 'leads_to': [('literature/lessons/experimental_activity_evidence_literature_rate_storage/LiteratureRateRepository/the_store_of_a_family_saves_once_reads_back_without_recomputing_and_hands_up_only_what_was_asked.py',
               'The store of a family whose replay and read this lesson compares across families: what '
               'populate saves, what read checks and what is handed up.'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_storage/LiteratureRateRepository/the_same_store_with_custody_left_to_a_scoped_store.py',
               'Why the copies that leave custody to the store the Episode is given keep no ledger, so '
               'nothing there returns a saved outcome or refuses a reused key.'),
              ('literature/lessons/experimental_activity_evidence_literature_kinetic_validation/validate_saved_kinetic/how_far_the_check_of_a_saved_sheet_derives_again_associations_only_or_every_value_rebuilt_from_saved_text.py',
               "How far each family's check of a saved sheet derives its values again, and which edits each "
               'depth can catch.'),
              ('literature/lessons/evolutionary_history_evidence_literature_concentration_window_inputs/validate_concentration_window_extraction/each_stage_of_a_reading_has_a_closed_form_and_is_accepted_only_if_it_is_what_the_stage_before_gives_again.py',
               'The same choice made for the stages of one reading: each saved stage (request, extraction, '
               'calculator inputs, sheet) derived again from the stage before and required to equal it, and '
               'how far four families take that.'),
              ('literature/lessons/experimental_activity_evidence_literature_rate_domains/native_domain_trace/a_printed_limit_stays_a_limit_through_the_arithmetic.py',
               "The interval arithmetic that the rate store's read derives again for a sheet saved with it."),
              ('literature/lessons/experimental_activity_evidence_literature_sheet_updates/publication/saving_a_sheet_refreshes_what_was_calculated_from_it_by_code.py',
               'The refresh that saving runs, for the stores whose provider its policy knows.'),
              ('literature/lessons/literature_perturbation_summary_storage/perturbation_summary_cells_schema/a_closed_return_form_grows_beside_the_old_one_so_that_saved_sheets_keep_their_meaning.py',
               'The saved forms some reads compare, and how a form changes without breaking the sheets saved '
               'under it.')]}
