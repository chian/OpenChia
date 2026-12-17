LESSON = {'topic': 'The closed schema a reported number returns in: nine named components, a fixed list of reasons '
          'for an empty cell, bindings as typed references, and the kind of spread that can only be '
          "'unspecified' or 'unreported'",
 'use_when': 'defining what crosses to a parent from a store of reported numbers, so that the parent can '
             'read each cell with its unit, its origin and the reason it is empty, and can follow it to the '
             'quote it came from',
 'files': ('messages/final_to_parent.py', 'task.py'),
 'says': 'Point: quantity_cells_schema is the list of rows a parent may receive from the store of a reported '
         'number. Each row is one cell of one saved sheet: the sheet and the evidence source as source '
         'references, the component (one of the nine the store defines), a number or null, a unit from a '
         "closed list, status 'populated' or 'unavailable', an origin from a closed list (reported, "
         'synthetic, derived, proposed), the reason it is empty from a closed list or null, the conditions '
         'the cell rests on from a closed list (first_order_covariance_propagation, known_variance, '
         'known_normal_nonnegative_presence), and the seven bindings of the sheet as references into the '
         'namespace each belongs to (the subject and the experiment as references, the condition as a '
         'context, the endpoint, the normalisation, the quantity and the analyte as terms). It is the '
         "x-source 'literature_quantity_cells' by which a parent's report contract names it.\n"
         "What is particular here: (1) reported_uncertainty_kind admits only 'unspecified' and 'unreported'. "
         'The store never claims a printed spread is a standard deviation or an error of the mean, so the '
         'schema has no value that could say so. (2) The list of reasons holds two names for each of three '
         'reasons (correction_inputs_unreported and correction_inputs_not_supplied, '
         'primitive_covariance_unreported and primitive_covariance_not_supplied, '
         'distinct_residual_variance_unreported and distinct_residual_variance_not_supplied); the calculator '
         "gives the not_supplied names, and the code's comment says both stay admissible so that saved "
         'reasons are kept without rewriting their recorded meanings. Where a closed list of reasons is '
         'changed after sheets were saved, the names those sheets hold stay in it. (3) The unit list is '
         'wider than the cells of this store use (per_min, per_min_squared and min_squared belong to the '
         'modelled cells; umol/min/mg and uM to the literal ones), since one schema covers all nine '
         'components. (4) The experiment and the condition bindings are in the schema but this store always '
         'saves them as null.\n'
         'Every cell that is empty carries its reason from the closed list (for example the paper printed no '
         'spread, or the quantity is a Km and not an activity rate), and the unit, the origin, the reason '
         'and the conditions are each enumerated, so no cell holds free text, and why a cell is empty '
         'reaches the parent as a fixed field its decision can turn on.\n'
         'Fixed numbers: none.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_quantity_storage.py',
              'COMPONENTS, REASONS (with its appended older names) and BINDINGS, from which the schema is '
              'made; project_cells adds reported_uncertainty_kind from the saved extraction'),
             ('literature/experimental_activity_evidence_literature_quantity_storage.py',
              'the same schema; there the projection also takes the records the parent is permitted to see')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_quantity_storage/quantity_population_schema/a_measurement_is_commissioned_by_the_selection_of_one_passage_and_answered_by_the_sheet_that_holds_it.py',
               'how the parent asks for these cells, checks that it can receive them, and when it counts '
               'them as an answer'),
              ('literature/lessons/evolutionary_history_evidence_literature_quantity_storage/LiteratureQuantityRepository/the_store_of_one_reported_number_keeps_the_literal_and_leaves_every_modelled_cell_empty.py',
               'the store whose cells these rows carry: why six of the nine are always empty and what the '
               'sheet says it does not establish'),
              ('episodes/lessons/gene_annotation/reading_a_return_as_controlled_data.py',
               'how a parent Episode reads such a return: only numbers, flags, references and defined rows, '
               'never text a model wrote'),
              ('literature/lessons/literature_perturbation_summary_storage/perturbation_summary_cells_schema/a_closed_return_form_grows_beside_the_old_one_so_that_saved_sheets_keep_their_meaning.py',
               'the other ways a closed return form grows beside the old one so that sheets saved earlier '
               'keep their meaning'))}
