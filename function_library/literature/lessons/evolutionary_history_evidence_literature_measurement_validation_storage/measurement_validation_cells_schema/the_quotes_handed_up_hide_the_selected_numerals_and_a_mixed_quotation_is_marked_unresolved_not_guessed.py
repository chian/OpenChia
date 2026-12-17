LESSON = {'topic': "A row handed up shows the source's own words for each meaning with the selected numerals hidden, "
          'and a quotation that may hold other statistics whose positions are not known is replaced by a '
          'statement that its numerical scope is unresolved, never masked by matching equal values',
 'use_when': 'returning the setting of a calculated number (what was assayed, in what matrix, by what '
             'method, on what basis) to a parent in controlled rows, when the setting is quoted from '
             'passages that also print the numbers themselves, and some of those numbers have no recorded '
             'position in the source',
 'files': ('task.py', 'messages/final_to_parent.py'),
 'says': 'measurement_validation_cells_schema() is the closed form of the rows a parent receives, one row '
         'for each instance of each component asked for. A row holds the cell as calculated, and, repeated '
         'on every row, what it is a cell of: the sheet and its evidence source, the evaluation scope, the '
         'family of the cell (precision, control separation or raw control), the measurement key (null for '
         'the raw-control cell), the kind of source, the eight quoted meanings of the experiment, the basis '
         '(precision rows), for a precision row the five stated readings with their quotes and for a '
         'control-separation row the formula reading, the sources it rests on, the withheld locations, a '
         'fixed statement of the operand scope, and the same fixed qualifications. A report form that binds '
         'its facts to these rows must carry this schema exactly.\n'
         'Every quotation shown (a meaning, or the support of a reading) goes through one display policy. '
         'The byte positions of the numerals of the statistics the Episode selected are known, and wherever '
         "a quotation covers one the numeral is replaced by '[unrequested numerical operand]' and the status "
         'is unrequested_numbers_withheld; the list of withheld locations rides on every row. A quotation '
         'with none of them has status selected. So a number reaches a parent through a cell, with its '
         'formula and its reason, and not through the wording of a quote.\n'
         'The recovery operands are the other case. Their rows come from the other family without the '
         'positions of their numerals in the source, so a quotation that still holds a numeral after masking '
         'and either contains table markup or names a nominal or prepared amount, a measured amount, a '
         'recovery, a relative error, an accuracy or a CV may print numbers that are operands nobody '
         'requested and that cannot be located. Such a quotation is shown as one fixed sentence (a mixed '
         'numerical source context is retained and the requested operand scope is unresolved), with status '
         'numerical_scope_unresolved and reason unrequested_numerical_scope_unresolved; the exact quotation '
         "stays in the saved extraction. The code's own note says why: the positions must not be made up by "
         'matching equal values, so what cannot be located is reported as a limit of the projection. Each '
         'row says in a fixed field that the operand rows are retained as possessed, without unrequested '
         'values and without source locations made up.\n'
         'Circumstance: use this policy where a parent is to receive numbers only as typed cells and the '
         'setting that explains them is free text. The same masking is used by the ion, product-coupling and '
         'compiled-assay families, each with its own rule for what counts as a quotation it cannot resolve.\n'
         'Fixed numbers: none. The test for a mixed quotation is made by code: a numeral remains in the '
         'visible text and either table markup is present or one of a fixed list of statistic words occurs. '
         "It decides how much of a quotation is shown, never what a cell holds. The word list is this code's "
         'own test and not the part to copy: whether a quotation holds statistics is a matter of what it '
         "says, which a designer decides by a measure or a model's reading rather than by code looking for "
         'particular words.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_measurement_validation_storage.py',
              '_meaning: the display policy; _locations: the positions of the selected numerals; '
              '_project_saved: the rows made from a saved sheet'),
             ('literature/evolutionary_history_evidence_literature_product_coupling_storage.py',
              '_meaning of the same policy for another family, with its own test for an unresolved '
              'quotation'),
             ('literature/evolutionary_history_evidence_literature_ion_discrimination_storage.py',
              'the same policy for the ion families; its cell_record_refs is what this store uses to name '
              'the references of a returned row'),
             ('forms/evolutionary_history_evidence_communication.py',
              'a fact binding to literature_measurement_validation_cells must carry this schema exactly'),
             ('literature/experimental_activity_evidence_literature_measurement_validation_storage.py',
              'the same row for the other kind of evidence')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_active_site_storage/LiteratureActiveSiteRepository/what_a_returned_row_carries_beside_its_value_and_how_numbers_nobody_asked_for_are_kept_out_of_it.py',
               'the five ways a store keeps numbers nobody asked for out of a returned row, of which masking '
               'in place is one, and when each is chosen'),
              ('literature/lessons/experimental_activity_evidence_literature_measurement_validation_storage/LiteratureMeasurementValidationRepository/this_store_keeps_its_own_custody_and_hands_cells_up_only_as_the_operation_that_made_them_recorded_them.py',
               'the store whose rows these are, in the copy that keeps custody itself: a sheet is read back '
               'only as the outcome of the operation that made it, and cells go only to an Episode admitted '
               'to them'),
              ('literature/lessons/evolutionary_history_evidence_literature_compiled_assay_calculations/common_assessment_sheet_schema/numbers_nobody_asked_for_are_masked_in_the_context_a_sheet_hands_up_and_the_sources_stay_with_the_host.py',
               'the same masking where the sources and the withheld places are kept apart in a custody '
               'section of the sheet'))}
