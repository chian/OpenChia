LESSON = {'topic': 'The take-away-and-put-back experiment received as closed rows for a grader: the same three arms '
          'as the restoration calculator, its components without an index, each comparison of two arms '
          'carried as a check that may stay unresolved, and constants that say what the rows never claim',
 'use_when': 'the numbers of an experiment that removes something from a system and adds it back (a '
             'reference arm, a removal arm, an add-back arm) are handed to a grader or a parent as measured '
             'components, where each number must arrive with its formula and the references of what it '
             'measures, a row must still be passed when it is unresolved whether the arms differ only in the '
             'thing removed, and nothing must be read as a claim the numbers do not make',
 'files': ('task.py', 'messages/final_to_parent.py'),
 'says': 'Point: partner_cells_schema() is the closed form (tagged x-source literature_partner_cells) of the '
         'rows in which the components of a partner-removal and add-back experiment reach the experiment '
         "grader. It is the same design as the intervention family's restoration calculator (reference W, "
         'removed K, restored R), adjusted from a calculation that ends in one index into received rows that '
         'end in nothing but their components and checks. Every object is closed with obj (every property '
         'required, none extra), so what may be absent is a null and never a missing key.\n'
         "What is the same: the loss is reference minus omitted (the restoration calculator's W - K); the "
         'add-back fraction is gain over loss, (add-back - omitted)/(reference - omitted) (its '
         "restoration_fraction_raw); the gain is add-back minus omitted (the summary form's R - K); and two "
         'arms count as distinct measurements only by their identities, so a row can be unavailable with '
         'role_measurement_not_distinct or measurement_identity_unreported, as a restoration cell can.\n'
         'What was adjusted. (1) The components: the three rates in native activity units from a closed list '
         '(pmol, nmol or umol per min per mg, per min, per s, uM or nM per min) or dimensionless; the loss; '
         'the loss fraction (loss over reference, where the calculator has the symmetric effect over W + K); '
         'the gain; the add-back fraction; and the restored-reference fraction (gain over reference). There '
         'is no agreement, amount or isolation factor and no index: the grader takes the three rates as a '
         'rate, loss and gain as a partner rate difference and the three fractions as a partner response '
         'fraction, and adds the qualification partner_change_and_nonpartner_control_scope_retained to every '
         'cell it takes. (2) Comparability is carried, not required: two checks, reference against omitted '
         'and add-back against omitted, each matched, different or unresolved, with the references of the '
         'factors that differ and a reason from a closed list (an arm unreported, conditions other than the '
         'partner differing, subject, partner, endpoint, normalisation or unit unreported or mismatched, '
         'partner presence not established, conditions incomplete, and so on). The form admits a row whose '
         'comparison is unresolved; the restoration calculator instead fills a comparison cell only once the '
         'Episode has stated the relationships it needs. (3) A cell may be bounded: a lower and an upper end '
         'whose bound kind says what they are, point_only_not_uncertainty or '
         'conditional_input_domain_not_CI, never a confidence interval, with reasons for the domains that '
         'make a fraction undefined (a reference that is not positive, a loss that is zero or straddles '
         'zero, a censored point unreported). (4) Each arm may carry metadata, or null: the partner present, '
         'absent or unreported; the conditions complete, partial or unreported; and a spread of a stated '
         'kind (SD, SEM, CI, unspecified, unreported) with its magnitude, which no cell uses and the '
         "grader's inputs do not read. (5) Nine references, each nullable and tagged with its namespace "
         '(reference, term or context), say what a number is a measurement of: the subject, the partner, the '
         "experiment, the endpoint, the normalisation, the three arms' conditions and the function.\n"
         'Fixed by constants: every row says evaluation_scope reference_experimental_partner_components, '
         'target_correspondence not_evaluated, partner_necessity not_inferred, statistical_uncertainty '
         'not_evaluated and measurement_corrections not_applied. The form creates no partner experiment, '
         'does not say the tested partner corresponds to the target, does not say the partner is necessary '
         'and applies no correction; a row that claims otherwise is not of the form.\n'
         'When a designer wants this adjustment: when the components of the design go on as measurements to '
         'a grader that has its own quantity kinds, and rows whose arms may not differ only in the partner '
         'must still be passed with the check beside the number. When the Episode that read the paper can '
         'state the design, the calibration, which measurements are the same and the bounds on other '
         'contributions, and one number is wanted (the symmetric effect times factors between 0 and 1 that '
         'can only weaken it, left empty with its reason when a fact it needs is missing), the restoration '
         'calculator and its index are the design.\n'
         'Fixed numbers: none; the lists are the vocabulary of the form, and none takes a decision from an '
         'Episode.',
 'shows': 'from jsonschema import Draft202012Validator\n'
          'from function_library.literature.literature_received_partner_contract import '
          'partner_cells_schema, FORMULA_CODES\n'
          '\n'
          'schema = partner_cells_schema()\n'
          'Draft202012Validator.check_schema(schema)\n'
          "assert schema['x-source'] == 'literature_partner_cells'\n"
          "row = schema['items']['properties']\n"
          "assert row['partner_necessity'] == {'type': 'string', 'enum': ['not_inferred']}\n"
          "assert 'unresolved' in "
          "row['comparison_checks']['properties']['reference_omitted']['properties']['status']['enum']\n"
          "print(FORMULA_CODES['partner_loss'], FORMULA_CODES['addback_fraction'])\n"
          "print(row['bound_kind']['enum'])\n"
          'assert Draft202012Validator(schema).is_valid([])\n',
 'runs': 'python',
 'seen_in': (('literature/literature_received_partner_contract.py',
              'the components and their formula codes, the two comparison checks and their reasons, the arm '
              'metadata, the bound kinds and the constants'),
             ('literature/literature_perturbation_calculations.py',
              'populate_source_restoration: the same three arms computed into cells and one index, with each '
              'comparison filled only once its relationships are stated'),
             ('literature/experimental_activity_evidence_literature_assay_grading_inputs.py',
              'SOURCE_SCHEMAS names this function for the namespace literature_partner_cells; the effect '
              "route maps the eight components to the grader's quantity kinds, and every cell taken from "
              'here gains partner_change_and_nonpartner_control_scope_retained'),
             ('literature/evolutionary_history_evidence_literature_assay_grading_inputs.py',
              'the same routes for the other kind of evidence; its table of source schemas names the partner '
              'cells by a store module (literature_partner_storage) rather than by this file'),
             ('records/experimental_activity_evidence_domain.py',
              'obj: the builder that closes every object of the form')),
 'leads_to': (('literature/lessons/literature_perturbation_calculations/populate_source_restoration/a_restoration_index_is_the_product_of_factors_each_needing_a_fact_the_caller_supplies.py',
               'the same design as a calculation: each factor filled only from a fact the Episode supplies, '
               'and an index that can only be weakened'),
              ('literature/lessons/evolutionary_history_evidence_literature_gel_inputs/read_gel_inputs/a_gel_is_measured_from_boxes_the_episode_nominates_and_worked_out_into_display_fractions_that_say_nothing_about_molecules.py',
               'the same kind of closed form for a gel sheet (gel_cells_schema), whose constants likewise '
               'fix what the numbers never claim, taught with the reader and calculator it closes'),
              ('literature/lessons/literature_perturbation_calculations/populate_source_restoration/the_calculator_of_a_family_fills_cells_and_judges_nothing.py',
               'how a cell of a family meets the experiment grader, and why the cells judge nothing'),
              ('literature/lessons/evolutionary_history_evidence_literature_assay_grading_inputs/read_assay_grading_inputs/a_held_cell_or_printed_number_enters_the_common_sheet_as_one_operand_routed_by_its_quantity_keeping_its_limits_origin_and_measurements.py',
               "the grader's side, which routes these components to its quantity kinds and adds the "
               'partner-scope qualification to every cell it takes'))}
