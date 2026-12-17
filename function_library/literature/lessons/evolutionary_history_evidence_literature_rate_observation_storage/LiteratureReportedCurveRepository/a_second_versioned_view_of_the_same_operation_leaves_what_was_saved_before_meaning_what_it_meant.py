LESSON = {'topic': 'A second, versioned kind of sheet under the same operation: its own record version, schemas and '
          'cell names, context documents fetched through the store, result rows built once with the '
          'sampling, counts and excluded uncertainties beside each number',
 'use_when': 'extending a store to a new kind of result (here a grid of curves beside labelled replicate '
             'rows) without changing what a sheet saved earlier means, while the model still calls one '
             'operation and the receiver still checks one typed row',
 'files': ('task.py', 'messages/final_to_parent.py'),
 'with': ('rate_grid_cells_schema',),
 'says': 'LiteratureReportedCurveRepository subclasses the repository of labelled rows and changes only what '
         'must change. The operation is one: its schema (rate_observation_operation_schema) is the row form '
         'or a form with version a105_reported_curve_population that holds a grid selection and a '
         'calculation request, and LiteratureRateObservationRepository.populate sends the second form to '
         'this view. What is kept apart: its own record version (literature_reported_rate_grid_record), its '
         'own cell namespace and view name, its own row schema (rate_grid_cells_schema), and its own meaning '
         'of a component, which is a selector written as canonical JSON and not a name from a fixed list. '
         "The code's comments give the reason: the original schemas and numerical meaning stay separate, and "
         'the new view is a versioned selected scalar view of the same operation with ordinary typed '
         'receipts. A sheet saved under the first version is still read by the first rules.\n'
         'What the grid view does differently. (1) The components of the assignment must be exactly the '
         "request's list (literature_rate_grid_requested_subset_mismatch), and the sheet can later return "
         'only the cells that were requested when it was made (literature_rate_grid_component_not_selected), '
         'whereas the row branch saves all thirteen cells. (2) Context documents the unit and sampling '
         'witnesses cite are read through the store: each must be a source the Episode holds and its '
         "artifact must be that source's original or its text "
         "(literature_rate_grid_context_representation_mismatch); the file's own sources and the documents "
         'are all recorded as direct inputs, with their ancestors. (3) Each returned row is built once, when '
         "the sheet is populated (the code's comment: at selected population, not at saved reconstruction), "
         'and kept. Besides the cell, it carries: the subject, panel and endpoint labels (shown through the '
         'lesson on scoped labels); the exact concentration coordinates the selector names, with unit, '
         'status and limit; the sampling status, assumption and claim; the counts the statistic is over '
         '(selected entries, numeric entries, concentrations, curves); the fit model, the estimator and '
         'whether it is weighted; the scientific scope (the concentrations are taken as fixed when fitted, '
         'the basis of the precision, no physical preparation count, no published covariance, and the '
         'uncertainties not propagated: blank, recovery, active amount and concentration; the meaning from '
         'reporter to product not resolved); and the location of every selected grid cell and of every cited '
         'span.\n'
         'Reading back. read(sheet_ref) never opens the workbook or a document and never fits again. It '
         "checks that the request, the selection, the extraction and the sheet are one another's, that the "
         "source metadata saved for each source and ancestor is still the store's (canonical comparison, so "
         'a source whose record changed makes the sheet unreadable), that each context span lies inside its '
         "artifact with the quote's length, that every curve, point, representation and measurement key is "
         'the identity of the location it names, that each saved quantity says observed exactly when it has '
         "an exact value, that the requested selectors, the sheet's cells and the rows are the same list, "
         "that each row's cell fields are its cell, that the row's source labels, coordinates and ownership "
         'keys follow from the extraction, and that populated, conditional and unavailable cells have the '
         'values that status needs. It then validates what a projection would return against the row '
         'schema.\n'
         'Fixed numbers: none. When the labelled-rows branch is right instead: when the source is groups of '
         'replicates and the question is a mean and a contrast, not the precision of a fitted curve.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_rate_observation_inputs.py',
              'read_reported_rate_grid receives the documents this view collects'),
             ('literature/evolutionary_history_evidence_literature_rate_observation_calculations.py',
              'populate_reported_curve_precision makes the sheet the rows are built from'),
             ('literature/experimental_activity_evidence_literature_rate_observation_storage.py',
              'the other kind of evidence: the same view with its own ledgers and a list of permitted '
              'sheets'),
             ('literature/evolutionary_history_evidence_literature_assay_grading_inputs.py',
              'SOURCE_SCHEMAS names rate_grid_cells_schema, so a grader checks a received row against it'),
             ('literature/literature_rate_observation_prompt.py',
              'render_grid_received shows the sampling, the coordinates, the three kinds of limit and what '
              'is excluded')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_rate_observation_storage/LiteratureRateObservationRepository/from_selected_cells_to_a_saved_sheet_and_back_to_the_cells_asked_for.py',
               'the first version of the operation, which this one varies'),
              ('literature/lessons/evolutionary_history_evidence_literature_active_site_storage/LiteratureActiveSiteRepository/what_a_returned_row_carries_beside_its_value_and_how_numbers_nobody_asked_for_are_kept_out_of_it.py',
               'how the labels in a row are shown whole only when no unaccounted number is left in them'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_observation_calculations/populate_reported_curve_precision/three_estimators_of_a_curve_are_kept_apart_and_each_cell_says_what_it_rests_on.py',
               'the cells the rows carry'),
              ('literature/lessons/literature_perturbation_summary_storage/perturbation_summary_cells_schema/a_closed_return_form_grows_beside_the_old_one_so_that_saved_sheets_keep_their_meaning.py',
               'the other ways a return form grows beside the old one, of which a new versioned view of the '
               'same work is one'))}
