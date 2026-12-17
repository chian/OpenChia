LESSON = {'topic': 'The form and record of one split-reporter experiment: a constant that is mostly absent, '
          'look-alike ratios, concentrations and counts kept apart, a concentration that is never converted '
          'by the model, and controls stated only when the passage states their result',
 'use_when': 'designing the form a model fills from a passage for a method whose result is mostly a signal '
             'above controls, with a fitted constant only in some passages, several ratios and counts that '
             'look alike (a fold over the background and a fold over a negative pair, geometries tested and '
             'geometries that gave a signal, concentrations of a titrated partner and of a held one, wells '
             'and independent experiments), and controls that a passage often runs without stating what they '
             'gave',
 'files': ('task.py',),
 'seen_in': (('literature/literature_split_reporter_record.py',
              'the form itself: QUANTITIES with their UNITS, the four choices, the thirteen FACTS, '
              'PREPARATION_KEYS; the module docstring says what the method is, what each control rules out '
              'and what each field keeps; point, unavailable and fact add the support to the operands of the '
              'SPR record'),
             ('literature/literature_split_reporter_extraction.py',
              'MEANING: the text that keeps each pair of look-alike fields apart; NOT_EXTRACTED; STATABLE; '
              'validate_answer, which also requires every number above 0'),
             ('literature/literature_split_reporter_grader.py',
              'where each field is read, and which fields no criterion reads')),
 'leads_to': (('literature/lessons/literature_leaf_extraction/answer_schema/the_form_a_model_fills_for_a_kind_is_that_kinds_grader_input.py',
               'how the form is derived from the record, field by field'),
              ('literature/lessons/literature_leaf_extraction/keep_leaf_record/every_stated_value_is_quoted_and_the_quote_is_found_once_by_code.py',
               'the quote found once by code'),
              ('literature/lessons/literature_leaf_extraction/leaf_record/the_record_of_one_experiment_keeps_what_was_reported_and_judges_nothing.py',
               'what the record holds and what it never holds'),
              ('literature/lessons/literature_spr_record/fact/the_experiments_stated_result_as_a_yes_or_no_fact.py',
               "why every kind's form asks for the experiment's stated result as a yes or no fact beside its "
               'numbers, and how a fact is answered: no only when the text says so, silence unknown'),
              ('literature/lessons/literature_pulldown_converter/convert_pulldown/a_result_that_is_an_observation_fills_no_effect_and_travels_beside_the_sheet_at_its_full_value.py',
               'how this record is graded and converted: an apparent constant becomes the effect under its '
               'own key, with none the stated result travels beside the sheet, and the fold over the '
               'background or over a negative pair is judged on a scale of ratios'),
              ('literature/lessons/literature_pulldown_converter/convert_pulldown/a_check_that_can_only_lose_a_signal_weighs_on_a_negative_result_and_never_on_a_positive_one.py',
               'how the controls kept here are read: the positive control by the one-fact rule, so a stated '
               'failure conflicts even beside a seen signal, and a stated no on the result also lowers its '
               'own weight in this kind')),
 'says': 'The record of one split-reporter experiment and the form a model fills for it are one thing: the '
         'form is derived from the record, so what is particular is which fields it has and how it keeps '
         'look-alikes apart. The experiment cuts a reporter in two, fuses one half to each candidate '
         'partner, and reads a signal that appears when the partners bring the halves together; it is run in '
         'cells, a lysate or purified proteins. Its own stated result is the fact interaction_detected: yes '
         'when the passage says a signal above the background and the controls was seen, no when it says the '
         'pair was not different from the controls, and a signal the passage ascribes to the halves alone, '
         'or an interaction shown only by another method, is not this fact. The grader reads it as the '
         'result and the converter carries it as the statement when no constant is reported, so a result '
         'stated without any number still counts.\n'
         'A constant that is mostly absent. kd and kd_spread are fields, but most passages give neither, so '
         'they are mostly unavailable with their reason, never 0. The constant is taken only from a '
         'titration or from the kinetics of this experiment; a constant the passage cites as known, takes '
         'from another method (a surface method, calorimetry, polarization, a pull-down) or says was '
         'determined elsewhere is not stated; the affinity of the two reporter halves for each other, a '
         'half-maximal effective concentration and a concentration at which a signal was seen are not the '
         'constant; and when several values are given for several pairs or conditions without saying which '
         'is the result, it is left unavailable. A spread is taken only as one number: an interval given by '
         'two limits is not a half-width.\n'
         'Look-alikes kept apart. The fold over the background (untransfected cells, empty vectors, '
         'substrate alone) and the fold over the negative pair are two fields; a fold over a fragment alone, '
         'a positive control, a vehicle, time zero or a ligand-free state is neither. The geometries tested '
         '(which end of each partner carries which half) and the geometries that gave a signal are two '
         "counts, each taken only as a number: 'several orientations' states neither. The concentration "
         'series gives its lowest and its highest (a passage with one concentration states neither), the '
         'concentration of the partner held fixed while the other is added is its own field, the number of '
         'concentrations is not the number of time points or wells, and the replicate count is independent '
         'experiments, not wells. A concentration in mass per volume, an amount of DNA or a dilution factor '
         'is not offered: the answer is unavailable with the reason unit_not_in_vocabulary and the model '
         'does not convert it. These concentrations are later divided by the constant by code, with the '
         'exact unit factors of the criteria file.\n'
         "Facts stated, not inferred. The thirteen facts are this method's result and controls: a signal "
         'seen, each half alone at background, an unrelated pair at background, a non-binding mutant at '
         'background or much lower, a positive control, a signal in several orientations, expression of the '
         'fusions shown, expression comparable with the control fusions, a saturable titration, a reversible '
         'complementation, background subtracted, independent experiments, and a single method. Each control '
         'fact asks for what the passage says the control gave: a control that is only run states nothing. '
         'Expression of the tested fusions shown does not state that they were comparable with the control '
         'fusions, which is its own fact. A reporter named without saying whether it reconstitutes '
         'reversibly does not state reversibility, so the name alone is not read as an answer. A sentence '
         'that only describes the method used does not state that no other method was used. Only yes and no '
         'can be stated; unknown and not_applicable are never what a passage says.\n'
         'Choices and references. The reporter, the assay system, the readout mode and the kind of spread '
         'are plain choices, left unavailable when the passage does not say; they are kept for the reviewer '
         'and carry no reference, so no criterion rests on one. The three references that identify the '
         'experiment are given by the caller, and the two partner preparations and the data set are '
         'references to records that no passage states, so they stay empty; the converter hands them on as '
         'dependence keys. Every stated number must be above 0.',
 'shows': 'from function_library.literature.literature_split_reporter_extraction import ExtractionRefused, '
          'field_names, record_from_answer, validate_answer\n'
          'from function_library.literature.literature_split_reporter_record import UNITS\n'
          '\n'
          "chunk = 'The apparent KD was 20 nM. Each fusion alone gave only background.'\n"
          "empty = {'status': 'unavailable', 'value': None, 'quote': None, 'support': None, 'reason': "
          "'not_stated_in_passage'}\n"
          "answer = {name: dict(empty, **({'unit': None} if name in UNITS else {})) for name in "
          'field_names()}\n'
          "answer['kd'] = {'status': 'stated', 'value': 20, 'unit': 'nM', 'quote': 'apparent KD was 20 nM', "
          "'support': 'direct', 'reason': None}\n"
          "answer['fragment_alone_control_negative'] = {'status': 'stated', 'value': 'yes', 'quote': 'gave "
          "only background', 'support': 'direct', 'reason': None}\n"
          "answer['fixed_partner_concentration'].update(reason='unit_not_in_vocabulary')\n"
          "record = record_from_answer(validate_answer(answer, chunk), chunk, 100, 'e1', 's1', 'a1')\n"
          '# the byte span is found by code and kept at its place in the source\n'
          "assert record['spans']['span_kd']['locator'] == 'bytes 104-125 of the source'\n"
          '# what is not stated is unavailable with its reason, never 0; a control not stated is unknown\n'
          "assert record['quantities']['kd_spread']['status'] == 'unavailable' and "
          "record['quantities']['kd_spread']['value'] is None\n"
          "assert record['quantities']['fixed_partner_concentration']['reason'] == 'unit_not_in_vocabulary'\n"
          "assert record['facts']['unrelated_pair_control_negative']['answer'] == 'unknown'\n"
          '# a number must be above zero\n'
          "answer['signal_to_background'] = {'status': 'stated', 'value': 0, 'unit': 'ratio', 'quote': "
          "'apparent KD', 'support': 'direct', 'reason': None}\n"
          'try:\n'
          '    validate_answer(answer, chunk)\n'
          "    raise AssertionError('a zero was accepted')\n"
          'except ExtractionRefused as refused:\n'
          "    assert 'number_must_be_above_zero' in str(refused)",
 'runs': 'python'}
