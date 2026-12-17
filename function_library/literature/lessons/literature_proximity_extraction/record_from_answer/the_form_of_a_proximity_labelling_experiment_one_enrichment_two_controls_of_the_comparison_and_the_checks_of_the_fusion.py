LESSON = {'topic': 'The form of a proximity-labelling experiment: one enrichment of a candidate over a control, the '
          'control the comparison was taken over, and the checks of the fusion, with the enzyme and the '
          'system kept for the reviewer',
 'use_when': 'designing the form a model fills for a method whose result is that something was found near a '
             'bait rather than bound to it, where the number that matters (an enrichment) means different '
             'things according to the control it was taken over, look-alike numbers of cut-offs, other '
             'proteins and other steps must be kept out, and what a later check must read has to be a fact '
             'or a quantity with its own quote',
 'files': ('credit.py',),
 'seen_in': (('literature/literature_proximity_record.py',
              'FACTS, QUANTITIES, UNITS and the plain choices the extraction is derived from; its docstring '
              'says what can go wrong in the method, which is what the form keeps'),
             ('literature/literature_proximity_extraction.py',
              'MEANING (look-alike fields kept apart), STATABLE, NOT_EXTRACTED, validate_answer and '
              'record_from_answer'),
             ('literature/literature_leaf_extraction.py',
              'PROXIMITY_INSTRUCTIONS: what the method is, what to say about the control, and which '
              'experiment to take when a text reports several')),
 'says': 'The form asks for one proximity-labelling experiment: a bait fused to a biotin ligase (BioID, '
         'BioID2, TurboID, miniTurbo) or a peroxidase (APEX, APEX2), or the enzyme as two split halves, '
         'expressed in living cells; the biotinylated proteins are captured on streptavidin and identified '
         'by western blot (a named candidate) or by mass spectrometry; a candidate is proximal when it is '
         'enriched over a control. Its one result is the fact candidate_enriched (yes: enriched, found in '
         'proximity to the bait; no: stated not enriched). A candidate only detected, only known from '
         'earlier work, or listed as an expected hit without being said to be enriched here is not the fact. '
         'Unlike methods that report a constant it has no constant field; the result is an enrichment, '
         'semi-quantitative at most.\n'
         'Quantities and what keeps them apart, each a number above 0 with its unit. enrichment_fold is the '
         "candidate's abundance in the labelled sample over the control, as one number for that candidate (a "
         'ratio, or its log2 with the unit log2_ratio); a value for several candidates, for the bait itself, '
         'a cut-off the text only applies (a fold change above 2 as a criterion) and a percent are not it. '
         'enrichment_fdr is the false discovery rate, q-value or adjusted p-value of that enrichment '
         '(percent, or fraction); an unadjusted p-value and a SAINT probability are not it. '
         "bait_expression_ratio is the fusion over the endogenous bait, a ratio the text states; 'similar' "
         'without a number and the fusion against the free enzyme are not it. labeling_time is how long the '
         'labelling lasted, in min or h: for a ligase the incubation with biotin, for a peroxidase the pulse '
         'after the hydrogen peroxide, not the earlier incubation with biotin-phenol; times of lysis, '
         'washing or capture are not it, and several times with no word on which is the result leave it '
         'unavailable. biotin_concentration (biotin or biotin-phenol) and peroxide_concentration (hydrogen '
         'peroxide) are in uM or mM, and a percent is unavailable with the reason unit_not_in_vocabulary. '
         'replicate_count is the number of independent experiments, a whole number; lanes, injections and '
         'the number of proteins are not it. validate_answer refuses a number at or below 0, so a log2 '
         'enrichment of 0 or less cannot be held as a value; that a candidate was not enriched is stated in '
         'the fact. No range is declared for any field.\n'
         'The facts, and the one that makes the form particular. Three are the controls and are easy to mix, '
         'so each meaning says what the look-alike is: ligase_only_control (the enzyme without the bait, or '
         'with only a tag or a signal sequence), unlabeled_control (the fusion without biotin, biotin-phenol '
         'or hydrogen peroxide; the free enzyme with biotin is not it) and unrelated_bait_control (the '
         'enzyme fused to an unrelated protein or sent to another compartment; the free enzyme alone is not '
         'it). Seven are checks of the fusion, the labelling and the analysis: biotinylation_confirmed, '
         'streptavidin_capture, bait_expression_checked, bait_localization_checked and orthogonal_validation '
         '(a confirmation of the biotinylation itself is not it), then statistical_test_used and '
         'independent_experiments. The particular fact is fold_over_matched_control, stated about the '
         'comparison itself: yes when the enrichment is over a control with the same enzyme at a matching '
         'level in the same compartment as the bait, no when the text says it is over one that does not '
         'match (the free enzyme alone, or cells without biotin or peroxide), and several controls listed '
         'with no word on which the enrichment is over do not state it. It is asked because the enrichment '
         'is meaningful only against a control with a matching enzyme level, while a free enzyme labels '
         'everything it can reach; the sheet side uses the answer to choose the limit the fold is judged '
         "against. When a number's meaning changes with a fact about how it was obtained, put that fact in "
         'the form beside the number, with its own quote.\n'
         'What the form keeps and why: what can go wrong in this method is that a free enzyme labels '
         'everything it can reach, a fusion expressed far above the endogenous level mislocalises and labels '
         'neighbours that are not natural, there must be no labelling without biotin or peroxide, abundant, '
         'sticky and naturally biotinylated proteins are enriched by the capture itself, and an enriched '
         'protein is proximal, not necessarily bound. The controls and checks above are the answers to '
         'those.\n'
         'Five plain choices are kept for the reviewer and no check reads them: the enzyme (ten words, among '
         'them the split versions and other), where it is fused (n_terminal, c_terminal, internal), the cell '
         'system, the readout (western blot, mass spectrometry or both) and the quantification (spectral '
         'counts, label-free intensity, SILAC, TMT, densitometry, other). Each carries its support word; the '
         "quote of a stated choice and its span are kept in the record's spans, but the choice field holds "
         'no reference to them, so no check could cite it; anything a check must read is a fact or a '
         'quantity. When an answer fails the schema only the first error, by field path, is reported, with '
         'its message cut at 200 characters: this is the text of a refusal, and no choice of an Episode '
         'turns on it.\n'
         'What is not extracted: the bait, the candidate and the dataset (the preparations) are references '
         'to records that no passage states, so they stay unknown; the bait later serves as the analyte key '
         'of the merger and the candidate as the other partner, and there is no surface. When a text reports '
         'several such experiments, the instructions take the one that tests the proximity of the candidate '
         'the text is about to the bait the text is about, and they tell the model to state whether the '
         'enrichment is over a matched control.',
 'shows': 'from function_library.literature import literature_proximity_extraction as extraction\n'
          '\n'
          "chunk = ('Cells expressing TurboID-bait were labelled for 10 min with 50 uM biotin; the candidate "
          "was enriched '\n"
          "         '4-fold (FDR 1%) over cells expressing TurboID fused to an unrelated protein.')\n"
          "answer = {name: {'status': 'unavailable', 'value': None, 'quote': None, 'support': None, "
          "'reason': 'not_stated_in_passage',\n"
          "                 **({'unit': None} if name in extraction.UNITS else {})} for name in "
          'extraction.field_names()}\n'
          '\n'
          'def stated(name, value, quote, unit=None):\n'
          "    answer[name] = {'status': 'stated', 'value': value, 'quote': quote, 'support': 'direct', "
          "'reason': None,\n"
          "                    **({'unit': unit} if name in extraction.UNITS else {})}\n"
          '\n'
          "stated('enrichment_fold', 4, 'enriched 4-fold', 'ratio')\n"
          "stated('candidate_enriched', 'yes', 'the candidate was enriched')\n"
          "stated('fold_over_matched_control', 'yes', 'over cells expressing TurboID fused to an unrelated "
          "protein')\n"
          "stated('ligase', 'turboid', 'Cells expressing TurboID-bait')\n"
          'extraction.validate_answer(answer, chunk)\n'
          "record = extraction.record_from_answer(answer, chunk, 1000, 'e1', 's1', 'a1')\n"
          '# what was not stated stays unknown, never 0; the preparations are never extracted\n'
          "assert record['quantities']['enrichment_fdr']['status'] == 'unavailable'\n"
          "assert record['facts']['ligase_only_control']['answer'] == 'unknown'\n"
          "assert record['facts']['fold_over_matched_control']['answer'] == 'yes'\n"
          "assert record['ligase'] == 'turboid' and record['choice_support']['ligase'] == 'direct'\n"
          "assert record['preparations'] == dict.fromkeys(extraction.PREPARATION_KEYS)\n"
          '# a number at or below 0 is refused, and so is a quote that does not occur exactly once\n'
          "stated('enrichment_fold', -1, 'enriched 4-fold', 'log2_ratio')\n"
          'try:\n'
          '    extraction.validate_answer(answer, chunk)\n'
          'except extraction.ExtractionRefused as error:\n'
          "    assert 'number_must_be_above_zero' in str(error)\n"
          'else:\n'
          "    raise AssertionError('a log2 enrichment of -1 was held')\n"
          "stated('enrichment_fold', 4, 'TurboID', 'ratio')\n"
          'try:\n'
          '    extraction.validate_answer(answer, chunk)\n'
          'except extraction.ExtractionRefused as error:\n'
          "    assert 'quote_occurs_more_than_once' in str(error)\n"
          'else:\n'
          "    raise AssertionError('a quote that occurs twice was held')",
 'runs': 'python',
 'leads_to': (('literature/lessons/literature_leaf_extraction/answer_schema/the_form_a_model_fills_for_a_kind_is_that_kinds_grader_input.py',
               'how the form is derived from the record, which this lesson takes as given'),
              ('literature/lessons/literature_leaf_extraction/keep_leaf_record/every_stated_value_is_quoted_and_the_quote_is_found_once_by_code.py',
               "how a stated value's quote is checked and a failing form refused"),
              ('literature/lessons/literature_spr_record/fact/the_experiments_stated_result_as_a_yes_or_no_fact.py',
               'the stated result as a fact, which here is candidate_enriched'),
              ('literature/lessons/literature_pulldown_converter/convert_pulldown/a_result_that_is_an_observation_fills_no_effect_and_travels_beside_the_sheet_at_its_full_value.py',
               "how this record is judged: the stated enrichment carried at the method's full value, and the "
               "fold's limit raised when the control does not match the bait"),
              ('literature/lessons/literature_pulldown_converter/convert_pulldown/a_check_that_can_only_lose_a_signal_weighs_on_a_negative_result_and_never_on_a_positive_one.py',
               'why a candidate stated not enriched is not marked down as a poor experiment'))}
