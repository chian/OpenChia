LESSON = {'topic': 'The form of an in-gel activity stain: one yes or no result, ten facts of controls and assignment '
          'answered by their outcome, two masses and a count kept apart, and a rule that no is said only '
          'when the text says so',
 'use_when': 'designing the form a model fills for a method whose result is that something was seen, where '
             'the controls are facts a text states by their outcome (a lane free of a band), where two '
             'numbers of the same unit look alike (a measured mass and an expected mass), and where a '
             "figure's picture holds numbers that are not results at all",
 'files': ('credit.py',),
 'seen_in': (('literature/literature_zymogram_record.py',
              "FACTS, QUANTITIES, UNITS, CHOICES and PREPARATION_KEYS: the grader's input form the "
              'extraction is derived from'),
             ('literature/literature_zymogram_extraction.py',
              'MEANING (the fields that look alike, kept apart), STATABLE, COUNTS, NOT_EXTRACTED and '
              'validate_answer'),
             ('literature/literature_leaf_extraction.py',
              'ZYMOGRAM_INSTRUCTIONS: what a zymogram is, what it is not, and that no band intensity, '
              'cleared area or figure number goes into any field')),
 'leads_to': (('literature/lessons/literature_leaf_extraction/answer_schema/the_form_a_model_fills_for_a_kind_is_that_kinds_grader_input.py',
               'how the form is derived from the record, which this lesson takes as given'),
              ('literature/lessons/literature_leaf_extraction/keep_leaf_record/every_stated_value_is_quoted_and_the_quote_is_found_once_by_code.py',
               "how a stated value's quote is checked and a failing form refused"),
              ('literature/lessons/literature_zymogram_record/point/what_the_record_of_an_in_gel_activity_stain_keeps_and_which_fields_no_criterion_reads.py',
               'what the record holds and why two fields are kept without a question'),
              ('literature/lessons/literature_pulldown_converter/convert_pulldown/a_check_that_can_only_lose_a_signal_weighs_on_a_negative_result_and_never_on_a_positive_one.py',
               'how the controls asked here by their outcome are read: the positive control by the one-fact '
               'rule, the result fact kept out of the criteria, and why the amount loaded and the '
               'development time are not asked at all')),
 'says': 'The form asks for one in-gel activity experiment: a protein sample run on a polyacrylamide gel, '
         'its activity made visible in the gel as a cleared band (the substrate set into the gel) or a '
         'coloured one (a dye soaked in after a native gel). Its one result is the fact '
         'activity_band_detected: yes when the text says an activity band was seen at the position of the '
         'enzyme the text is about, no only when it says none was. It has no rate or constant field, and the '
         'instructions forbid putting a band intensity, a cleared area or a number read from a figure into '
         'any field.\n'
         'Quantities and what keeps them apart. band_mass and expected_mass are both in kDa, above 0, and '
         'look alike: the first is read from the gel against marker proteins for the band of the enzyme the '
         'text is about, the second is the subunit mass the text says is expected from the sequence or '
         "earlier work; each field's meaning says which is which. replicate_count is a whole number above 0, "
         'the independent gels or repeats of the whole experiment. A value in a unit the field does not '
         'offer is unavailable with the reason unit_not_in_vocabulary, and a conversion is made only when '
         'exact (55 000 Da is 55 kDa). Design a form so that the look-alike numbers a text will contain are '
         "named in each field's meaning, since a model fills what it is told the field means.\n"
         'Facts, and how a control is answered. A control is answered by its OUTCOME: yes means the standard '
         'is met, no means the text states it was not. For no_substrate_control_clean and '
         "inactive_sample_clean, yes is 'the lane showed no band' and no is 'the band still appeared'; for "
         "positive_control_band_shown, yes is 'the known active enzyme showed its band' and no is 'it showed "
         "none'. deletion_sample_lacks_band is yes when the band was missing in the sample that lacks the "
         'gene (a deletion, knockout, knockdown or depleted sample), no when it was still there. The other '
         'facts are band_assigned_to_target, inhibitor_abolishes_band, native_substrate, purified_enzyme and '
         'independent_replicates (different days, preparations or gels, not one gel looked at several '
         'times). Each is answered yes or no only when the text says so; silence is unavailable, never no. '
         'unknown and not_applicable are not answers a text can state (STATABLE leaves them out): unknown is '
         "the unavailable status itself and not_applicable is a judgement of the grader's question.\n"
         'Two choices are kept for a reviewer and no question reads them: gel_kind (denaturing_renatured or '
         'native) and detection_kind (how the activity is made visible: cleared_band_in_substrate_gel, '
         'formazan_band_tetrazolium, azo_dye_band, fluorescent_band or other_stain). Anything a later check '
         'must read belongs in a fact or a quantity with its own quote, since the merged record holds no '
         'span for a plain choice. What is not extracted: the four preparation references are references to '
         'records that no passage states, so they stay unknown and the extraction leaves all four empty; the '
         'three identity references come from the caller.\n'
         'Refusals beyond the shared ones: number_must_be_above_zero. A stated field refused without its '
         'unit, quote and support, and an unavailable one carrying anything but its reason, as in every '
         'form.'}
