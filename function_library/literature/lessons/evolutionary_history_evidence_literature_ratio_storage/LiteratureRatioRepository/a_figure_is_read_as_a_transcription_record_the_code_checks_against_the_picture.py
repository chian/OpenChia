LESSON = {'topic': "A figure's printed labels reach a calculation as a retained transcription record that code checks "
          'against the original image and the comparison asked for, and divides itself; the store does no '
          'image reading of its own',
 'use_when': "letting a figure's printed numbers (point labels, bar labels) count as a reading of a "
             'comparison when an earlier step has transcribed them, so that a typed number cannot pass and '
             'the transcription can be traced to the picture it was read from',
 'files': ('task.py',),
 'says': 'LiteratureRatioRepository.populate accepts, besides the paragraph, a list of visual_source_refs. '
         'Each is a retained source whose artifact is a JSON record of version relative_visual_signal with '
         'exactly the keys version, subject, variant, reference and observations (a repeated key in the JSON '
         "is refused). Its subject, variant and reference must equal the request's subject, variant and "
         'reference_literal, so a transcription of another comparison cannot be added to this one '
         '(retained_visual_comparison_mismatch). It needs at least one observation; each observation holds '
         'exactly printed_label, reference_printed_label, original_source_ref, original_artifact_ref, '
         'image_region and reference_image_region.\n'
         'For each observation the code checks, in this order: the original image is a source of the scope '
         'whose artifact is the named one and is a parent of the transcription '
         '(retained_visual_lineage_mismatch); the image opens as a picture and its width and height are '
         'read; both regions are four whole numbers inside the picture, left before right and top before '
         'bottom (retained_visual_region_outside_image); both labels are plain printed numbers that do not '
         "read as zero when digits are printed, and the reference's is above zero. Then the code divides the "
         "two labels and the quotient is the reading's value, with origin visual_transcription and "
         'unreported uncertainty. A figure reading therefore needs the original image to be held, and its '
         'number is what the printed labels give, not what the transcriber wrote as a value.\n'
         'What it does not do: the repository does not read the figure itself. Its docstring says visual '
         "inputs are retained transcriptions with the original image's custody, and that it performs no OCR "
         'and no densitometry. The transcription is made by an earlier step; this step only checks it and '
         'uses it. The original images, the transcription sources and any interpretation witnesses are all '
         'saved as the parents of the sheet, so the picture behind every figure reading is reachable from '
         'the sheet.\n'
         'Circumstance: a paper prints the ratio in text and also in a figure, and the two should be '
         'compared. The call always needs the paragraph reading too (the reader refuses when the paragraph '
         'holds no such percentage), so a figure is added to a paragraph reading and never stands alone. '
         'When the figure shows no printed number, there is nothing for this route to take: it does not '
         'measure bands or pixels. The prose and figure readings are given to the calculator together, so a '
         'figure that differs from the text shows as a conflict and not as a replacement.\n'
         "Fixed numbers: none; the region's four coordinates are the form of a region.",
 'seen_in': (('literature/evolutionary_history_evidence_literature_ratio_calculations.py',
              'checks each figure reading again from its own labels and region (visual_ratio_mismatch) '
              'before using it'),
             ('literature/evolutionary_history_evidence_literature_ratio_storage.py',
              'populate: the loop over visual_source_refs, from the JSON record to the reading')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_ratio_calculations/populate_relative_signal/a_printed_relative_signal_is_a_ratio_only_as_an_exact_point_and_its_readings_give_one_value_only_when_all_agree.py',
               "What the calculator requires of such a reading's locator, and which readings collapse into "
               'one and which stay as a conflict.'),
              ('literature/lessons/evolutionary_history_evidence_literature_ratio_storage/LiteratureRatioRepository/one_call_saves_the_prose_reading_and_the_figure_readings_of_one_comparison_as_one_sheet.py',
               'The whole call this check is a step of, and the sheet it saves.'),
              ('literature/lessons/evolutionary_history_evidence_literature_binding_storage/LiteratureBindingRepository/a_transcribed_table_is_accepted_only_with_its_original_image_in_custody.py',
               'The same custody check in the binding family, applied to every row of a transcribed table '
               'even when no selection uses it.'),
              ('literature/lessons/evolutionary_history_evidence_literature_ratio_source_inputs/relative_signal_source_arguments_schema/a_printed_figure_value_is_typed_by_the_episode_as_a_quote_of_a_region_of_its_own_view.py',
               'The other design, where the Episode reads the figure from its own view and types the literal '
               'as the quote of a region, with no transcription made beforehand.'))}
