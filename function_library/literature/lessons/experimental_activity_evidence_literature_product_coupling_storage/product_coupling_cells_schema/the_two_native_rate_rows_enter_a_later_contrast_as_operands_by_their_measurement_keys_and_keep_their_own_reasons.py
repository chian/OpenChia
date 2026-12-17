LESSON = {'topic': 'A returned row of a rate or coupling cell is taken by a later comparison as an operand through '
          "its typed fields and its measurement key, with the row's own reasons carried on, and its "
          'quotations never as numbers',
 'use_when': 'letting a later step use a calculated cell of another Episode as one operand of its own '
             'calculation, so that the number, its owner, its meaning and its limits arrive as data and a '
             'cell that is not what the later step needs is refused or flagged',
 'files': ('task.py', 'messages/final_to_parent.py'),
 'says': 'Point: the closed form of a returned row (product_coupling_cells_schema) is also the form a later '
         'step checks a received row against, and the compiled common assessment takes from this family '
         'exactly two components as operands, reported_product_activity (the role it calls product) and '
         "reported_cofactor_activity (the role it calls reporter). It reads the number from the row's value "
         'and exact value and its unit and origin, never from a quotation.\n'
         'What it checks of a received row, as the code stands. The row fits product_coupling_cells_schema. '
         'The component is the one the role expects (otherwise common_received_role_mismatch). The '
         "quantity's meanings for that role exist. The measurement key of that quantity is among the row's "
         'input measurement keys (otherwise common_received_measurement_owner_mismatch), and becomes the '
         "operand's owner, so two operands made from one printed number are known to be one; the physical "
         'identity key travels with it. What does not end the reading is kept as a reason: an endpoint role '
         'other than the one the role expects (endpoint_relationship_unknown), a measurement semantics of '
         'non-detection or negligible (native_nondetection_not_point) or any other not a reported point '
         '(source_parameter_meaning_<value>), a relation that is not a point (bounded_estimate_unsupported), '
         'and a construct passage that the row does not show whole, because numbers are withheld from it or '
         "its numerical scope is unresolved (unrequested_numerical_scope_unresolved). The row's construct "
         'passage, when shown whole, must equal the construct the comparison names for that arm '
         '(common_received_construct_mismatch otherwise); where it is missing the operand is kept with the '
         'reason received_construct_unresolved.\n'
         'Why it matters to the design of a row: a row can travel to a step that did not make it because it '
         'carries its number as typed fields, the key of the measurement that owns it, its meaning and its '
         'limits as closed data, and its supporting quotations with unrequested numbers hidden. The other '
         'cells of this family (the ratio, the fraction, the percent, the difference, the variances) are not '
         'taken as operands by that step; they are read by a grader of an experiment through the same form.\n'
         'Fixed numbers: none.',
 'seen_in': (('literature/experimental_activity_evidence_literature_compiled_assay_inputs.py',
              'the reading of a received component (namespace literature_product_coupling_cells): validates '
              'the row against this form, matches component to role, takes the measurement key as owner and '
              'collects the reasons above'),
             ('literature/experimental_activity_evidence_literature_compiled_assay_calculations.py',
              "shows the passages of a compiled sheet with this file's _meaning, so numbers not asked for "
              'are withheld in the same way'),
             ('literature/experimental_activity_evidence_literature_assay_grading_inputs.py',
              'SOURCE_SCHEMAS: the grader of an experiment checks a received cell of this family against '
              'this form'),
             ('literature/experimental_activity_evidence_literature_product_coupling_calculations.py',
              'product_coupling_cell_schema and QUALIFICATIONS: the cell fields and the fixed list of limits '
              'each row repeats')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_compiled_assay_storage/LiteratureCompiledAssayRepository/an_operand_from_another_familys_sheet_is_named_by_sheet_and_component_kept_as_received_and_known_by_where_it_was_read.py',
               "the receiving side: how a calculation names another family's saved cell as its operand, "
               "takes exactly one row through that family's store and checks it again when its own sheet is "
               'read'),
              ('literature/lessons/evolutionary_history_evidence_literature_product_coupling_calculations/populate_product_coupling/the_cells_made_from_one_pair_of_rates_are_one_contribution_and_the_reconstruction_is_the_product_again.py',
               'how the keys of these cells are made: a printed number keyed by its own byte span, a derived '
               'cell by what it is made from, and the reconstruction by the product rate it gives back'),
              ('literature/lessons/evolutionary_history_evidence_literature_active_site_storage/LiteratureActiveSiteRepository/what_a_returned_row_carries_beside_its_value_and_how_numbers_nobody_asked_for_are_kept_out_of_it.py',
               "what every family's returned row holds beside its value, and how its quoted passages are "
               'kept from carrying numbers nobody asked for'))}
