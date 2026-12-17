LESSON = {'topic': 'A saved comparison sheet is checked for its own consistency (exact values agree with the floats, '
          'an empty cell has a reason) and, given its inputs, for being exactly what the calculator makes '
          'from them',
 'use_when': 'checking a stored sheet of derived numbers before it is read or handed on, where the check '
             "must not read any source again and must not trust the sheet's own claim of what it was made "
             'from',
 'files': ('task.py',),
 'says': 'Point: validate_measurement_comparison_sheet(sheet, inputs=None) returns a copy of the sheet if it '
         'is sound and raises a contract error naming the component if not. Without inputs it checks what '
         'the sheet can be checked for alone: it fits the closed schema of the sheet and its cells; no '
         'component appears twice; in every cell the floating value equals the float of the exact value '
         'written beside it (the value and the conditional value each with its own exact form); a cell whose '
         'status is unavailable carries at least one reason in its four lists; and a cell whose variance '
         'status is estimated never carries the interpretation of a known covariance.\n'
         'With the inputs it adds the strongest check there is: it calculates the sheet again with '
         'populate_measurement_comparison and requires the saved sheet to be equal to the result. The '
         'calculation has no model step, so equality is exact. The inputs are themselves validated first by '
         'that call (their selection, saved values, conversions, relationships, covariance blocks and keys; '
         'see the lesson on the check of a saved extraction).\n'
         'Use it where a sheet is made, before it is saved (the store calls it with the inputs); a sheet '
         "already saved is read back by checking its pieces against one another, which the store's own read "
         'does without calling it, as the pattern lesson on the check of a saved sheet says.\n'
         'Fixed numbers: none.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_measurement_comparison_storage.py',
              'populate calls it with the inputs before saving'),),
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_kinetic_validation/validate_saved_kinetic/a_saved_sheet_is_checked_against_what_it_answers_without_rereading_or_recomputing.py',
               "the pattern of the check of a saved sheet, which a store's read follows instead of "
               'calculating again'),
              ('literature/lessons/evolutionary_history_evidence_literature_measurement_comparison_inputs/validate_measurement_comparison_extraction/a_saved_extraction_is_valid_when_every_value_unit_conversion_and_key_is_derived_again_from_its_own_selection.py',
               'the check of the saved extraction and the compiled inputs, which runs before this sheet is '
               'calculated again'),
              ('literature/lessons/experimental_activity_evidence_literature_measurement_comparison_calculations/populate_measurement_comparison/the_path_of_a_comparison_from_a_models_selection_to_a_cell_a_judge_reads.py',
               'the path this check is step five of, between the calculation and the one save'))}
