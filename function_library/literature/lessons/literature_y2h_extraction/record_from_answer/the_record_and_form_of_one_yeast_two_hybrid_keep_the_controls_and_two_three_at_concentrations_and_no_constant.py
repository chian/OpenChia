LESSON = {'topic': 'The record and the answer form of one yeast two-hybrid: growth or reporter activity as a stated '
          'result, controls as facts, two 3-AT concentrations and separate SD and SEM fields, plain choices '
          'kept for the reviewer, and no constant',
 'use_when': 'building the record and the form a model fills for a method read by growth or a reporter in a '
             'host cell, where the result is qualitative or semi-quantitative and has no constant to '
             'extract, where the meaning of the result rests on controls, where the same kind of number '
             'appears for the pair, for its negative control and for its positive control and must not be '
             'mixed, and where a test that was only named or not done must stay apart from a test that '
             'failed',
 'files': ('task.py', 'credit.py'),
 'seen_in': (('literature/literature_y2h_record.py',
              'QUANTITIES and UNITS, FACTS, the five plain choices with choice_support, PREPARATION_KEYS; '
              'point, unavailable and fact add the support word to the shared operand constructors; the '
              'docstring says what a Y2H shows and what can go wrong, which is what the form keeps'),
             ('literature/literature_y2h_extraction.py',
              "MEANING: each field's description, which keeps the look-alike fields apart; COUNTS "
              "(replicate_count is the one whole number); NOT_EXTRACTED; STATABLE; validate_answer's "
              'refusals (a stated number above 0, the unit, the quote found once)'),
             ('literature/literature_leaf_extraction.py',
              'Y2H_INSTRUCTIONS: the instruction text of this kind, which also tells the model what to do '
              'when the text reports no yeast hybrid test, or several pairs, or cites a result from earlier '
              'work'),
             ('literature/literature_y2h_grader.py',
              'which of these fields a question reads and which are only carried'),
             ('literature/literature_y2h_converter.py',
              'the preparations become the dependence keys: the prey is the analyte, the bait the other '
              'partner, and there is no surface'),
             ('literature/literature_emsa_extraction.py',
              'a neighbour whose result is a stated yes or no but whose constant is often present; here no '
              'constant is asked at all')),
 'leads_to': (('literature/lessons/literature_leaf_extraction/answer_schema/the_form_a_model_fills_for_a_kind_is_that_kinds_grader_input.py',
               'how the form is derived from the record'),
              ('literature/lessons/literature_leaf_extraction/leaf_record/the_record_of_one_experiment_keeps_what_was_reported_and_judges_nothing.py',
               'what every record keeps and judges'),
              ('literature/lessons/literature_leaf_extraction/keep_leaf_record/every_stated_value_is_quoted_and_the_quote_is_found_once_by_code.py',
               'the quote check every kind shares'),
              ('literature/lessons/literature_spr_record/fact/the_experiments_stated_result_as_a_yes_or_no_fact.py',
               "why every kind's form asks for the experiment's stated result as a yes or no fact beside its "
               'numbers, and how a fact is answered: no only when the text says so, silence unknown'),
              ('literature/lessons/literature_pulldown_converter/convert_pulldown/a_result_that_is_an_observation_fills_no_effect_and_travels_beside_the_sheet_at_its_full_value.py',
               "how the stated growth or activity gives the direction at the method's full value with no "
               'effect filled, and how the fold over the controls kept here is judged on a scale of ratios'),
              ('literature/lessons/literature_pulldown_converter/convert_pulldown/a_check_that_can_only_lose_a_signal_weighs_on_a_negative_result_and_never_on_a_positive_one.py',
               "how its controls are read: a failed positive control leaves the pair's own stated growth "
               'standing, and a stated no on the result is not counted again as a failed check')),
 'shows': 'from function_library.literature import literature_y2h_extraction as extraction\n'
          "unavailable = {'status': 'unavailable', 'value': None, 'quote': None, 'support': None, 'reason': "
          "'not_stated_in_passage'}\n"
          "answer = {name: dict(unavailable, **({'unit': None} if name in extraction.UNITS else {})) for "
          'name in extraction.field_names()}\n'
          "chunk = 'The pair grew on medium lacking histidine, while the bait with the empty prey vector did "
          "not grow.'\n"
          "answer['interaction_detected'] = {'status': 'stated', 'value': 'yes', 'quote': 'The pair grew on "
          "medium lacking histidine', 'support': 'direct', 'reason': None}\n"
          "answer['bait_alone_inactive'] = {'status': 'stated', 'value': 'yes', 'quote': 'the bait with the "
          "empty prey vector did not grow', 'support': 'direct', 'reason': None}\n"
          "record = extraction.record_from_answer(extraction.validate_answer(answer, chunk), chunk, 0, 'e', "
          "'s', 'a')\n"
          "print(record['facts']['interaction_detected']['answer'], "
          "record['facts']['positive_control_done']['answer'], "
          "record['quantities']['three_at_concentration']['status'])\n",
 'runs': 'python',
 'says': 'One record is one yeast two-hybrid experiment, or replicates reported as one result: a bait fused '
         'to a DNA-binding domain and a prey fused to an activation domain activate a reporter in yeast only '
         'if the two proteins interact, read as growth on selective medium (without histidine or adenine, '
         'with or without the inhibitor 3-AT that raises the stringency of the selection) or as '
         'beta-galactosidase activity in Miller units. A yeast one-hybrid or three-hybrid belongs to the '
         'form only where a passage reports a pairwise interaction test of this kind; the choice system_kind '
         'says which. The result is qualitative or semi-quantitative and a Miller-unit activity is not a '
         'dissociation constant, so the record has no constant field at all. The shared rules (the form '
         'derived from the record, stated or unavailable with value, unit, quote, support and reason, the '
         'quote found once by code, silence never 0 and never no) are taught once for every kind; this is '
         'what is particular here.\n'
         "The record keeps what makes a growing pair mean more or less. The method's own account is that "
         'growth in a heterologous host does not show a direct interaction, and that a bait activating '
         'alone, a prey activating alone, a sticky prey, an unexpressed or unfolded fusion (a negative '
         'result is then no evidence) and a leaky reporter are the usual faults, so the result is judged by '
         'the controls, by whether more than one reporter agrees and by how far an activity is above the '
         'negative control. The stated result is the fact interaction_detected: yes when the passage says '
         'the pair interacted, no when it says they did not.\n'
         'Fourteen quantities, each with its unit: the 3-AT concentration of the medium the pair was scored '
         'on and the 3-AT concentration of the medium the bait alone was tested on (mM; two fields, so the '
         'sheet can see whether the autoactivation test was at least as permissive as the scoring); the '
         'beta-galactosidase activity of the pair, of the negative control and of the positive control '
         "(Miller_units; three fields); the SD and the SEM of the pair's and of the negative control's "
         'activity (four fields, because they differ by the square root of n, the passage says which it '
         'gives, and one is never turned into the other); the dilution factor of the most dilute spot with '
         'growth, for the pair and for the negative control (1 undiluted, 1000 for 10^-3), which lets a '
         'growth-only paper be judged as a titre; the incubation temperature (C or K) and time (h or days); '
         'and the count of independent experiments, the one whole number. Every stated number must be above '
         '0, so a negative control that did not grow has no dilution and the field is unavailable; a value '
         'in a unit the field does not offer is unavailable with the reason unit_not_in_vocabulary.\n'
         'Ten facts, each answered only when the passage says so. For the positive control, the reciprocal '
         'orientation, the expression of the fusions and the second reporter, no means the passage states '
         'the test was done and went the other way; a test that was only named or not done is unavailable, '
         'not no. bait_alone_inactive and prey_alone_inactive are the empty-vector controls; '
         'non_interacting_control_done is an unrelated protein or a non-binding mutant in place of one '
         'partner, and the empty vector is not it; nonselective_growth_shown says both plasmids were present '
         'and the cells alive; independent_experiments is yes only for separate transformations, days or '
         'clones. Five plain choices (the hybrid system, the DNA-binding domain of the bait, the activation '
         'domain of the prey, the reporter strain, the selective medium scored) are kept with their support '
         "for the reviewer and are read by no question: a choice has no quoted span, and a question's "
         'supported or conflicting answer needs one. The bait and prey preparations and the dataset are '
         'references to records that no passage states (NOT_EXTRACTED); the caller gives them.\n'
         'What the form keeps apart because a text puts them side by side: the activity of the pair, of the '
         'negative control and of the positive control; the 3-AT of the scoring and the 3-AT of the '
         'bait-alone test, two fields, the second being the concentration the passage gives for the '
         'autoactivation test; a titration of several concentrations with no word on which was the test '
         'leaves the bait-alone field unavailable; the spread of the pair and the spread of a control; an SD '
         'and an SEM, a spread the passage does not name being stated in neither; a medium lacking only '
         'leucine and tryptophan, which selects the plasmids and is the non-selective medium, and a medium '
         'lacking histidine, adenine or both, which is the scoring medium; a vector name alone, which does '
         'not state a fusion domain unless the passage also names the domain, and a strain named only for '
         'mating a library, which is not the reporter strain; an incubation of the plates or cultures before '
         'the reporter is scored, and not the transformation or a lacZ reaction of minutes; and independent '
         'experiments, not spots of one plate, colonies of one transformation or the number of pairs tested. '
         'A positive control that is only named, or a result cited from earlier work, is not stated.\n'
         "What the method deliberately does not judge: the positive control's activity, the incubation "
         'temperature and time, the hybrid system, the fusion domains, the strain and the medium are kept in '
         'the record for the reviewer and no question reads them. A passage that reports no such experiment '
         'leaves every field unavailable. The fixed rules on a value are that a stated number is above 0, '
         "that the count of experiments is a whole number and that units come from each field's own list; "
         'none takes a decision from an Episode.'}
