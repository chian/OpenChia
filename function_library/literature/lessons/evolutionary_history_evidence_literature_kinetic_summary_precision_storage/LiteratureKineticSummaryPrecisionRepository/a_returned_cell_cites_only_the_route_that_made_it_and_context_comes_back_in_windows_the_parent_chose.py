LESSON = {'topic': 'The store of a precision family: a returned cell names only the conditions and source spans of '
          'the route that made it, and the identity text that comes back is the windows the parent chose, '
          'never one that covers a number',
 'use_when': 'handing a parent the cells of a calculated sheet when each cell could be reached by more than '
             'one route (here, more than one way of knowing n), and the parent must see why a cell has its '
             'value or is empty without being handed every quote, state or number the sheet holds',
 'files': ('task.py',),
 'with': ('summary_precision_cells_schema', 'summary_precision_operation_schema', 'kinetic_operation_schema'),
 'says': 'Point: LiteratureKineticSummaryPrecisionRepository is the store of the summary-precision family '
         '(the shared store pattern, one call that reads, calculates and saves a sheet and hands up only the '
         'cells asked for, is in the lesson on the store of a family). What is particular here is what a '
         'returned row carries. The parent asks for components by name, each a prefix (source_ or scenario_) '
         'and one of the fifteen cells, and for windows of the subject and context quotes; every row returns '
         'the cell, the kind of source, the parameter kind, the three facts of its sampling basis (what the '
         'printed count means, the repetition basis, the estimate basis), the conditions it rests on with '
         'the state the source gives each, the exact spans of the numbers it used, the spans of every '
         "passage the sheet retained, the sheet's ten limits and a contribution that says the variance is an "
         'estimated random precision and that shared systematic uncertainty is not established.\n'
         "Only the route that made the cell is cited. A cell's own list of possible conditions and numeric "
         'spans is a fixed table; of that list a row keeps the conditions the cell actually rests on and the '
         'spans of the numbers its route used, so the maximum map never becomes a dump of everything known. '
         'The count is the case that needs care: n can come from the printed count (when the source says it '
         'counts estimators, technical measurements, or both the same as the preparations), from a separate '
         'statistical count that is supported as matching the SD, or from the physical count through the two '
         'mapping assumptions (in the scenario column, also through the stipulated mapping or the forced '
         'rule of one estimate per physical preparation). A row cites the span and conditions of the route '
         'that supplied n. Where no route supplied it, the row cites what explains why not: an unmatched '
         'extra count or, when there is none, the printed count when its meaning is known, the physical '
         'count and the mapping conditions it lacks; an unmatched extra count does not erase the missing '
         'mapping conditions of the physical route, and it adds no support to a valid printed count. A cell '
         'that is not about counts (the reported parameter, the SD, the printed count, the relative SD, the '
         'confidence level) cites no route for n; a row whose footnote does not apply to its row cites the '
         'footnote condition and no count span. The state shown for a condition is what the source supports, '
         "in the scenario column too: a stipulated assumption shows as unknown beside the cell's own list of "
         "stipulations, so the receiver sees both. When the printed count's meaning is unknown or "
         "conflicting, a cell other than the two count cells does not cite the count's span.\n"
         'Context in windows. The parent selects, for each of organism, genotype, molecule, construct, '
         'substrate, preparation, experiment, experimental system, conditions, endpoint and normalization, '
         "none or several windows (a start and an end) of that role's quote. A window must lie inside that "
         "role's quote and on a character boundary, and it must not overlap the span of any number the "
         'reader selected: a window that does is refused '
         '(summary_precision_context_overlaps_numeric_operand), so identity text cannot carry the measured '
         'values out beside a cell, and a window for a role the reader found no quote for is refused. What '
         'comes back is the text of each window with its location. Each row also lists the location, not the '
         "text, of every passage the sheet retained, so the receiver knows where the sheet's evidence sits "
         'without being handed the quotes.\n'
         'Reading back checks, field by field, that the saved sheet, its request and the rows belong '
         "together, including that each window's text equals the saved quote's bytes at that position, and "
         'that the schemas saved with the sheet are the original constants and not the schemas current code '
         'would build, so an older sheet is never reinterpreted by a newer form. validate_returned_values '
         'requires every row a parent is handed to equal the projection of the saved cell, with no row '
         'repeated.\n'
         "The operation is registered under the kinetic family's populate operation: "
         "kinetic_operation_schema is the choice between a kinetic contrast request and this family's "
         'request, so one operation serves both.\n'
         'The copy for this kind of evidence is the store with custody left to the store the Episode is '
         'given (see the lesson on that store): it keeps no ledger of operations or receipts, checks no run '
         'or Episode id, takes no list of permitted sheets in project_cells, and its held sheets are those '
         "its store holds. The other kind's copy of this store keeps those ledgers and replays an operation "
         'by its key.\n'
         'Fixed numbers: none takes a decision of an Episode. The bounds statement is one constant '
         '(no_additional_bounds_in_this_return): a row adds no bound to its cell.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_kinetic_summary_precision_calculations.py',
              "the cells and conditions a row is made from: each cell's conditional_on and its "
              'stipulated_assumptions'),
             ('literature/evolutionary_history_evidence_literature_kinetic_summary_precision_inputs.py',
              'the spans of the printed numbers (dependencies) that a row cites, and the assessments whose '
              'state a row shows'),
             ('literature/evolutionary_history_evidence_literature_kinetic_storage.py',
              'the store of the family whose reader this one reuses; its operation is the one this store is '
              'registered under'),
             ('literature/experimental_activity_evidence_literature_kinetic_summary_precision_storage.py',
              'the same store for the other kind of evidence: the rows are made the same way; it keeps its '
              'own ledgers of operations and receipts, replays an operation by its key and refuses a sheet '
              'its Episode did not receive')),
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_rate_storage/LiteratureRateRepository/the_store_of_a_family_saves_once_reads_back_without_recomputing_and_hands_up_only_what_was_asked.py',
               'the store pattern this one is built on'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_storage/LiteratureRateRepository/the_same_store_with_custody_left_to_a_scoped_store.py',
               'what this copy leaves to the store it is given'),
              ('literature/lessons/evolutionary_history_evidence_literature_kinetic_summary_precision_storage/summary_precision_cells_schema/a_precision_cell_meets_a_grader_as_a_variance_and_a_count_and_never_as_an_effect.py',
               'what the grader reads of a returned row'),
              ('literature/lessons/evolutionary_history_evidence_literature_active_site_storage/LiteratureActiveSiteRepository/what_a_returned_row_carries_beside_its_value_and_how_numbers_nobody_asked_for_are_kept_out_of_it.py',
               'the other ways a store keeps numbers nobody asked for out of a row, among them refusing a '
               'window over a selected number'),
              ('literature/lessons/evolutionary_history_evidence_literature_kinetic_summary_precision_calculations/populate_kinetic_summary_precision/the_precision_of_one_reported_mean_keeps_three_counts_apart_and_what_the_source_supports_beside_what_is_stipulated.py',
               'the routes by which n is reached and the conditions each cell rests on, which a row cites'))}
