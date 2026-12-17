LESSON = {'topic': 'The store of a sheet built from other sheets, kept in one store shared by every Episode of a run: '
          'the store itself records whose call it is, what was already done under a key, and what each '
          'Episode was handed',
 'use_when': 'saving a calculated result in a store shared by the Episodes of a run, where a repeated call '
             'must not save twice, one key must not be answered with the work of another request, a saved '
             'result must be readable only as the recorded outcome of an operation, and an Episode may use '
             'only the sheets it was handed; and choosing between this and a store that leaves all of that '
             'to a store scoped to each Episode',
 'files': ('task.py', 'messages/final_to_parent.py'),
 'says': 'Point: this is the copy of the compiled-assay store for a shared store with explicit run and '
         'Episode identities. What it saves and checks is the same as in the copy that leaves custody to a '
         'scoped store (the exact cells it combined, kept beside the result and checked against it on every '
         'read; the within-assay view and the two-arm view served by one class; see the lesson on that '
         'store). What this copy adds is custody, which it keeps itself.\n'
         "Identity and tables. It is built with the run's id: LiteratureCompiledAssayRepository(store, "
         'run_id, common=False). It declares a table of operations (one row per key with the signature of '
         'the work and its outcome), shared by the two views, and a table of received cells for each view. '
         'One operation key therefore names one piece of work across both views, and the signature tells two '
         'requests apart: for the within-assay view it is the run, the Episode, the key, the arguments, the '
         "scope and the requested components; the two-arm view adds the Episode's role, its assignment and "
         'the list of records it had received.\n'
         'A call. populate refuses a context of another run and a missing key. Under a key already saved '
         'with the same signature it recalculates nothing and returns the saved outcome; the within-assay '
         'view first reads the saved sheet again and checks that every source the sheet used is still one '
         'this Episode received and that every selected sheet is still among its received records '
         '(literature_source_not_received, literature_sheet_not_received), so a sheet is not returned whose '
         'evidence the Episode can no longer reach. Under a key saved with another signature it refuses '
         '(operation_key_reused_for_different_work).\n'
         'A read. A sheet is read only as the saved outcome of an operation of its own table: the saved '
         'request must have exactly the expected fields and this run, the operation row must exist with the '
         'same signature, and its outcome must be the one the sheet gives back, with an operation reference '
         'made from the run, the Episode and the key (literature_sheet_not_selected_output, '
         'compiled_assay_saved_outcome_mismatch). The two-arm view also requires that every source the sheet '
         'read and every received sheet it used be among the records that Episode received '
         '(common_assessment_saved_source_mismatch, common_assessment_saved_custody_mismatch).\n'
         'What goes up. project_cells takes the list of sheets the caller was handed and refuses a sheet not '
         'in it. fact_cells lets the Episode that made a sheet project it and lets any other Episode copy '
         "only the cells that were delivered to it; in the two-arm view the owner's own projection is "
         'narrowed to the cells requested when the sheet was made, because the sheet holds only those. What '
         'an Episode holds, whether it has work and which sheets it may name are found from the two tables, '
         'not from the store as a whole.\n'
         "Circumstance: the passing of receipts and custody is the system's part and not part of the store's "
         'definition, and the system gives each Episode a store holding only its own records and the records '
         'it received; so the copy without tables is the one to build (the lesson on that copy), and this '
         'copy is the one to read for what that custody holds. The sheets, cells and arithmetic are the same '
         'in both.\n'
         'Raises or refuses, never repairs: a replay that cannot be proven is an error. A call that reaches '
         'the end with a sheet record already held still puts it (the reference is made from the content, so '
         'it is the same reference) and reports it as not changed (changed_record_refs empty).\n'
         'Fixed numbers: none.',
 'seen_in': (('literature/experimental_activity_evidence_literature_compiled_assay_storage.py',
              'OPERATIONS, RECEIVED and COMMON_RECEIVED; populate and _populate_common (run check, '
              'signature, replay); read and _read_common_bound (the operation row, the received records); '
              'project_cells, fact_cells, has_work, owned_sheet_refs, selected_sheet_refs, '
              'available_sheet_refs'),
             ('literature/experimental_activity_evidence_literature_rate_storage.py',
              'operations_ledger, received_ledger, _operation, _save_operation, receive_cells, '
              'received_cells, _sheet_owner and the base fact_cells: the custody this class uses'),
             ('literature/evolutionary_history_evidence_literature_compiled_assay_storage.py',
              'the same class without the tables: the lines that are missing there are the ones taught '
              'here')),
 'leads_to': [('literature/lessons/evolutionary_history_evidence_literature_compiled_assay_storage/LiteratureCompiledAssayRepository/an_operand_from_another_familys_sheet_is_named_by_sheet_and_component_kept_as_received_and_known_by_where_it_was_read.py',
               'What the store saves and checks, the same in both copies, and what the two-arm view lets its '
               'reader open.'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_storage/LiteratureRateRepository/the_same_store_with_custody_left_to_a_scoped_store.py',
               "The copy to build where the system scopes each Episode's store, which keeps none of these "
               'tables.'),
              ('literature/lessons/experimental_activity_evidence_literature_rate_storage/LiteratureRateRepository/the_store_of_a_family_saves_once_reads_back_without_recomputing_and_hands_up_only_what_was_asked.py',
               "The base store this class subclasses: how a family's store declares its ledgers of "
               'operations and received cells, returns the saved outcome on a replayed key, reads back '
               'without recomputing and hands up only the cells asked for.')]}
