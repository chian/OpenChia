LESSON = {'topic': 'The record and the answer form of one pull-down or co-immunoprecipitation: semi-quantitative '
          'numbers, the wash, fourteen controls and results as facts, plain choices kept for the reviewer, '
          'and no binding constant',
 'use_when': 'building the record and the form a model fills for a method whose paper mostly states a result '
             'in words (the partner was or was not found) and whose meaning rests on controls and on how '
             'harshly the sample was washed, with a few semi-quantitative numbers beside them and no '
             'constant to extract',
 'files': ('task.py',),
 'with': ('field_names', 'answer_schema', 'ExtractionRefused', 'quote_span', 'validate_answer'),
 'seen_in': (('literature/literature_pulldown_record.py',
              'QUANTITIES and UNITS, FACTS, the five plain choices, SUPPORTS; point, unavailable and fact '
              'add the support word to the shared operand constructors; the docstring says what the method '
              'shows and what can go wrong, which is what the form keeps'),
             ('literature/literature_pulldown_extraction.py',
              "MEANING: each field's description, which keeps the look-alike fields apart; STATABLE; "
              "NOT_EXTRACTED; validate_answer's refusals"),
             ('literature/literature_leaf_extraction.py',
              'PULLDOWN_INSTRUCTIONS: the instruction text of this kind'),
             ('literature/literature_pulldown_grader.py',
              'what reads each field: the facts, the quantities, and the plain choices that are only '
              'carried')),
 'says': 'One record is one pull-down or co-immunoprecipitation experiment: a bait held on beads (by a tag, '
         'or by its own antibody, or through biotin) is incubated with a source of the prey, the beads are '
         'washed, the bound material is eluted and the prey is looked for in the eluate. The result is '
         'mostly a statement (the prey was or was not detected in the eluate of the specific capture) and '
         'sometimes a number relative to a control. It is not a dissociation constant, so the record has no '
         'KD field. The shared rules (the form derived from the record, stated or unavailable with value, '
         'unit, quote, support and reason, the quote found once by code, silence never 0 and never no) are '
         'taught once for every kind; this is what is particular here.\n'
         'The record keeps what makes a prey that was found mean more or less, and nothing else. What a '
         'pull-down shows and what can go wrong is the list of its fields: the controls are the evidence '
         '(the prey absent from a bead-only, tag-only or isotype-antibody capture; the prey not binding the '
         'beads without the bait; an input lane showing the prey was in the material applied; a positive '
         'control taken through the same wash and detection, which shows that a missing prey is a real '
         'absence; a reciprocal pull-down; competition; survival of a nuclease treatment; a knockout or '
         'knockdown showing the antibody or tag detects the right protein), and the wash decides how much '
         'the survival of the prey means, because sticky preys bind beads and walls whatever the bait is. A '
         'lysate co-IP shows association in a complex, not direct binding; overexpression and tags can '
         'create an interaction that is not there at endogenous levels; crosslinking holds transient '
         'partners together and so lowers what a surviving prey says.\n'
         "Numbers, each one field with its unit: fold_enrichment ('ratio': the prey signal of the specific "
         'capture over that of the control capture), fold_enrichment_sd and fold_enrichment_sem as two '
         'fields (they differ by sqrt(n) and the passage says which one it gives), percent_input_recovered '
         "and input_fraction ('percent'), nacl_wash ('mM' or 'M'), detergent_wash ('percent'), wash_count "
         "and replicate_count ('count', whole numbers), incubation_time ('s', 'min' or 'h') and "
         "incubation_temperature ('C' or 'K'). Every stated number must be above 0 (the refusal is "
         'number_must_be_above_zero). Fourteen facts hold the controls and results, each answered yes or no '
         "only when the passage says so: the form offers only those two words, because 'unknown' is the "
         "unavailable status itself and 'not_applicable' is a judgement of a grader's question, never a "
         'statement of a passage. Five plain choices (detection method, capture format, protein source, '
         'nuclease treatment, crosslinker) are carried in the record with their support for the reviewer and '
         'are read by no criterion; what is judged is a fact or a number that has its own quote (for the '
         'nuclease, the fact interaction_survives_nuclease, not the nuclease named). The bait and prey '
         'preparations and the dataset are references to records that no passage states; the form does not '
         'ask them (NOT_EXTRACTED), the caller gives them, and the converter uses them as the dependence '
         'keys.\n'
         'What the form keeps apart, because a text puts them side by side: the fold over the control, the '
         'percent of the input recovered and the percent of the material loaded as the input lane are three '
         'fields, and a number that would have to be calculated is none of them; the salt and the detergent '
         'count only when the passage says the beads were washed with them (the salt or detergent of the '
         'lysis, binding or elution buffer is not the wash), and several different detergent percents for '
         'different washes with no result named leave the field unavailable; the incubation time is bait '
         'with prey, not the lysis, the bead coupling, the elution or a range of times tried; a positive '
         'control is a known interacting pair through the same wash and detection, not the prey of the '
         'experiment, not the input lane and not the control with no bait; the control with no bait (the '
         'prey incubated with the beads alone) is not the control capture with an irrelevant tag or '
         'antibody; a direct interaction is stated only for purified proteins, so a lysate pull-down or a '
         'co-IP leaves that fact unavailable; a nuclease is stated only when named (nucleic acid removal '
         'with no named enzyme is not, and ethidium bromide is not a nuclease, though for the fact '
         'interaction_survives_nuclease the presence of ethidium bromide counts); independent experiments '
         'are separate experiments, days, preparations or cultures, not lanes or wells of one experiment; a '
         'wash called only extensive or thorough states no number; and where the text reports several '
         'pull-downs the instruction text takes the one that tests the interaction between the proteins the '
         'text is about. A value in a unit the field does not offer is unavailable with the reason '
         'unit_not_in_vocabulary; the other two reasons are not_stated_in_passage and '
         'ambiguous_or_conflicting_in_passage.\n'
         'What the method deliberately does not judge: the percent of the input recovered is kept, but no '
         'criterion judges it, because true interactions are often recovered at well under one percent, so '
         'no limit would be safe; the input fraction, the temperature of the incubation, the detection '
         'method, the capture format, the source of the prey, the nuclease named and the crosslinker are '
         'kept for the reviewer. A passage that reports no pull-down at all leaves every field unavailable. '
         "The only fixed rule in the form is that numbers are above 0 and that units come from each field's "
         'own list; neither takes a decision from an Episode.',
 'shows': 'from function_library.literature import literature_pulldown_extraction as X\n'
          '\n'
          "chunk = 'GST-DX3 pulled down DX9 from the lysate and the beads were washed three times with 150 "
          "mM NaCl. No DX9 was seen with GST alone.'\n"
          '# every field starts unavailable; three are stated, each with the exact words that state it\n'
          "answer = {n: {'status': 'unavailable', 'value': None, 'quote': None, 'support': None, 'reason': "
          "'not_stated_in_passage', **({'unit': None} if n in X.UNITS else {})} for n in X.field_names()}\n"
          "answer['wash_count'] = {'status': 'stated', 'value': 3, 'unit': 'count', 'quote': 'washed three "
          "times', 'support': 'direct', 'reason': None}\n"
          "answer['nacl_wash'] = {'status': 'stated', 'value': 150, 'unit': 'mM', 'quote': '150 mM NaCl', "
          "'support': 'direct', 'reason': None}\n"
          "answer['prey_detected_in_eluate'] = {'status': 'stated', 'value': 'yes', 'quote': 'pulled down "
          "DX9', 'support': 'direct', 'reason': None}\n"
          'X.validate_answer(answer, chunk)\n'
          "record = X.record_from_answer(answer, chunk, 1000, 'e1', 's1', 'a1')\n"
          "# a stated number is a point with its quote's span; silence is unknown, never no; the bait and "
          'prey are not asked\n'
          "assert record['quantities']['nacl_wash']['value'] == 150 and "
          "record['quantities']['nacl_wash']['support'] == 'direct'\n"
          "assert record['facts']['prey_detected_in_eluate']['answer'] == 'yes' and "
          "record['facts']['input_lane_shown']['answer'] == 'unknown'\n"
          "assert record['quantities']['fold_enrichment']['status'] == 'unavailable'\n"
          "assert record['preparations'] == {'bait_preparation_ref': None, 'prey_preparation_ref': None, "
          "'dataset_ref': None}\n"
          '# a quote that occurs twice has no span, and a number of 0 is refused\n'
          "assert X.quote_span(chunk, 'DX9') is None\n"
          "answer['wash_count']['value'] = 0\n"
          'try:\n'
          '    X.validate_answer(answer, chunk)\n'
          'except X.ExtractionRefused as refused:\n'
          "    assert 'number_must_be_above_zero' in str(refused)\n"
          'else:\n'
          "    raise AssertionError('a stated number of 0 was accepted')",
 'runs': 'python',
 'leads_to': (('literature/lessons/literature_leaf_extraction/answer_schema/the_form_a_model_fills_for_a_kind_is_that_kinds_grader_input.py',
               'how the form is derived from the record'),
              ('literature/lessons/literature_leaf_extraction/leaf_record/the_record_of_one_experiment_keeps_what_was_reported_and_judges_nothing.py',
               "what every kind's record keeps, and why it judges nothing"),
              ('literature/lessons/literature_leaf_extraction/keep_leaf_record/every_stated_value_is_quoted_and_the_quote_is_found_once_by_code.py',
               'the quote check every kind shares'),
              ('literature/lessons/literature_spr_record/fact/the_experiments_stated_result_as_a_yes_or_no_fact.py',
               "the experiment's stated result as a yes or no fact, which this kind's "
               'prey_detected_in_eluate is'),
              ('literature/lessons/literature_pulldown_converter/convert_pulldown/a_result_that_is_an_observation_fills_no_effect_and_travels_beside_the_sheet_at_its_full_value.py',
               "how this record is judged: the stated result at the method's full value, the fold over the "
               'control capture, and questions aimed at the ways a prey is found without the interaction'),
              ('literature/lessons/literature_pulldown_converter/convert_pulldown/a_check_that_can_only_lose_a_signal_weighs_on_a_negative_result_and_never_on_a_positive_one.py',
               'why the positive control and the incubation this record keeps weigh only on a prey that was '
               'not found'))}
