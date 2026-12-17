LESSON = {'topic': "A yes or no fact answers only what the text says, silence is unknown; and each kind's form also "
          "asks for the experiment's stated result, so a sentence with no number still counts",
 'use_when': 'a form extracted from documents asks yes or no questions, or asks for a measured value that '
             'papers often report only in words; deciding how an answer of no differs from no answer, and '
             'how a result stated in a sentence without its number enters the grading',
 'files': ('credit.py',),
 'says': 'fact builds a fact of a record: {answer, source_refs, support}, with support None when the answer '
         "is unknown or not_applicable. Every kind's facts are answered from a vocabulary of the form, most "
         "often yes, no, unknown and not_applicable, sometimes a few words of the method's own (how the "
         'reported KD was obtained, whether mass transport was checked and found limiting). The model may '
         'answer only what a text can state: yes or no, or a word of the vocabulary, each with its quote. No '
         'is given only when the text says the thing was not done or did not happen; a text that says '
         'nothing leaves the fact unknown, and a yes or no is never worked out from other numbers. '
         "not_applicable is never the model's answer: it is a judgement of the grader's question. So a "
         'control that was not mentioned and a control that was not done stay apart, and only the second '
         'counts against the experiment.\n'
         "Nearly every kind's facts include one more: the experiment's own result as the text states it, yes "
         'or no (binding_detected here, and in other kinds transport_detected_above_control, '
         'conversion_detected_above_control, prey_detected_in_eluate, claimed_product_detected and the '
         "like). It is the plain sentence a paper writes, such as 'surface plasmon resonance experiments "
         "showed that ChpT binds directly to PopZ', when the number is only in a figure. Without this fact a "
         "method that counts only through its number would give such a sentence no weight, and a paper's "
         'text could support nothing. The form asks for it beside the numbers, and the record keeps it with '
         "its quote and support like any fact; what happens to it above is the grader's and the converter's: "
         'in a kind that measures a number, as SPR does, it stands as the result only when no effect number '
         'is stated, and in a kind whose result is a statement by nature, such as a pull-down, it is the '
         'result itself. A stated yes or no is weaker evidence than a measurement, and the weighting on the '
         'sheet side is to keep it so.\n'
         "The SPR record's point, unavailable and fact are the constructors several other binding records "
         'import, since they only build operands and facts; the later kinds declare the same three in their '
         'own record. Their support defaults to direct only for records built by hand outside the '
         "extraction; the extraction always passes the model's word.",
 'seen_in': (('literature/literature_*_record.py',
              "FACTS: each kind's yes or no facts, among them its stated-result fact"),
             ('literature/literature_spr_converter.py',
              'the stated yes or no result handed up only when no KD is stated'),
             ('literature/literature_spr_grader.py',
              'the stated result kept for the sheet and read by no criterion')),
 'shows': 'from function_library.literature.literature_spr_record import fact\n'
          '\n'
          "print(fact('no', ['span_binding_detected'], 'direct'))   # the text says there was no binding\n"
          "print(fact('unknown'))                                    # the text says nothing: no answer, no "
          'support\n',
 'runs': 'python',
 'leads_to': (('literature/lessons/literature_leaf_extraction/leaf_record/the_record_of_one_experiment_keeps_what_was_reported_and_judges_nothing.py',
               'the record the fact sits in: every value kept with its quote, its support word and, when '
               'absent, its reason, and no threshold or verdict'),
              ('literature/lessons/literature_populated_grader/literature_populated_grader/a_grader_for_each_kind_records_facts_and_judges_no_number.py',
               "how each kind's grader reads the facts: it records what the source states and decides only "
               'what the source itself answers'),
              ('literature/lessons/literature_direction/direction_and_ratio/a_measured_result_supports_by_where_its_best_determined_quantity_sits_on_its_own_scale_and_only_a_stated_non_detection_opposes.py',
               'how the stated yes or no becomes a direction: detected supports, not detected opposes, at a '
               "quarter of the method's magnitude for a kind that can measure"),
              ('literature/lessons/literature_pulldown_converter/convert_pulldown/a_result_that_is_an_observation_fills_no_effect_and_travels_beside_the_sheet_at_its_full_value.py',
               "the kinds whose result is the statement itself, where it gives the direction at the method's "
               'full value'),
              ('literature/lessons/literature_quote_support/apply_support/how_directly_a_quote_states_a_value_is_kept_unjudged_by_the_grader_and_lowers_only_the_degree_on_the_sheet.py',
               'what becomes of the support word every fact and value carries: kept unjudged through the '
               'grader, it lowers only the degree of a supported criterion on the sheet and never a status'))}
