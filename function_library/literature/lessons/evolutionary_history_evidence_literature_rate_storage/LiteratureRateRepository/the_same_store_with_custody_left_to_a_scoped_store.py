LESSON = {'topic': 'The same store of a family with custody left to the store the Episode is given: no run or Episode '
          'ids, no ledgers of operations or receipts, and what the Episode holds is what its store holds',
 'use_when': 'building the store of calculated results when the system that runs the Episodes already gives '
             'each one a store holding only its own records and the records it received, so the store need '
             'not track receipt or replay itself',
 'files': ('task.py',),
 'says': 'This LiteratureRateRepository does what the store of the experimental activity copy does (reads a '
         'table or quoted operands, calculates, saves a sheet once, reads it back without rereading a '
         'source, hands up the cells asked for; the lesson of that copy says how), and differs from it in '
         'custody only. It is built from the store alone: __init__(store) takes no run id; no ledger of '
         "operations or of received cells is declared; no context's run or Episode id is compared with "
         "anything. Its calculator and reader are the same code as the other copy's.\n"
         "What follows from that, as the code stands. held_sheet_refs lists the provider's saved sheets that "
         "the store it was handed holds, and that is what 'the Episode holds'. populate still refuses a "
         "source outside the context's scope, but an operation is identified by its key alone (operation_ref "
         'is made from the key), no signature of the work is kept, and a repeated key is not compared with '
         'the earlier call: nothing here returns a saved outcome or refuses a key reused for other work. '
         'project_cells, validate_cells and validate_returned_values take no list of permitted sheets. '
         'fact_cells projects the requested cells of the sheets named, and validate_fact_values checks each '
         'returned row as validate_returned_values does, then projects the named sheets again through its '
         'store and refuses (literature_cell_not_received) a row that differs from the projected one; its '
         'docstring says a valid saved row must also be a cell of a sheet the reporting Episode holds. There '
         'is no receive_cells or received_cells: what a parent was handed is not recorded by this class. '
         'validate_empty_return_family reads the versions of the held sheets.\n'
         "Why: the passing of things faithfully, receipts and custody, is the system's own part, like the "
         "method loop, and not part of an Episode's definition; the recording of what is passed and the "
         'tracing and replay of it work automatically when the Episodes follow the system. So where the '
         "system gives each Episode its scoped store, the store's own code holds none of it. The other copy "
         'keeps this custody itself, in ledgers keyed by run and Episode, and is the one to read for what '
         'such a store holds.\n'
         'Fixed numbers: none.',
 'seen_in': (('literature/experimental_activity_evidence_literature_rate_storage.py',
              'the copy that keeps the ledgers itself: __init__(store, run_id), operations_ledger and '
              'received_ledger, receive_cells, received_cells and _sheet_owner'),
             ('literature/evolutionary_history_evidence_literature_rate_replicate_storage.py',
              'a subclass of this class for another measurement family, built on the same scoped store')),
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_rate_storage/LiteratureRateRepository/the_store_of_a_family_saves_once_reads_back_without_recomputing_and_hands_up_only_what_was_asked.py',
               "The whole of what a family's store does (populate, read, projection, receipt), written for "
               'the copy that keeps custody in its own ledgers.'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_storage/LiteratureRateRepository/a_saved_sheet_is_taken_again_on_a_replay_and_on_a_read_by_checks_each_family_chose_how_deep_to_make.py',
               'What a read of a saved sheet checks, family by family, and how a repeated call names the '
               'same sheet where no ledger is kept.'),
              ('literature/lessons/evolutionary_history_evidence_literature_sheet_updates/publication/keeping_sheets_current_the_same_question_the_rebuilt_total_the_read_back_and_who_keeps_custody.py',
               'The same choice of who keeps custody, made for the code that keeps saved sheets current.'))}
