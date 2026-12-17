LESSON = {'topic': 'A selected number is read as a point only after the text around it is looked at, because a selection that '
          'cuts off a sign, a digit or a unit changes what the number means',
 'use_when': 'reading a number out of text that a model selected by position, where the selection may leave out a '
             "'<', 'about', a digit of the number, a unit that follows, or a closing tag, and the number must be "
             'exactly a point value with its unit',
 'files': ('task.py',),
 'shows': 'from function_library.literature.evolutionary_history_evidence_literature_assay_inputs import '
          'read_assay_inputs\n'
          'from function_library.literature.evolutionary_history_evidence_literature_experimental_contracts import '
          'ExperimentalContractError\n'
          '\n'
          'def attempt(text, start, end, number_end, unit_start, unit_end):\n'
          "    data = {('s1', 'original'): {'artifact_ref': 'a1', 'content': text.encode()}}\n"
          "    measurement = {'witness': {'source_ref': 's1', 'representation': 'original', 'start': start, 'end': "
          'end,\n'
          "                               'quote': text[start:end]},\n"
          "                   'number_start': 0, 'number_end': number_end, 'unit_start': unit_start, 'unit_end': "
          'unit_end}\n'
          "    literals = {f: None for f in ('molecule', 'organism', 'genotype', 'construct', 'preparation', "
          "'condition',\n"
          "                'intended_variable', 'experimental_system', 'expression_host', 'measured_entity',\n"
          "                'asserted_input', 'asserted_output')}\n"
          "    interpretation = {'value': 'unknown', 'witnesses': []}\n"
          "    arguments = {'source_ref': 's1', 'source_kind': 'primary_source',\n"
          "                 'assay': {**literals, 'endpoint': interpretation, 'arrangement': interpretation},\n"
          "                 'primitives': {**{r: None for r in 'gkEuv'}, 'q': measurement},\n"
          "                 'covariance_source_ref': None, 'distinct_residual_variance': None,\n"
          "                 'variance_status': 'unknown', 'observation_model': 'none', 'model_witnesses': []}\n"
          '    try:\n'
          '        return read_assay_inputs(arguments, read_source=lambda ref, rep: data[(ref, '
          "rep)])['values']['q']\n"
          '    except ExperimentalContractError as error:\n'
          "        return error.args[0].split(':')[0]\n"
          '\n'
          "assert attempt('rate 12.5 uM/min', 5, 16, 4, 5, 11) == 12.5\n"
          "assert attempt('rate 500 nM/min', 5, 15, 3, 4, 10) == 0.5\n"
          "assert attempt('rate < 12 uM/min', 7, 16, 2, 3, 9) == 'censored_or_approximate_point'\n"
          "assert attempt('rate 12.5 uM/min', 6, 16, 3, 4, 10) == 'partial_numeric_token'\n",
 'runs': 'python',
 'seen_in': (('literature/experimental_activity_evidence_literature_assay_inputs.py',
              'the same code in the other kind of evidence'),
             ('literature/*_inputs.py',
              'every reader of a family reads its numbers from selected spans; the guards differ by what the '
              "family's numbers can be")),
 'says': 'A number selected by position is checked in the bytes around it, not only in the selected words. The model '
         'gives a passage, the positions of the numeral inside it and the position of its unit; the reader first '
         'checks that the numeral and unit lie in order, with nothing but space between them. It then reads the '
         'source outside the passage: up to 120 bytes before the numeral and 40 after it, and 8 after the unit. '
         'Refused, each with its own code: a numeral whose neighbouring character is itself part of a number '
         "(partial_numeric_token, so a selection that cut a leading digit or an exponent out of '112.5' cannot read "
         "as '12.5'; a full stop that ends a sentence is not counted as part of the number); a numeral preceded by "
         "'<', '>', '≤', '≥', '~', '≈', '±', by the words less than, greater than, at most, at least, below, above, "
         'approximately, about or circa, or by those signs written as an entity (&lt;, &#60;) '
         '(censored_or_approximate_point); a missing unit where the text after the numeral begins with a dimensional '
         'unit (dimensional_unit_omitted; only k, a ratio, may have an empty unit); a unit followed at once by a '
         'letter, a digit, a slash, an underscore, a caret or a minus sign (partial_unit_token); and a numeral that is not a plain decimal number (an '
         'optional sign, digits, an optional exponent; literal_point_number_required). An XML tag (opening or closing) directly '
         'before the number is set aside before the comparator check, so that a bound written before inline markup '
         'is still seen and markup alone is not taken for a greater-than sign. Whatever the model selected, the '
         'exact bytes it selected stay in the record.\n'
         'Two more refusals protect the arithmetic: a numeral that shows a non-zero digit but converts to zero, and '
         'a converted value that is not finite, both numerical_model_range.\n'
         'Why: the model can pick a passage that is itself exact and still leave out the one character that makes '
         "the number a limit or a part of a larger number; the code's comment gives this reason. A point value is "
         'what the calculator can use; a bound or an approximation needs another route that keeps what it is. '
         'Nothing is repaired: the reader refuses and the call fails.\n'
         'Fixed numbers: the three windows (120, 40 and 8 bytes) are how far the reader looks around a selection; '
         "they decide nothing about the experiment and no Episode's choice turns on them. If a longer qualifier ('no "
         "more than') stood further than 120 bytes before a number, the reader would not see it.",
 'leads_to': (('literature/lessons/literature_perturbation_inputs/read_perturbation_inputs/the_reader_of_a_family_reads_every_number_from_the_bytes.py',
               'the reader of a family in general: the closed arguments, the callback that authorizes a source, the '
               'identity key of a measurement'),
              ('literature/lessons/evolutionary_history_evidence_literature_assay_inputs/read_assay_inputs/the_corrected_rate_reader_asks_for_six_operands_and_what_the_experiment_was.py',
               'the reader these checks belong to'))}
