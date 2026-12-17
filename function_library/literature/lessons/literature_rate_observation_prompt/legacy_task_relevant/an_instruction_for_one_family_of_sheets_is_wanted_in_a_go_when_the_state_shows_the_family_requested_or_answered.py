LESSON = {'topic': 'An instruction for one family of measurement sheets is wanted in a go when the state shows that '
          'family requested or already answered',
 'use_when': "deciding, from the fields an Episode's state already holds, whether the instruction for one "
             'kind of measurement sheet belongs in front of the model in this go, among the instructions of '
             'many kinds of sheet',
 'files': ('task.py',),
 'says': 'The point. legacy_task_relevant(state) gives one yes or no from fields the state already holds: '
         'whether the family that reads reported rate entries from a spreadsheet is in play in this go. The '
         'instructions of the family are the entry instruction and the curve instruction (see the lessons on '
         'them). Nothing else in the library calls this function, so what it decides is the answer alone.\n'
         "It answers yes when any one of these holds: the state's literature_assignment names "
         'requested_rate_observation_components; the state holds a lookup of the rate-grid operation '
         '(literature_rate_grid_operation_lookup); the result of the last local outcome is the view '
         'reported_rate_observation_components; or a row of the family that is not a curve-precision row is '
         'found in the child reports or in the current report update. Rows are found by shape and at any '
         'depth of nesting (rows_from_values); a row is a mapping with a component whose evaluation_scope is '
         'source_reported_rate_observations or source_reported_curve_precision (is_row), and is_grid_row '
         'picks the curve-precision ones. A curve-precision row received in a report does not by itself make '
         'the answer yes; the assignment, the operation lookup and the last outcome do. With none of these '
         'the answer is no.\n'
         'Circumstance. Where an Episode can fill several kinds of sheet, a test on the state like this one '
         "can say whether this family is in play in a go, from four signals the state holds. The library's "
         'table of families (literature_task_families.family_tasks) makes the same choice another way, by '
         'which population tools the Episode is offered; the choice there is the same in every go of an '
         'Episode, while the choice made here follows the state and can change from one go to the next.\n'
         'It raises nothing and changes nothing: it reads the state and answers.\n'
         'Fixed numbers: none.',
 'with': ('rows_from_values',),
 'seen_in': (('literature/literature_task_families.py',
              'ROWS: literature_rate_observation_cells and literature_rate_grid_cells carry the instructions '
              'this function decides about; family_tasks is the decision by offered tools'),
             ('literature/experimental_activity_evidence_literature_rate_observation_storage.py',
              'the sheets whose rows is_row recognises')),
 'leads_to': (('literature/lessons/literature_assay_prompt/literature_assay_prompt/the_instruction_of_a_family_of_measurement_settles_what_each_reading_is_before_any_number_names_its_look_alikes_and_leaves_the_numbers_to_code.py',
               'what the instructions of the entry, curve and raw-replicate readings tell the model, written '
               "in the one manner every family's instruction shares: what each reading is, the look-alikes "
               'to keep apart, and the numbers left to code'),
              ('literature/lessons/literature_task_families/family_tasks/each_family_has_its_own_instruction_shown_only_when_its_reader_is_offered.py',
               "the other way to decide which family's instruction is shown"),
              ('literature/lessons/literature_rate_observation_prompt/render_received/a_received_sheet_of_reported_entries_or_of_curve_precision_is_shown_as_tables_that_put_each_number_beside_its_count_basis_and_what_it_does_not_establish.py',
               'how the rows this test looks for are shown to the deciding Episode once received'))}
