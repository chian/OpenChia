LESSON = {'topic': 'What a parent receives of a transport response: one row for each cell asked for, holding the '
          'value with the statuses, origins and conditions that qualify it and a formula code, never the '
          'quotes or the formula text',
 'use_when': 'handing a calculated number to another Episode so that it cannot be taken without what it '
             'rests on: its unit, whether it is populated, why it is empty, where its operands came from, '
             'which conditions it assumes, and the statuses of the model and the covariance behind it',
 'files': ('task.py',),
 'says': 'Point: transport_response_cells_schema() is the exact type of the rows project_cells hands up and '
         'validate_returned_values checks (a closed array of closed rows). project_cells takes any distinct '
         'subset of the nine components, or none to get all nine; a name outside them or a repeated name is '
         'refused (literature_transport_component_selection_invalid).\n'
         'A row holds: the sheet reference, the evidence source, the Km sheet and the covariance document '
         '(null when not given), the saved bindings (subject, analyte, and the three curves), the component, '
         'the value (a number or null), its unit (uM, dimensionless or dimensionless squared), its status '
         '(populated or unavailable), unavailable_reason from a closed list, conditional_on from a closed '
         'list without repeats (same_kinetic_curve, michaelis_menten_response, '
         'first_order_covariance_propagation), the origin of the cell, and what qualifies it: '
         'variance_status, observation_model, operand_source_kind, covariance_origin (null if none), '
         'reported_km_uncertainty_kind (not_supplied when there is no Km sheet) and evaluated_scope, which '
         'is always the one value interpreted_source_kinetic_response. The formula text of the saved cell is '
         "left out and a formula_code, 'transport_' and the component's name, takes its place. No quote and "
         'no source bytes travel in a row; they stay in the saved sheet.\n'
         "The component's description in the form says what the response is and is not: the test saturation "
         'divided by the reference saturation under the same fitted kinetic curve, which can divide an '
         'appropriate source effect once as a conditional response correction, and is not a reliability '
         'grade. A parent that takes the response takes it with its conditions and its empty-reason in the '
         'same row.\n'
         "The list of reasons is wider than what this calculator produces: it also holds the 'unreported' "
         "forms of several reasons that this calculator does not make (it makes the 'not_supplied' forms). A "
         'row with a reason outside the list is refused. validate_returned_values checks the form, then, as '
         'the family store does, that each returned cell equals the saved one.\n'
         'Fixed numbers: none.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_transport_calculations.py',
              'COMPONENTS and the cells the rows copy; the reasons and conditions that fill the closed '
              'lists'),
             ('literature/experimental_activity_evidence_literature_transport_storage.py',
              'the same form built for the other kind of evidence')),
 'leads_to': [('literature/lessons/evolutionary_history_evidence_literature_compiled_assay_storage/LiteratureCompiledAssayRepository/an_operand_from_another_familys_sheet_is_named_by_sheet_and_component_kept_as_received_and_known_by_where_it_was_read.py',
               'How the transport store takes its Km operand, keeps it with the sheet and checks it again '
               'when the sheet is read.'),
              ('literature/lessons/evolutionary_history_evidence_literature_active_site_storage/LiteratureActiveSiteRepository/what_a_returned_row_carries_beside_its_value_and_how_numbers_nobody_asked_for_are_kept_out_of_it.py',
               'The same rule for returned cells in general, and the five ways numbers nobody asked for are '
               'kept out of a row.'),
              ('literature/lessons/evolutionary_history_evidence_literature_transport_calculations/populate_transport_response/a_response_measured_at_two_substrate_concentrations_is_put_on_one_footing_by_the_saturation_of_one_curve.py',
               'The calculator whose nine cells these rows copy, and why each cell may be empty.'),
              ('literature/lessons/experimental_activity_evidence_literature_transport_storage/transport_response_cells_schema/each_cell_of_the_response_is_taken_by_the_grader_as_one_quantity_kind_and_no_other.py',
               "Which of these rows the assay grader may take as an experiment's measured effect, under "
               'which quantity kind and unit, and which criterion it must then find supported.')]}
