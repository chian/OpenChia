LESSON = {'topic': "The check of a saved sheet: the model's selection, what the reader read and what the calculator "
          'made are checked to belong together, field by field, with no source read and no arithmetic redone',
 'use_when': 'trusting a saved result later (when it is read back, forwarded or graded) by confirming that '
             'every saved part agrees with the request it answers, without opening the documents again or '
             'recalculating',
 'files': ('task.py',),
 'says': 'validate_saved_kinetic(selection, extraction, calculation) is the check of the kinetic family; the '
         'binding interaction, optical and ratio source families have the same kind of piece in their own '
         '_validation.py, and binding checks as this one does while optical and ratio source derive each '
         'value again from the saved text. It takes the three saved parts and checks that they belong '
         'together: each meaning saved equals the one selected, with the same quotes; each number saved was '
         'read from the span selected, its unit, count and uncertainty readings agree with their selectors, '
         "and the canonical operand is the one those readings give; the calculation's inputs are the "
         "reader's operands; each measurement key is the hash of its operand; every cell has the family's "
         'formula, a known unit, origin and relation, a status that agrees with its value and a reason only '
         'when empty; and the parameter cells carry exactly the operand they should. It reads no source, '
         'calls no reader or calculator and does no arithmetic on a measurement; a mismatch raises one error '
         'code naming the field. The store runs it before saving and again on every read of the saved '
         'sheet.\n'
         'Why: the saved snapshot is the numeric truth, and reading a saved sheet validates it rather than '
         'recalculating the science; the store authenticates which operation made the sheet, and this check '
         'confirms the scientific associations inside it.\n'
         'The other way in this library: the binding model store, after the base read, reads again the '
         "binding sheet it was made over, through the binding store's own read, and refuses "
         '(literature_binding_model_source_mismatch) any difference between that sheet and the copy it '
         "saved. There the saved copy is compared with the lower sheet as that sheet's read gives it, where "
         'here the saved parts are compared with one another.\n'
         "This check also holds the kinetic family's present limit: it requires the model to be null, the "
         'variance status to be not_supplied and the four cells that need a covariance to be empty, because '
         'the kinetic store calls the calculator with no model; the module that stores the cells calls the '
         'reading of a model unfinished work.\n'
         'Fixed numbers: none.',
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_kinetic_validation/validate_saved_kinetic/how_far_the_check_of_a_saved_sheet_derives_again_associations_only_or_every_value_rebuilt_from_saved_text.py',
               "How far other families' checks derive again: associations only, as here, or every value "
               'rebuilt from saved text with a table of its own or with arithmetic shared with the reader.'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_storage/LiteratureRateRepository/a_saved_sheet_is_taken_again_on_a_replay_and_on_a_read_by_checks_each_family_chose_how_deep_to_make.py',
               'What the store adds around this check: which operation, run and Episode made the sheet, and '
               "how deep each family's read goes."),
              ('literature/lessons/evolutionary_history_evidence_literature_kinetic_validation/witnesses/every_quoted_passage_of_a_saved_reading_is_found_by_its_shape_wherever_it_sits.py',
               'How the kinetic check and store find every saved quote by its shape, wherever it sits in the '
               'reading.'))}
