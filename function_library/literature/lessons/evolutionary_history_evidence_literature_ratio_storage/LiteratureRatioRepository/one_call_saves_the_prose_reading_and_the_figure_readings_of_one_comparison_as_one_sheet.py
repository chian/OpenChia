LESSON = {'topic': 'One call reads a printed relative signal from a paragraph, adds the figure transcriptions of the '
          'same comparison, and saves one sheet of the readings, naming the comparison by three references '
          'and every source it stood on',
 'use_when': 'keeping a reported ratio of a variant to a reference as a saved sheet that records every '
             'reading of it and the comparison it belongs to, so that a later grader can take cells of it '
             'and a later reader can find every source behind them',
 'files': ('task.py', 'messages/final_to_parent.py'),
 'says': "LiteratureRatioRepository is the store of this family; it subclasses the family's shared store, so "
         'the separate lessons on a store (saving once, reading back without recomputing, handing up only '
         "what was asked, custody left to the Episode's own store) hold for it, and are not repeated here. "
         'What it adds is in populate(context, arguments, operation_key).\n'
         "The call: it validates the request against ratio_population_schema, reads the paragraph's source "
         'as UTF-8 JATS text (a source that is not text is refused: literature_utf8_jats_required), and has '
         "the reader extract the single printed 'NUMBER% (variant) ... of REFERENCE' comparison from the "
         'chosen section and paragraph; the reader refuses an ambiguous, approximate, censored or '
         'uncertainty-bearing percentage, so the number is read from the text or the call stops. It then '
         'adds each figure reading (see the lesson on figure readings), and gives the whole list of readings '
         "to populate_relative_signal. The sheet is saved with the request's three words of meaning, the "
         'interpretation witnesses, the comparison (subject, variant, reference literal) and the '
         'interpretation kind.\n'
         'The comparison is named by three reference records of type literature_result, one each for the '
         'subject, the variant and the comparison reference. Each carries the label as quoted in the '
         'request, and its accession is made from the source, the role and the label, so the same label in '
         'the same role in the same source is one record (one label used in two roles gives two records). '
         'They are returned as subject_ref, variant_ref and comparison_reference_ref, which a grader '
         "receives with every cell. The sheet itself is one source record whose parents are the paragraph's "
         'source, the sources of the interpretation witnesses, the figure transcriptions and the original '
         'images, so every source the sheet stood on can be reached from it. The result also says '
         "raw_representation_roster_complete, the calculator's candidate_set_complete.\n"
         'Why: the docstrings say a signal ratio is a comparability operand, not a molecular activity or a '
         'reliability grade, and that the store performs no OCR or densitometry. The store therefore saves '
         "what was received (readings, their places and the Episode's meaning of them) and names the "
         'comparison, and leaves what the number is worth to the sheet that scores.\n'
         'Circumstance: the comparison is stated as a percentage of a reference in prose, perhaps also drawn '
         'in a figure. Where there is nothing printed to read, or the percentage carries a spread, the '
         'reader refuses and no sheet is saved.\n'
         'Fixed numbers: none.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_ratio_calculations.py',
              'populate_relative_signal makes the cells from the readings'),
             ('literature/evolutionary_history_evidence_literature_ratio_reader.py',
              'read_jats_relative_percent: the reading from the paragraph, and what it refuses'),
             ('literature/evolutionary_history_evidence_literature_rate_storage.py',
              'the base store this one subclasses; read and the shared projection are there'),
             ('literature/evolutionary_history_evidence_literature_assay_grading_inputs.py',
              'the cells namespace literature_ratio_cells is listed here, with the cells a grader may take '
              'as a measured effect')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_rate_storage/LiteratureRateRepository/the_same_store_with_custody_left_to_a_scoped_store.py',
               'What the shared store does for this one: custody left to the store given, reading back '
               'without recomputing, and the projection of cells.'),
              ('literature/lessons/experimental_activity_evidence_literature_rate_storage/LiteratureRateRepository/the_store_of_a_family_saves_once_reads_back_without_recomputing_and_hands_up_only_what_was_asked.py',
               'The same store where custody is kept in ledgers keyed by run and Episode.'),
              ('literature/lessons/evolutionary_history_evidence_literature_ratio_storage/LiteratureRatioRepository/a_figure_is_read_as_a_transcription_record_the_code_checks_against_the_picture.py',
               'How each figure reading is built from a transcription record and checked against the '
               'original image before it joins the paragraph reading.'),
              ('literature/lessons/evolutionary_history_evidence_literature_ratio_storage/ratio_population_schema/what_a_signal_means_is_the_episodes_reading_with_unknown_and_conflicting_allowed_and_witnessed.py',
               'The request of this call, where the Episode states what the signal, the reference and the '
               'arrangement mean, with witnesses.'),
              ('literature/lessons/evolutionary_history_evidence_literature_ratio_calculations/populate_relative_signal/a_printed_relative_signal_is_a_ratio_only_as_an_exact_point_and_its_readings_give_one_value_only_when_all_agree.py',
               'What the calculator makes of the list of readings: one value only when the set is complete '
               'and agrees, and what the four empty cells wait for.'),
              ('literature/lessons/evolutionary_history_evidence_literature_active_site_storage/LiteratureActiveSiteRepository/what_a_returned_row_carries_beside_its_value_and_how_numbers_nobody_asked_for_are_kept_out_of_it.py',
               'What a row handed up carries beside its value, and what is kept out of it.'))}
