LESSON = {'topic': 'What a reported signal is, what it is compared with and how the preparations were arranged are '
          "the Episode's own reading, chosen from closed lists that include 'unknown' and 'conflicting', "
          'each choice needing quoted witnesses',
 'use_when': 'designing the request an Episode fills to have a reported ratio read, when the paper does not '
             'say plainly what was measured or against what, and the meaning must be kept beside the number '
             'without being mistaken for a fact the code established',
 'files': ('task.py',),
 'says': 'ratio_population_schema() is the closed request of one populate call. Where to read: source_ref, '
         'source_kind (primary_jats or synthetic_fixture), the section, the zero-based paragraph, and the '
         'literals that the paragraph must carry: subject, variant and reference_literal (the thing the '
         'variant is compared with). visual_source_refs lists the retained transcriptions of figures that '
         "show the same comparison. There is no field for a number: the number comes from the paragraph's "
         'printed text or from the printed labels in a transcription.\n'
         'What the signal means is three choices from fixed lists. signal_kind: protein_band, '
         'transcript_signal, other_reported_signal or unknown. reference_role: tagged_wt_complementation, '
         'endogenous_wt, other_reported_reference, unknown or conflicting. arrangement: single_preparation, '
         'replacement, coexistence, not_applicable, unknown or conflicting. They come with '
         'interpretation_witnesses, quoted spans of the source. The call refuses a choice that is not '
         "'unknown' when no witness is given (ratio_interpretation_witness_required), and refuses "
         "'conflicting' for the reference role or the arrangement unless at least two different witnesses "
         "are given (ratio_conflict_witnesses_required). So an Episode that cannot tell says 'unknown' with "
         "nothing to cite, an Episode that finds a paper supporting two meanings says 'conflicting' and "
         'cites both, and one that picks a meaning cites the passage that gives it.\n'
         "Why: the reader's own docstring says that finding a literal and parsing a number establish neither "
         'the experimental subject nor a calibrated amount, and that the investigator owns those '
         'interpretations. The sheet therefore saves the three choices as an interpretation of the Episode '
         '(interpretation_kind episode_source_interpretation) and shows them with every cell it returns, '
         'instead of letting code decide what a paper meant; and an unresolved meaning is a named value, '
         'never a default.\n'
         'Fixed numbers: none; the lists are the meanings the family recognises.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_ratio_storage.py',
              'populate checks the witnesses and keeps the three choices in the saved sheet; project_cells '
              'carries them with every row'),
             ('literature/evolutionary_history_evidence_literature_ratio_reader.py',
              'the reader takes subject, variant and reference_literal as literals the paragraph must hold, '
              'and builds the one number from the printed text')),
 'leads_to': [('literature/lessons/literature_perturbation_inputs/perturbation_population_schema/the_request_form_of_a_reader_has_no_field_for_a_number.py',
               'The same form with no field for a number, as every family builds it.'),
              ('literature/lessons/evolutionary_history_evidence_literature_ratio_storage/LiteratureRatioRepository/a_figure_is_read_as_a_transcription_record_the_code_checks_against_the_picture.py',
               'What the visual_source_refs are and how each transcription is checked.'),
              ('literature/lessons/evolutionary_history_evidence_literature_ratio_storage/LiteratureRatioRepository/one_call_saves_the_prose_reading_and_the_figure_readings_of_one_comparison_as_one_sheet.py',
               'The store that takes this request: how one call reads the paragraph, adds the figure '
               'transcriptions and saves one sheet with the three choices and their witnesses, naming the '
               'comparison by three records.'),
              ('literature/lessons/evolutionary_history_evidence_literature_ratio_source_inputs/relative_signal_source_arguments_schema/a_printed_figure_value_is_typed_by_the_episode_as_a_quote_of_a_region_of_its_own_view.py',
               'The form of the route that reads straight from the source, which asks these meanings of a '
               'signal and many more, each known, unknown or conflicting with witnesses.')]}
