LESSON = {'topic': 'Reading one number from a selected span of marked-up text: a rate keeps a printed limit or an '
          'approximation, its spread, count and condition must be plain points, and a number that is part of '
          'an expression, an interval or a clipped token is refused',
 'use_when': 'reading a number a model selected by position out of text, where the number may be printed as '
             'a limit ("< 0.5", "at least 3") or as an approximation ("about 12") and the operand is a rate, '
             'but its error and its replicate count must be exact points to be used in later arithmetic',
 'files': ('task.py',),
 'shows': 'from function_library.literature.evolutionary_history_evidence_literature_rate_native_inputs '
          'import _number\n'
          'from function_library.literature.evolutionary_history_evidence_literature_assay_inputs import '
          '_Sources\n'
          'from function_library.literature.evolutionary_history_evidence_literature_experimental_contracts '
          'import ExperimentalContractError\n'
          '\n'
          'text = "<p>Rate was &lt; 0.5 umol/min for the mutant.</p>"\n'
          'data = {("s1", "original"): {"artifact_ref": "a1", "content": text.encode()}}\n'
          'sources = _Sources(lambda ref, rep: data[(ref, rep)])\n'
          'piece = "&lt; 0.5"\n'
          'start = text.index(piece)\n'
          'witness = {"source_ref": "s1", "representation": "original", "start": start, "end": start + '
          'len(piece)}\n'
          'first = piece.index("0.5")\n'
          'selection = {"witness": witness, "number_start": first, "number_end": first + 3}\n'
          'read = _number(selection, sources, "rate")\n'
          'assert (read["value"], read["relation"], read["approximate"]) == (0.5, "lt", False)\n'
          'try:\n'
          '    _number(selection, sources, "spread")\n'
          'except ExperimentalContractError as error:\n'
          '    assert error.args[0].startswith("plain_source_point_required")\n',
 'runs': 'python',
 'seen_in': (('literature/experimental_activity_evidence_literature_rate_native_inputs.py',
              'the same reader with one switch: approximate_point lets an approximate number stay a point '
              'for one caller (see the lesson on approximate numbers)'),
             ('literature/evolutionary_history_evidence_literature_kinetic_inputs.py',
              'reads rates, spreads and conditions with this reader, one role each'),
             ('literature/evolutionary_history_evidence_literature_optical_inputs.py',
              'a measured signal read with the rate role'),
             ('literature/evolutionary_history_evidence_literature_completion_time_inputs.py',
              'times read with the rate role; saved numbers checked with the same record check'),
             ('literature/evolutionary_history_evidence_literature_active_site_inputs.py',
              'rate and spread roles for each reported quantity'),
             ('literature/evolutionary_history_evidence_literature_product_partition_inputs.py',
              'uses the qualifier lists of this file and the same saved-number check'),
             ('literature/evolutionary_history_evidence_literature_amount_inputs.py',
              'reads an amount with the rate role'),
             ('literature/evolutionary_history_evidence_literature_measurement_comparison_inputs.py',
              'reads a compared measurement with the rate role'),
             ('literature/evolutionary_history_evidence_literature_controlled_response_inputs.py',
              'wraps this reader for its responses and conditions'),
             ('literature/evolutionary_history_evidence_literature_ion_discrimination_numbers.py',
              'a reader written for numbers that are estimates or limits, beside this one')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_assay_inputs/read_assay_inputs/a_printed_number_is_a_point_only_if_its_surroundings_say_so.py',
               'the same refusal of a clipped or qualified number in the reader of a corrected rate: there a '
               'limit is refused outright and here a rate may keep it'),
              ('literature/lessons/experimental_activity_evidence_literature_rate_domains/native_domain_trace/a_printed_limit_stays_a_limit_through_the_arithmetic.py',
               'what is done with a limit that this reader keeps'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_native_inputs/read_rate_source_inputs/the_text_beside_a_number_is_read_inside_the_number_s_own_field.py',
               'how the text before and after the number is found'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_native_inputs/read_rate_source_inputs/an_approximate_number_is_refused_unless_the_caller_says_it_is_an_axis_tick.py',
               'the one adjustment of this reader, which lets an approximate axis tick of a figure stay a '
               'point')),
 'says': 'One reader of a number is shared by many families; the caller names the role of the number: rate, '
         'spread or condition. The model gives a passage and the positions of the numeral inside it; the '
         'reader checks that the numeral is a plain decimal numeral, looks at the text around it in the '
         "source's own bytes, and gives back the exact token, its float, the relation (point, lt, le, gt, "
         'ge) and whether it was printed as approximate.\n'
         'The point of the design: a rate may truly be a limit or an approximation ("less than 0.5", "about '
         '12"), and then it is kept as such, with its relation and flag, instead of being refused or taken '
         'for a point. A spread, a count or a condition may not: an error or a count printed with a limit or '
         'an approximation is a separate operand from an approximately printed mean, and the error '
         'arithmetic that uses it takes only points. So for those roles any qualifier that was taken off the '
         'front of the number is refused with plain_source_point_required.\n'
         'What the reader does, in order. It refuses a numeral that is an operand of an expression (written '
         'next to a times, divide, plus or power sign, or followed by a power of ten); a unit denominator '
         'such as /min has no numeric operand next to it and passes. It takes off recognized qualifiers from '
         'the end of the text before the number, in whichever order they are printed ("about >" or "> '
         'about"): approximation words and signs, upper-limit words and signs, lower-limit words and signs. '
         'Two different comparators are refused as composite; a comparator that is negated ("not '
         'significantly <") is refused; an approximation word printed after the number is refused. It then '
         'checks what is left with the shared scalar guards, so that removing a qualifier exposes and does '
         'not hide a plus-or-minus marker, an interval, a relative spread, an "or less" or "or more" after '
         'the number, a detection limit with no type, or an uncertainty taken for a rate. It refuses a '
         'numeral whose neighbouring character shows that the selection cut it (a digit, sign, exponent or '
         'decimal point, a comma-grouped number; a full stop that ends a sentence is allowed), and a number '
         'that is one end of an interval or range (between, from, to, a dash between digits, a confidence '
         'interval).\n'
         'It refuses numbers that do not fit their role: a rate or a condition that is a percentage or a '
         'relative quantity (a retained fraction, a relative signal), a spread given as a relative error or '
         'percentage, and a count followed by a physical unit such as 5 mM (the guard that tells a count '
         'from a quantity; the caller turns it off where a unit follows by design, as in the amount of a '
         'unit definition). Last, the value must be a finite float, a numeral with a non-zero digit must not '
         'become zero as a float (numerical_model_range), and a spread must not be negative.\n'
         'What it passes over: a qualifier that is not on its lists ("up to", "over", "nearly") is not seen, '
         'so the number is read as a point. A qualifier can only be seen in the same field as the number '
         '(see the lesson on fields).\n'
         'Fixed numbers: none takes a decision of an Episode. The lists of qualifier words and signs, and of '
         'printed units that mark a physical quantity, are the closed vocabulary the guards use.'}
