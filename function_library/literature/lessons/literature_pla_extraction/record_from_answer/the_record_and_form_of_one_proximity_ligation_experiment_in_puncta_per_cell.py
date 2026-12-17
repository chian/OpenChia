LESSON = {'topic': 'The record and the answer form of one proximity ligation experiment: three counts of puncta per '
          'cell that look alike, a spread with its kind, a depletion that is never worked out, and the '
          'look-alikes the form keeps apart',
 'use_when': 'building the record and the form a model fills for a counting method whose paper gives several '
             'means in one unit for different conditions (test, negative control, after a depletion), the '
             'spreads of them, a measured removal of a protein, and controls that a text often describes '
             'without a number',
 'files': ('task.py',),
 'seen_in': (('literature/literature_pla_record.py',
              "QUANTITIES, UNITS, CHOICES, FACTS, PREPARATION_KEYS, point, unavailable, fact: the grader's "
              'input, from which the form is derived; the docstring says what the method keeps and why'),
             ('literature/literature_pla_extraction.py',
              "MEANING: each field's description, which keeps the look-alike fields apart; validate_answer: "
              'the refusals; field_names, answer_schema, quote_span, NOT_EXTRACTED'),
             ('literature/literature_leaf_extraction.py',
              'PLA_INSTRUCTIONS: the instruction text of this kind'),
             ('literature/literature_pla_grader.py',
              'what reads each field: the counts, the spread and its kind, the depletion, the eleven facts')),
 'says': 'One record is one proximity ligation experiment, or replicates reported as one result. The shared '
         'rules (the form derived from the record, stated or unavailable with value, unit, quote, support '
         'and reason, the quote found once by code, silence kept apart from zero) are taught once for every '
         'kind; this is what is particular.\n'
         'The method gives no binding constant, so there is no KD field. What the record keeps is what '
         "decides how much a count of puncta means: the two primary antibodies' species and whether they "
         'were validated, the controls (a single antibody, no primary antibody, a depletion or a competing '
         'peptide, a positive control pair), the number of cells counted, blind or automatic quantification, '
         'a statistical test, and independent experiments. The two proteins and the dataset are references '
         'to records which no passage states, so the extraction leaves them unknown (None); the converter '
         'uses them as its dependence keys.\n'
         'Three means in one unit are three fields: the puncta per cell of the test (both primary '
         'antibodies), of the negative control (one primary antibody, or none) and after the knockdown, '
         "knockout or competition. Each description says what the others are: the knockdown's count is not "
         "the control's; a statement that a control showed few puncta with no number is not a number and the "
         'field stays unavailable; when the passage gives several controls with different numbers without '
         'saying which is the negative control of the test, the field stays unavailable. A count per field, '
         'per nucleus area, per image or per 100 cells, a percent of cells with a signal, a fold increase '
         'and an intensity are none of these fields, and a count per field is not converted: it is '
         'unavailable with the reason unit_not_in_vocabulary. A number of puncta may be 0 (a clean control); '
         'every other number must be above 0, and the check refuses a negative count.\n'
         "The spread of the test's count and of the control's are two fields, each the spread itself in "
         'puncta per cell (an SD, an SEM or the number after a plus-minus sign), never a confidence '
         'interval, a range or a p-value. What the spread is, standard_deviation or standard_error, is a '
         'plain choice of its own that the grader reads beside the spreads; a spread whose kind the passage '
         'does not say does not state the kind.\n'
         'The depletion is the percent of the protein the passage says was removed, measured by western '
         'blot, immunofluorescence or another stated measurement. It is never worked out: a percent that '
         'remains, a fold change and a band intensity without a percent removed are not this field, and a '
         'knockdown efficiency cited from earlier work is not stated. The cells counted are the cells in '
         "which the test's puncta were counted (images, fields, experiments, patients, animals and wells are "
         'not); the replicates are independent experiments (cells, fields and images of one experiment are '
         'not). The amplification time is in minutes only; hours are not offered and the field stays '
         'unavailable.\n'
         'The plain choices are the cell system, the fixation (paraformaldehyde, methanol or formalin '
         'fixation with paraffin embedding; another fixative is not offered), the quantification software (a '
         'microscope control program that only acquired the images is not it) and the spread kind. The first '
         'three are kept for the reviewer and judged by nothing.\n'
         'The eleven facts answer only yes or no from the passage, silence being unknown. Their descriptions '
         'keep apart what looks alike: the single-antibody and the no-primary reactions are two facts; a '
         'signal reported only for another method (co-immunoprecipitation, co-localisation) or only in a '
         'control is not the proximity signal; naming one antibody does not state the species; a name and a '
         "vendor's catalogue number do not state validation; a p-value or a star with no named test does not "
         'state a statistical test; naming a counting program does not state blinding; a localisation of the '
         'puncta with no statement of what is expected does not state the compartment.',
 'shows': 'from function_library.literature import literature_pla_extraction as pla\n'
          '\n'
          "chunk = 'Cells with both antibodies gave 12 puncta per cell, cells with one antibody gave 2 per "
          "cell, and no primary antibody gave 0 puncta per cell. The puncta fell after knockdown.'\n"
          "answer = {name: {'status': 'unavailable', 'value': None, 'quote': None, 'support': None, "
          "'reason': 'not_stated_in_passage', **({'unit': None} if name in pla.UNITS else {})} for name in "
          'pla.field_names()}\n'
          '\n'
          'def state(name, value, quote, unit=None):\n'
          "    answer[name] = {'status': 'stated', 'value': value, 'quote': quote, 'support': 'direct', "
          "'reason': None, **({'unit': unit} if name in pla.UNITS else {})}\n"
          '\n'
          "state('puncta_per_cell_target', 12, '12 puncta per cell', 'puncta_per_cell')\n"
          "state('puncta_per_cell_control', 0, '0 puncta per cell', 'puncta_per_cell')\n"
          "state('specificity_control_reduces_signal', 'yes', 'The puncta fell after knockdown')\n"
          'pla.validate_answer(answer, chunk)\n'
          "record = pla.record_from_answer(answer, chunk, 1000, 'e1', 's1', 'a1')\n"
          '# a count of 0 is stated; a count not stated is unavailable, never 0; a fact not stated is '
          'unknown\n'
          "assert record['quantities']['puncta_per_cell_control']['value'] == 0\n"
          "assert record['quantities']['puncta_per_cell_knockdown']['status'] == 'unavailable'\n"
          "assert record['facts']['positive_control_pair_done']['answer'] == 'unknown'\n"
          "assert record['preparations'] == dict.fromkeys(pla.PREPARATION_KEYS)\n"
          '# a quote that occurs more than once in the chunk is refused\n'
          "answer['puncta_per_cell_target']['quote'] = 'per cell'\n"
          'try:\n'
          '    pla.validate_answer(answer, chunk)\n'
          'except pla.ExtractionRefused as refused:\n'
          "    assert 'quote_occurs_more_than_once' in str(refused)\n"
          'else:\n'
          "    raise AssertionError('refused')",
 'runs': 'python',
 'leads_to': (('literature/lessons/literature_leaf_extraction/answer_schema/the_form_a_model_fills_for_a_kind_is_that_kinds_grader_input.py',
               'how the form is derived from the record'),
              ('literature/lessons/literature_leaf_extraction/leaf_record/the_record_of_one_experiment_keeps_what_was_reported_and_judges_nothing.py',
               "what every kind's record keeps, and why it judges nothing"),
              ('literature/lessons/literature_leaf_extraction/keep_leaf_record/every_stated_value_is_quoted_and_the_quote_is_found_once_by_code.py',
               'the quote check every kind shares'),
              ('literature/lessons/literature_spr_record/fact/the_experiments_stated_result_as_a_yes_or_no_fact.py',
               'the stated-result fact nearly every kind holds, which here is proximity_signal_detected'),
              ('literature/lessons/literature_pulldown_converter/convert_pulldown/a_result_that_is_an_observation_fills_no_effect_and_travels_beside_the_sheet_at_its_full_value.py',
               "how this record is judged: the stated signal carried at the method's full value, the puncta "
               'over the control judged as a ratio, and the specific fall after a knockdown'))}
