LESSON = {'topic': "From a model's selection of spreadsheet cells to one saved sheet and back to exactly the cells "
          'asked for: the store reads the file it holds, saves once, hands up each requested number with the '
          'counts and unknowns beside it, and checks a saved sheet later without opening the file',
 'use_when': 'keeping calculated results from a spreadsheet so that a repeated call saves nothing new, a '
             'parent receives only the components it named, every number arrives with what it is a number of '
             'and what stays unknown, and a saved sheet can be trusted later without redoing the reading',
 'files': ('task.py', 'messages/final_to_parent.py'),
 'with': ('rate_observation_cells_schema', 'rate_observation_operation_schema'),
 'says': 'The path, in the files of this family: the model fills the closed selection form '
         '(rate_observation_population_schema, in the _inputs file) -> '
         'LiteratureRateObservationRepository.populate reads the bytes of the source the Episode holds with '
         'read_rate_observations -> populate_rate_observation_contrast makes the sheet -> the sheet is '
         'validated against its closed schema (_sheet_schema) -> the store saves it -> the rows asked for '
         'are returned -> a grader or a parent receives them through rate_observation_cells_schema.\n'
         "Where the decision is made and what it needs. The parent's assignment names the components it "
         'wants (requested_rate_observation_components); populate refuses a name that is not one of the '
         'thirteen cells or one given twice, and returns only those cells, although the whole sheet is '
         'saved. The source must be one the Episode holds, inside its scope and, when the Episode was '
         'assigned a page, below that page. What the parent gets per cell is the cell itself and, beside it, '
         'the subject, the panel, the unit the source reports in, the kind of source, and for each of the '
         'two groups asked for whether it was observed and, if it was, its counts (selected rows, known '
         'entries, available points, representations, whether complete and whether association is '
         "unresolved) with each entry's label, status and witnesses, the origins of the inputs, the nine "
         "qualifications, and grouping and physical conversion marked 'unknown'. It never gets the group's "
         'other cells or the roster of other groups. The instruction shown with the family asks for exactly '
         'the requested components with their actual source meanings and count basis.\n'
         "Saving. The sheet's content, with the selection, is one content-addressed artifact, the request "
         'another, and one source record names both and the sources it came from; its identity is the '
         "sheet's reference. The same call made again gives the same reference and reports nothing as "
         'changed. All of it happens in one transaction.\n'
         'Reading back. read(sheet_ref) never opens the workbook and never recalculates a statistic. It '
         'checks that the record is a tool-made source of this provider and version whose identity is its '
         "own hash, that the saved selection is the request's, that the sheet fits its schema, and then "
         '(_validate_saved_bindings) that the sheet still belongs to what it came from: the file hash named '
         "by the saved custody is the held source's, the labels are the ones expected, the layout is still "
         "valid (validate_selected_layout), the roster of entries is the selection's roster in order, each "
         "entry's meaning, identity and origin are made again by entry_meaning and identity, each group's "
         'counts follow from its entries, and each cell is populated exactly when it has a value and has a '
         "reason exactly when it does not. The numbers are not made again; the saved artifact's hash is "
         'checked, so they are the numbers that were saved.\n'
         'What is particular to this copy: the custody of what an Episode holds is left to the store it is '
         'given (see the lesson on that store). owned_sheet_refs lists the held sheets of this record '
         "version; fact_cells refuses a reference outside the store's scope "
         '(literature_source_outside_scope); project_cells takes no list of permitted sheets. The other kind '
         'of evidence keeps its own ledgers of operations and of received cells. When an Episode ends with '
         'nothing to return, validate_empty_return_family refuses it if it holds sheets of the grid version '
         "and none of this version (the grid view's own check refuses when the Episode holds sheets and none "
         'of the grid version).\n'
         'Fixed numbers: none.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_rate_observation_inputs.py',
              'the selection form and the reader populate calls'),
             ('literature/evolutionary_history_evidence_literature_rate_observation_calculations.py',
              'the sheet populate saves'),
             ('literature/evolutionary_history_evidence_literature_rate_storage.py',
              'LiteratureRateRepository: the scope checks, _native_source and the projection this class '
              'builds on'),
             ('literature/experimental_activity_evidence_literature_rate_observation_storage.py',
              'the other kind of evidence: the same sheet, with its own ledgers of operations and of '
              'received cells'),
             ('literature/evolutionary_history_evidence_literature_assay_grading_inputs.py',
              'SOURCE_SCHEMAS names rate_observation_cells_schema, so a grader checks a received row against '
              'it'),
             ('literature/literature_rate_observation_prompt.py',
              'render_received puts the counts, entry identities and qualifications beside each number'),
             ('literature/literature_task_families.py',
              'the instruction and the form of this family are registered here')),
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_rate_storage/LiteratureRateRepository/the_store_of_a_family_saves_once_reads_back_without_recomputing_and_hands_up_only_what_was_asked.py',
               'the store of a family in general'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_storage/LiteratureRateRepository/the_same_store_with_custody_left_to_a_scoped_store.py',
               'the base of this class and why it keeps no ledgers'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_observation_storage/LiteratureReportedCurveRepository/a_second_versioned_view_of_the_same_operation_leaves_what_was_saved_before_meaning_what_it_meant.py',
               'the second version of this operation, for a grid of curves'),
              ('literature/lessons/literature_rate_observation_prompt/render_received/a_received_sheet_of_reported_entries_or_of_curve_precision_is_shown_as_tables_that_put_each_number_beside_its_count_basis_and_what_it_does_not_establish.py',
               'how the rows a parent receives from this store are shown to its deciding model, each number '
               'beside its count basis and what it does not establish'),
              ('literature/lessons/evolutionary_history_evidence_literature_assay_grading_inputs/read_assay_grading_inputs/a_held_cell_or_printed_number_enters_the_common_sheet_as_one_operand_routed_by_its_quantity_keeping_its_limits_origin_and_measurements.py',
               'how a grader checks a received row against the schema this store defines and takes it as an '
               'operand'))}
