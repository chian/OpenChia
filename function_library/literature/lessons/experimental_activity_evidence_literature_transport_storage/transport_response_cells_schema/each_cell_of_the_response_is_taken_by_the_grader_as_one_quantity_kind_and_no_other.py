LESSON = {'topic': 'Where the cells of a transport response go: the grader of an assay takes each as one named '
          'quantity kind of the transport assay type, and refuses a cell offered as anything else',
 'use_when': 'connecting a calculated sheet to the grader that judges an experiment with it: deciding which '
             "of the sheet's cells the grader may take as its measured effect, as what kind of quantity, in "
             'what unit, and what the grader then asks the model about',
 'files': ('task.py', 'messages/final_to_parent.py'),
 'says': 'Point: a family of measurement that feeds the assay grader declares, in one table, which of its '
         "cells may be taken as the grader's effect and under which quantity kind; the grader refuses any "
         'other pairing. For the transport response the table row is literature_transport_cells, assay type '
         'transport_response, with: apparent_km as transport_parameter, test_saturation and '
         'reference_saturation each as substrate_saturation, condition_response as substrate_response_ratio '
         'and log_condition_response as log_substrate_response. The two echoed concentrations, the variance '
         'and the standard uncertainty have no entry: offered as the effect they are refused with '
         'assay_grading_native_quantity_mismatch, as is any cell offered under another assay type or another '
         'quantity kind.\n'
         'The path. The family is registered with its prompt, this store, its argument name for the '
         'components a parent asks for (requested_transport_components) and its tool name '
         '(literature.transport.response.populate). A parent receives the rows the store hands up (this '
         "module's transport_response_cells_schema is their closed form, and the grader's input reader is "
         "told this schema for the namespace literature_transport_cells). In the grader's request, the "
         'effect is then a received component: the namespace, the sheet and the component name. The reader '
         'checks the component against the table above before anything is graded.\n'
         'What the grader then needs of the kind. The unit of the three saturation and response kinds must '
         "be a dimensionless one ('fraction' or 'dimensionless'), which is what the store's rows carry for "
         'them; the transport_parameter kind needs a concentration unit (M, mM, uM or nM), which the Km row '
         'carries (uM). Of the criteria the grader holds for the type, transport_response_model must be '
         'answered, and supported, when the kind is transport_parameter, substrate_saturation, '
         'substrate_response_ratio or log_substrate_response (marking it not_applicable there is refused by '
         'the grader); for every other kind of the type the grader does not look at it in any cell, whatever '
         "it says. The criterion's own question gives the reason: it asks whether the concentrations and the "
         'apparent Km belong to one supported kinetic curve, and each of those four kinds is a quantity of '
         'such a curve. A grader cell that names a required criterion stays empty when that criterion is not '
         "answered or is answered as anything but supported, with a reason made of the criterion's name and "
         'not_selected, unknown or conflicting; the prediction errors name every criterion of the type but '
         'variance_correspondence and sampling_basis.\n'
         "A name that means two things. The grader's own sheet has a cell called condition_response, which "
         "it works out itself as the grader's condition_test operand divided by its condition_reference "
         "operand, positive reference and a test not below zero, in one unit. The store's condition_response "
         'is a different cell: the response of one Michaelis-Menten curve at two substrate concentrations, '
         'made by the calculator, and it is taken by the grader as an effect (substrate_response_ratio), not '
         "as the grader's own cell.\n"
         'The row lists five of the nine cells; the other four (the two echoed concentrations, the variance '
         'and the standard uncertainty) stay unrouted.\n'
         'Fixed numbers: none. The units are definitions of the kinds.',
 'seen_in': (('literature/experimental_activity_evidence_literature_assay_grading_inputs.py',
              "SOURCE_SCHEMAS names this module's schema for literature_transport_cells; EFFECT_ROUTES holds "
              'the component-to-kind table, and read_assay_grading_inputs raises '
              'assay_grading_native_quantity_mismatch where a component is not routed'),
             ('literature/experimental_activity_evidence_literature_assay_grading.py',
              'QUANTITY_KINDS and CRITERIA_BY_TYPE for transport_response, _quantity_unit_supported for the '
              "units, _required_criteria for when transport_response_model is optional, and the grader's own "
              'condition_response cell'),
             ('literature/literature_task_families.py',
              'the row that registers the transport family with its prompt, this store, '
              'requested_transport_components and its tool name'),
             ('literature/experimental_activity_evidence_literature_transport_calculations.py',
              'COMPONENTS: the cells that are routed and those that are not; the same code as in the other '
              'copy'),
             ('literature/experimental_activity_evidence_literature_transport_inputs.py',
              'read_transport_inputs: the reader of the sheet whose cells these are; the same code as in the '
              'other copy')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_transport_storage/transport_response_cells_schema/a_row_of_the_response_carries_the_statuses_and_origins_that_qualify_its_value_and_a_formula_code_not_the_formula.py',
               'what each row holds when it reaches the grader: its value with the statuses, origins and '
               'conditions that qualify it, and a formula code'),
              ('literature/lessons/evolutionary_history_evidence_literature_transport_calculations/populate_transport_response/a_response_measured_at_two_substrate_concentrations_is_put_on_one_footing_by_the_saturation_of_one_curve.py',
               'what the routed cells are: the saturation of each substrate and their ratio on one '
               'Michaelis-Menten curve, an operand for a correction and never a grade'),
              ('literature/lessons/evolutionary_history_evidence_literature_assay_grading_inputs/read_assay_grading_inputs/a_held_cell_or_printed_number_enters_the_common_sheet_as_one_operand_routed_by_its_quantity_keeping_its_limits_origin_and_measurements.py',
               "how the grader's input reader takes a received cell as one operand routed by its quantity "
               'kind, keeping its limits, origin and measurements'),
              ('literature/lessons/evolutionary_history_evidence_literature_assay_grading/grade_experimental_measurement/one_experiment_on_a_common_sheet_of_nine_cells_each_from_what_it_names_with_a_log_evidence_ratio_only_under_a_declared_model.py',
               'what the grader makes of a routed cell: one sheet of nine cells, each the arithmetic of its '
               'operands and verdicts or empty with its reasons, with the transport response model required '
               'for these quantity kinds'))}
