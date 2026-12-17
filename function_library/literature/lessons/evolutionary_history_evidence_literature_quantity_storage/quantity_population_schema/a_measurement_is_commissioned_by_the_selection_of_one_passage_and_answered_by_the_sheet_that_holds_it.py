LESSON = {'topic': 'A reported number is commissioned by naming its passage, never its value, and the commission is '
          'answered by a saved sheet whose selection is that same one and whose requested cells are filled '
          'or honestly empty',
 'use_when': 'a parent wants a child Episode to bring back one number a paper prints, with the credit for it '
             'paid when that number is held, and needs the request form, the check that the parent can '
             "receive what it asks for, and the test of 'answered' to agree",
 'files': ('task.py', 'credit.py', 'messages/final_to_parent.py'),
 'with': ('quantity_cells_schema',),
 'says': 'Point: one schema, quantity_population_schema, is both the form the model fills to have the number '
         "read and the 'selection' of the commissioned task; the store saves the selection as its request; "
         'and the answer is found by comparing that saved request with the task. Where the commission, the '
         'form, the store and the answer test all name the same selection, nothing can be answered by a '
         'number that was read from elsewhere.\n'
         'The form holds places and meanings and no number: the source record, source_kind (primary_jats, '
         'primary_html or synthetic_fixture), the section, the paragraph, the subject token that must appear '
         'in it, which quantity (specific_activity or apparent_km) and the analyte (a string, or null). It '
         'is closed (no other field is accepted) and every field is required. The value, the unit and the '
         'spread are found by a reader in the bytes of the passage; the pattern of such a form is in the '
         'lesson on the request form of a reader.\n'
         'The path: (1) literature_credit_policy.task_schema_variants adds a task kind whose answer_kind is '
         "'measurement', whose 'selection' is this schema and whose 'components' are a non-empty set of "
         'reported_value, reported_spread and relative_reported_spread (the three cells that need no model; '
         'the six modelled cells cannot be commissioned). (2) required_source names the cell source '
         "'literature_quantity_cells', which is the x-source that quantity_cells_schema carries, and "
         "literature_task_credit.commissioned_task refuses the commission when the parent's report contract "
         'does not hold that source (literature_task_typed_return_mismatch) or the components asked are not '
         'all in the component list of the return schema (literature_task_return_components_mismatch); '
         'validate_commission also refuses components the parent did not request in its assignment '
         '(literature_task_requested_measurement_mismatch). So the parent cannot commission what it has not '
         'made room to receive. (3) The child saves the sheet by populate with the selection. (4) '
         'literature_task_answers.measured_answers finds the held source of this provider whose saved '
         "request's arguments equal the task's selection, and counts one answer when every commissioned "
         'component has a cell that is populated or is empty for one of two reasons only, '
         'reported_spread_unavailable and zero_reported_value; any other reason (numerical_model_range, for '
         'one) does not answer it. Credit is then the credit unit times the number of answers, as the module '
         'says.\n'
         'Of the three reasons the ratio of spread to value can be empty for, the test accepts the two that '
         'say what the paper printed (no spread, or a zero value). The set is fixed in the scoring code, '
         'which is automatic, and takes no decision from an Episode.\n'
         'Fixed numbers: none, apart from that set of two reasons and the credit unit, which the commission '
         'carries (it must be a finite number greater than zero).',
 'seen_in': (('literature/literature_credit_policy.py',
              'task_schema_variants (the measurement task and its three allowed components), '
              'required_source, validate_commission'),
             ('literature/literature_task_credit.py',
              'commissioned_task: the report contract must hold the cell source and the components asked'),
             ('literature/literature_task_answers.py',
              "measured_answers: the saved request's arguments equal the task's selection; QUANTITY_PROVIDER "
              'and MEASUREMENT_UNAVAILABLE_OK'),
             ('literature/evolutionary_history_evidence_literature_quantity_storage.py',
              'populate saves the selection as the request of the sheet; quantity_cells_schema is the schema '
              'the cells return in')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_quantity_storage/LiteratureQuantityRepository/the_store_of_one_reported_number_keeps_the_literal_and_leaves_every_modelled_cell_empty.py',
               'what the saved sheet holds and why the modelled cells are empty'),
              ('literature/lessons/literature_perturbation_inputs/perturbation_population_schema/the_request_form_of_a_reader_has_no_field_for_a_number.py',
               'the pattern of a request form with no field for a number'),
              ('literature/lessons/literature_task_answers/task_credit/a_commissioned_task_is_paid_its_unit_for_each_answer_held_and_a_sheet_that_can_be_saved_empty_is_paid_the_share_of_its_fields_that_stand.py',
               'the credit of a commissioned task, of which the measurement answer is one kind: what each '
               'answer is worth, and why the count of answers can fall while credit never does'))}
