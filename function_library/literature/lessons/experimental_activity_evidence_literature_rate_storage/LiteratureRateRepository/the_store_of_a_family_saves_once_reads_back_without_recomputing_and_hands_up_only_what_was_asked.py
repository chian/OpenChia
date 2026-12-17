LESSON = {'topic': 'The store of a family of measurement: one call reads, calculates and saves a sheet once; reading '
          'it back checks it without running the calculator again; a parent receives only the cells it asked '
          'for',
 'use_when': 'keeping calculated results from documents so that a repeated call does not save twice, a saved '
             'result can be trusted later without redoing the science, and what crosses to another Episode '
             'is exactly the requested cells with where they came from',
 'files': ('task.py', 'messages/final_to_parent.py', 'messages/read_from_child.py'),
 'says': "Every family's store (<evidence>_literature_<family>_storage.py) is a class that subclasses "
         'LiteratureRateRepository, as the figure, kinetic, binding and intervention stores do. A subclass '
         'sets its provider name, the components it exposes, its record version, its own ledgers of '
         'operations and of received cells (operations_ledger, received_ledger), the binding fields it '
         'publishes, and the closed schema of its returned cells (<family>_cells_schema); it writes populate '
         '(some also populate_native), and inherits or adjusts read and the projections.\n'
         'populate(context, arguments, operation_key) is the table route: it refuses a context of another '
         "run and a missing key. The work's signature is its arguments with the scope; the same key with the "
         'same work returns the saved outcome, and the same key with other work is refused '
         '(operation_key_reused_for_different_work). It reads only a source this Episode has received and '
         'that lies in its scope. populate_native is the route of operands quoted from sources: it also '
         'refuses an Episode working on one page, or below one, a source that does not descend from that '
         'page (literature_reading_outside_assigned_source), and on a replayed key it checks again that the '
         "saved sheet's sources are still received and in scope before it returns the saved outcome. Each "
         'runs its reader and the calculator, then saves in one transaction: the whole payload as a '
         'content-addressed artifact, the request as an artifact, one source record (provider, version, '
         "artifact, request, parent sources) whose id is the sheet reference, the experiment's bindings "
         '(subject, experiment, conditions, endpoint, normalization) as reference, context and term records '
         "each made from its quote on the quoted route (from the request's own names on the table route), "
         'and the operation row. It returns the outcome, whose result holds the sheet reference and the '
         'cells.\n'
         'read(sheet_ref) checks provider, version, run, that the sheet is the saved outcome of its '
         'operation and that its parent sources match, and for sheets read from spans that every witness '
         'lies in a source the sheet names and every binding record is the one its quote makes; it never '
         'rereads a source and does not run the rate calculator again, but for a sheet saved with the '
         'interval arithmetic it recomputes that trace from the saved extraction and refuses the sheet if '
         'the trace or its cells differ. A subclass that adjusts read may derive more again: the '
         'completion-time and product-partition stores run their calculator again on the saved extraction '
         'and refuse a sheet that differs. project_cells copies the requested saved cells with the sheet, '
         'the evidence source and the bindings, and refuses a component the family does not have or a sheet '
         'not permitted. receive_cells records exactly the subset a parent admitted; received_cells forwards '
         'only that; fact_cells lets the owner project its own sheets and anyone else copy only what it '
         'received. A bare sheet reference grants none of its other cells.\n'
         "Why: what crosses between Episodes is controlled data, the fields asked for, never the child's "
         'whole private sheet; reading a saved sheet validates it, without scientific source reading or '
         'fitting; and a replayed call returns the same outcome instead of saving the work twice. Every '
         "subclass's populate is wrapped at class creation by the automatic update of dependent sheets "
         "(sheet_updates.publication), so saving a sheet of a store whose provider the update's policy knows "
         '(one beginning literature.a105.) also refreshes what was calculated from an older version of it; '
         'for any other store the wrapper runs the save unchanged.\n'
         "How it meets the next piece: an experiment's grader reads a cell through the family's projection, "
         "named by the family's cell namespace (literature_<family>_cells), the sheet reference and the "
         'component.\n'
         'Fixed numbers: none takes a decision. In this store the label of a binding record is the whole '
         "quote or the request's own name; nothing is cut.",
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_rate_storage/LiteratureRateRepository/a_saved_sheet_is_taken_again_on_a_replay_and_on_a_read_by_checks_each_family_chose_how_deep_to_make.py',
               "how deep each family's store checks a saved sheet on a replay and on a read, including the "
               'stores that run their calculator again'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_storage/LiteratureRateRepository/the_same_store_with_custody_left_to_a_scoped_store.py',
               'the same store when the system gives each Episode a store of its own records, with no run '
               'ids and no ledgers, and why custody is left to the system and not to the store'),
              ('literature/lessons/experimental_activity_evidence_literature_sheet_updates/publication/saving_a_sheet_refreshes_what_was_calculated_from_it_by_code.py',
               'what the automatic wrapper around every populate does when a sheet is saved: it refreshes, '
               'by code, the sheets calculated from an older version of it'),
              ('literature/lessons/evolutionary_history_evidence_literature_assay_grading_inputs/read_assay_grading_inputs/a_held_cell_or_printed_number_enters_the_common_sheet_as_one_operand_routed_by_its_quantity_keeping_its_limits_origin_and_measurements.py',
               "the next piece: how an experiment's grader takes a cell this store hands up as one operand "
               'routed by its quantity'))}
