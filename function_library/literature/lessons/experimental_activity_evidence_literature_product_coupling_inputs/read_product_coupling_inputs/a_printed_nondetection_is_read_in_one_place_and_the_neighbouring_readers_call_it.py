LESSON = {'topic': 'A printed non-detection is read as a measurement with no value in one reader, and the readers of '
          'the neighbouring families call it instead of reading the token again',
 'use_when': "several readers of printed numbers must treat a printed 'not detected' the same way: as a "
             'number with no value and a stated reason, never as zero and never as a bound',
 'files': ('task.py',),
 'says': "Point: the function _number of this file is the one reading of a printed number that knows 'ND', "
         "'N.D.', 'not detected' and 'nondetected' (any case). For such a token it returns a measurement "
         "with no native value, the relation 'unresolved', the reason nondetection_source_text and a "
         'measurement key made from its artifact and byte span like any other number; for every other token '
         'it falls back to the shared reading of a printed number. It refuses the token when the character '
         "just before or just after it, in the source's own bytes, is a letter or a digit "
         "(partial_source_nondetection_token), so 'ND' inside a longer word is not a non-detection.\n"
         'Who calls it. read_product_coupling_inputs for each of its three quantities. The reader of the '
         'comparison of measurements (measurement_comparison_inputs) imports it for a printed non-detection '
         'and gives the reading its own reason, native_nondetection_not_point. The reader of the compiled '
         'common assessment (compiled_assay_inputs) calls it for every number it selects from a source. In '
         'each of them a non-detection is the same kind of thing, a number that exists in the source with no '
         'value, so no later step can mistake it for zero; what each does next is for its own calculation.\n'
         "When to do the same: where a family reads printed numbers and a source can print 'not detected' in "
         'the place of a value, give the token its own reading once and let the other readers call it, '
         'rather than each reader testing the words itself.\n'
         'Fixed numbers: one character on each side of the token is looked at, only to see that the token is '
         'a whole word; the four spellings are the words a source prints. No decision of an Episode turns on '
         'either.\n'
         'This file is the same code as the copy made for evolutionary history evidence, whose lessons teach '
         'the form the model fills, the covariance file and the re-check of a kept extraction; they are not '
         'said again here.',
 'seen_in': (('literature/experimental_activity_evidence_literature_measurement_comparison_inputs.py',
              'imports _number as _nondetection_number and calls it where the selected token is a '
              'non-detection, then sets its own reason native_nondetection_not_point'),
             ('literature/experimental_activity_evidence_literature_compiled_assay_inputs.py',
              'the reading of a source number of the compiled common assessment calls _number for every '
              'selected number'),
             ('literature/experimental_activity_evidence_literature_product_coupling_calculations.py',
              'populate_product_coupling: a quantity whose number carries nondetection_source_text gives a '
              'native cell with that reason, and every cell calculated from it carries the reason')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_measurement_comparison_inputs/read_measurement_comparison_inputs/a_number_is_read_from_the_exact_cell_or_record_the_model_named_and_every_meaning_is_a_listed_value_with_a_quote.py',
               'how the comparison reader, which calls this reading, keeps a non-detection as a quantity '
               'with a reason that empties only the cells that use it'),
              ('literature/lessons/evolutionary_history_evidence_literature_channel_calculations/populate_channel_components/a_derived_quantity_with_a_physical_meaning_is_filled_only_under_the_premise_the_source_states.py',
               'how the coupling calculator fills a derived fraction from these readings only under a '
               'premise the source states, such as how many cofactor molecules go with one product'),
              ('literature/lessons/experimental_activity_evidence_literature_product_coupling_storage/product_coupling_cells_schema/the_two_native_rate_rows_enter_a_later_contrast_as_operands_by_their_measurement_keys_and_keep_their_own_reasons.py',
               'how a non-detection reaches a later comparison as a reason carried on a returned row, never '
               'as a zero operand'),
              ('literature/lessons/evolutionary_history_evidence_literature_concentration_window_inputs/validate_concentration_window_extraction/each_stage_of_a_reading_has_a_closed_form_and_is_accepted_only_if_it_is_what_the_stage_before_gives_again.py',
               'how a saved product-coupling extraction is checked by deriving each token, value and reason, '
               "a non-detection's included, again from what was kept"))}
