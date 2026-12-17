LESSON = {'topic': 'The spread printed beside a value is read in separate parts (statistic, magnitude or interval, '
          'level, unit, what was repeated), each as a literal, and the parts must agree with the statistic '
          "before anything is converted to the parameter's unit",
 'use_when': 'reading a reported value with its spread from a document, where the spread may be a standard '
             'deviation, a standard error or a confidence interval, may carry its own unit, and must not be '
             'read as one or as another by guess',
 'files': ('task.py',),
 'says': 'The reader of a kinetic value reads its uncertainty part by part (_uncertainty). Four meanings are '
         'stated by the model with quotes: the statistic (sd, sem, ci, unspecified, unreported), how the '
         "spread's unit relates to the parameter's (same_as_parameter, explicit_unit, unknown), what was "
         'repeated (biological preparations, technical measurements, unspecified) and what the estimate '
         'summarizes (a fit to an averaged curve, a spread between fitted parameters, unknown). Three '
         'numbers are selected as literals: a magnitude, which must be a plain non-negative number (a limit '
         "or an 'about' before it is refused); an interval, which must be a printed bracketed pair '[a, b]' "
         "or '(a, b)' whose two numerals are exactly the spans selected, ordered, not cut from a longer "
         "number and not preceded by a qualifier such as '<' or 'about'; and a confidence level, which must "
         "be a printed percent strictly between 0 and 100, with no qualifier ('at least 95%' is refused), "
         'and becomes a probability (0.95). The count of repeats is read by its own reader.\n'
         'The parts must agree before anything is converted: a statistic of unreported holds no magnitude, '
         'interval or level; a ci may hold an interval and a level but no magnitude; any other statistic may '
         'hold a magnitude but neither interval nor level; otherwise the call is refused '
         "(source_uncertainty_representation_mismatch). The unit of the spread is the parameter's own "
         '(same_as_parameter) or a unit selected for the spread (explicit_unit); a unit selected for a '
         "spread that is said to be the parameter's own, and that differs from it, is refused, and a unit "
         'printed right after the spread must be the one chosen. A magnitude or the two ends of an interval '
         'are then converted with the same exact table as the parameter, so a spread of 0.5 mM beside a '
         'value in mM is kept as 500 uM; if a spread is given and its unit cannot be read, the converted '
         'spread is null with the reason source_uncertainty_unit_unavailable. The count enters the canonical '
         'uncertainty only when it is exact.\n'
         'Why it is built so: the statistic is stated with quotes and fixes which other parts may be '
         'present, so a spread cannot be taken for a different kind of spread; a reported spread or count is '
         'never turned into a covariance or into independence, and the repetition and estimate bases are '
         'kept beside the numbers.\n'
         'Fixed numbers: the percent scale of 100 and the open interval 0 to 100 for a level belong to what '
         'a percent confidence level is; no decision of an Episode turns on them.',
 'shows': 'from function_library.literature.evolutionary_history_evidence_literature_kinetic_inputs import '
          '_confidence, _interval\n'
          'from function_library.literature.evolutionary_history_evidence_literature_assay_inputs import '
          '_Sources\n'
          'from function_library.literature.evolutionary_history_evidence_literature_experimental_contracts '
          'import ExperimentalContractError\n'
          '\n'
          "SRC = 'source_' + 'a' * 24\n"
          '\n'
          'def sources(text):\n'
          "    data = {(SRC, 'original'): {'artifact_ref': 'artifact_' + 'b' * 24, 'content': "
          'text.encode()}}\n'
          '    return _Sources(lambda ref, rep: data[(ref, rep)])\n'
          '\n'
          'def witness(text, piece):\n'
          '    start = text.index(piece)\n'
          "    return {'source_ref': SRC, 'representation': 'original', 'start': start, 'end': start + "
          "len(piece), 'quote': piece}\n"
          '\n'
          'def interval(text, piece, lower, upper):\n'
          "    selection = {'witness': witness(text, piece), 'lower_start': piece.index(lower), 'lower_end': "
          'piece.index(lower) + len(lower),\n'
          "                 'upper_start': piece.rindex(upper), 'upper_end': piece.rindex(upper) + "
          'len(upper)}\n'
          '    try:\n'
          "        return _interval(selection, sources(text))['values']\n"
          '    except ExperimentalContractError as error:\n'
          "        return 'refused ' + error.args[0].split(':')[0]\n"
          '\n'
          'def level(text, piece):\n'
          '    try:\n'
          "        return _confidence(witness(text, piece), sources(text))['value']\n"
          '    except ExperimentalContractError as error:\n'
          "        return 'refused ' + error.args[0].split(':')[0]\n"
          '\n'
          "print(interval('95% CI [10, 14] uM', '[10, 14]', '10', '14'), level('the 95% CI', '95%'))\n"
          "print(interval('CI about [10, 14] uM', '[10, 14]', '10', '14'), level('at least 95% CI', '95%'))",
 'runs': 'python',
 'seen_in': (('literature/experimental_activity_evidence_literature_kinetic_inputs.py',
              'the same reader for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_measurement_comparison_inputs.py',
              'imports _interval and _confidence for the spreads printed beside compared measurements'),
             ('literature/evolutionary_history_evidence_literature_controlled_response_inputs.py',
              'imports _interval and _confidence for the spreads of controlled responses'),
             ('literature/evolutionary_history_evidence_literature_kinetic_calculations.py',
              'validate_kinetic_inputs closes the same uncertainty object the reader produces')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_kinetic_inputs/read_kinetic_inputs/a_reported_number_of_repeats_is_an_exact_sample_size_only_when_the_words_around_it_say_nothing_more.py',
               'the count of repeats, read by its own rules'),
              ('literature/lessons/evolutionary_history_evidence_literature_kinetic_calculations/validate_kinetic_inputs/the_input_of_the_kinetic_calculator_is_closed_and_every_unknown_is_a_stated_value_or_a_null_with_its_reason.py',
               'the closed uncertainty object these parts must make, which the calculator accepts'),
              ('literature/lessons/evolutionary_history_evidence_literature_controlled_response_inputs/finish_controlled_response_arm/a_reported_spread_is_read_with_its_meaning_and_kept_beside_the_arm_never_turned_into_a_variance.py',
               'the same parts read for a controlled response, which takes its interval and level readers '
               'from here and keeps the spread beside the arm'))}
