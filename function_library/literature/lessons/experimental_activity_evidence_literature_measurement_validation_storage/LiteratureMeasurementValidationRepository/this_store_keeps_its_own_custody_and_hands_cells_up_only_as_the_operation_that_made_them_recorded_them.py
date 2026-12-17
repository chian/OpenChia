LESSON = {'topic': 'The store of a measurement-validation sheet that keeps the custody itself: the call is signed '
          'with the run, the Episode and the records the Episode had received, a repeated key returns the '
          'saved outcome, a sheet is read back only as the recorded outcome of its operation, and cells are '
          'handed on only to an Episode that was given them',
 'use_when': "building the store of a calculated sheet that stands on passages and on another family's "
             'cells, where the store itself keeps which Episode made which sheet and which cells another '
             'Episode was admitted to see, and refuses a call from another run, a repeated key for different '
             'work, a source or a sheet nobody was given, and a returned cell nobody admitted',
 'files': ('task.py', 'messages/final_to_parent.py'),
 'says': 'What the sheet holds, how it is made and how reading it back checks its bindings without rereading '
         "a source or redoing arithmetic are taught with the other kind of evidence's copy of this store "
         '(the sheet, its rows and its read-back are the same code there); what the reader and the '
         'calculator do is taught with them. What is particular to this copy is custody: it keeps its own '
         'record of who did what and who was given what, and checks every call and every read against it.\n'
         'Two ledger tables are declared for this family, operations (the key, the signature of the work and '
         'its outcome) and received (one row per delivery of cells to an Episode). They are looked up by run '
         'and Episode. The work of a call is signed with the whole request: run, Episode, operation key, '
         "scope, the arguments, the components the Episode's assignment asked for, the role, the assignment, "
         'and the list of records the Episode had received. A context of another run, or an empty key, is '
         'refused first. The same key with the same signature returns the saved outcome, after the saved '
         'sheet is read back and checked once more, and reads no source and calculates nothing; the same key '
         'with a signature that differs in anything (the received list included) is refused as '
         'operation_key_reused_for_different_work. The operation reference of the outcome is made from run, '
         'Episode and key, and the outcome names the sheet as changed only when its source record did not '
         'already exist.\n'
         'What the Episode had is what it may use. The source the reader opens must be among the records the '
         "Episode received and inside its scope, and each recovery operand is asked of the recovery family's "
         'store for this run, so it is handed over only if the Episode was given that sheet. Reading the '
         'saved sheet back checks the same against the received list kept in its saved request: each quoted '
         "source and each operand's sheet must be a record the Episode received, so a sheet made from "
         'something its Episode was never given does not read back. A sheet is read back only as the '
         'recorded outcome of its operation: the saved request must name this run and carry an Episode, a '
         'key and a role; the operation of that Episode under that key must exist with the same signature '
         '(literature_sheet_not_selected_output otherwise); and the outcome stored with the operation must '
         'equal, as canonical data, what is projected now from the saved sheet (completed, this sheet as its '
         'one record, no feedback, the same cells, the operation reference made from run, Episode and key; '
         'measurement_validation_saved_outcome_mismatch otherwise). So the cells once handed up cannot '
         'differ from the sheet, and a sheet cannot stand without the operation that made it.\n'
         "Handing cells on follows from the record. A parent's admission of cells is the received ledger: "
         'receive_cells keeps exactly the admitted rows, in one transaction, and does nothing for an empty '
         'list; received_cells reads them back and checks each against the sheet it came from, and refuses '
         'two different rows with the same identity (measurement_validation_received_identity_conflict). The '
         'identity of a row is the sheet, the measurement key and the component, and not the sheet and the '
         'component as in the plain rate store, because one sheet holds many precision and '
         'control-separation statistics and every instance of a component is its own row. fact_cells refuses '
         "a context of another run, a sheet outside the Episode's scope and a sheet it was not given "
         '(literature_sheet_not_received); it projects the cells of the sheets the Episode made itself, for '
         'the components those sheets requested, and for a sheet some other Episode made only the cells it '
         'was admitted, passing over a component it was not admitted without a refusal. project_cells and '
         'validate_returned_values take the list of permitted sheets and refuse one not on it; a returned '
         'row must equal the row projected from the saved sheet. selected_sheet_refs lists the sheets this '
         'Episode made, each read back, so one that fails read-back is an error and not a result; '
         'owned_sheet_refs keeps those it still holds as received; available_sheet_refs adds the sheets of '
         'the cells it was handed that are also among the records it received; has_work is whether any is '
         'available. cell_record_refs, which names the references behind a returned row, is borrowed from '
         'the ion-discrimination store.\n'
         'The other design: the other copy of this store has none of these ledgers, no run or Episode in its '
         "request and no replay of a key, because the receipt and custody of what is passed are the system's "
         "own part and not part of an Episode's definition. This copy keeps that custody itself, in its own "
         "ledgers; it is the copy the registry of the families pairs with the family's instruction. Read the "
         'two together.\n'
         'Fixed numbers: none. The names of the two ledgers and their columns are declarations, and no '
         'decision of an Episode turns on them.',
 'shows': 'from '
          'function_library.literature.experimental_activity_evidence_literature_measurement_validation_storage '
          'import LiteratureMeasurementValidationRepository as Store\n'
          'print(Store.operations.name, Store.operations.columns)\n'
          'print(Store.received.name, Store.received.columns)\n'
          "print(Store._components(['reported_cv', 'control_band_ratio']))\n"
          'try:\n'
          "    Store._components(['reported_cv', 'reported_cv'])\n"
          'except Exception as error:\n'
          '    print(error)',
 'runs': 'python',
 'seen_in': (('literature/experimental_activity_evidence_literature_rate_storage.py',
              'the base this store specialises: operations_ledger and received_ledger, _operation, '
              '_save_operation, _native_source (a source must be among the records the Episode received), '
              '_sheet_owner, receive_cells; this store overrides fact_cells, received_cells and the listing '
              'of sheets for rows keyed by measurement'),
             ('literature/evolutionary_history_evidence_literature_measurement_validation_storage.py',
              'the same store with no ledgers: no run check, no replay of a key, no operation row to match '
              'on read, no received list in the request, no received_cells, and the sheets held by its store '
              "as the Episode's own"),
             ('literature/experimental_activity_evidence_literature_calibration_recovery_storage.py',
              'the recovery store that read_component builds for the same run and asks, by fact_cells, for '
              'the one recovery cell selected; the same custody, so an operand is handed over only if the '
              'Episode was given its sheet'),
             ('literature/experimental_activity_evidence_literature_ion_discrimination_storage.py',
              'cell_record_refs, borrowed here; owned_sheet_refs and available_sheet_refs are built the same '
              'way there'),
             ('literature/experimental_activity_evidence_literature_measurement_validation_inputs.py',
              'read_measurement_validation_inputs: the reader populate calls with the two callbacks that '
              "authorize a source and an operand; the code is the same as the other copy's"),
             ('literature/experimental_activity_evidence_literature_measurement_validation_calculations.py',
              'populate_measurement_validation: the calculator whose sheet is saved here; the code is the '
              "same as the other copy's"),
             ('literature/literature_task_families.py',
              'the registry pairs this store, the assignment field '
              "requested_measurement_validation_components and the family's instruction, shown when its "
              'reader is offered')),
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_rate_storage/LiteratureRateRepository/the_store_of_a_family_saves_once_reads_back_without_recomputing_and_hands_up_only_what_was_asked.py',
               'the whole store pattern, with its two ledgers, its replay of a key and its handing up of '
               'only the cells asked for, that this store specialises'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_storage/LiteratureRateRepository/the_same_store_with_custody_left_to_a_scoped_store.py',
               'the same store when the system gives each Episode a store of its own records, so that no '
               'ledgers are kept, and why custody is left to the system and not to the store'),
              ('literature/lessons/evolutionary_history_evidence_literature_measurement_validation_storage/measurement_validation_cells_schema/the_quotes_handed_up_hide_the_selected_numerals_and_a_mixed_quotation_is_marked_unresolved_not_guessed.py',
               "what the rows this store hands up show of the source's words, with the selected numerals "
               'hidden and a mixed quotation marked unresolved'),
              ('literature/lessons/evolutionary_history_evidence_literature_compiled_assay_storage/LiteratureCompiledAssayRepository/an_operand_from_another_familys_sheet_is_named_by_sheet_and_component_kept_as_received_and_known_by_where_it_was_read.py',
               "how an operand taken from another family's saved sheet, here the recovery pair, is named by "
               'sheet and component, kept with the sheet and checked again on every read'))}
