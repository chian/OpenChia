LESSON = {'topic': 'A reported number of repeats is kept as an exact sample size only when the words around it say '
          'nothing more; a qualified, ranged, unreadable or non-positive count is kept as that and never '
          'becomes n',
 'use_when': 'reading how many repeats stand behind a reported value from running text, where the count may '
             "be digits or words and may be qualified ('at least three', 'about 3', 'between 3 and 5'), so "
             'that a later calculation uses a count only when the document states it exactly',
 'files': ('task.py',),
 'says': 'The uncertainty of a kinetic value may carry the count of its repeats. The model selects the '
         'numeral, in digits or as an English cardinal, with its position in a passage; the reader '
         '(_count_reading) looks at the words before and after it in its own table cell or paragraph and '
         "gives it one of five statuses. Exact: a positive whole number with nothing qualifying it ('n = 3', "
         "'three independent preparations'), relation point. Qualified: the number is there but is limited "
         "or approximate ('at least three' is ge, '3 or more' is ge, 'about 3' is point and approximate); "
         "where qualifiers disagree or their reach is unclear ('not fewer than 3') the relation is "
         "unresolved. Range or alternatives ('between 3 and 5', '3 to 5'): no value is kept. Unsupported: a "
         "literal the grammar does not know ('a dozen'): no value. Not positive: zero or a negative number, "
         'kept as read, with the reason positive_count_required. Each non-exact status has its own reason '
         '(exact_count_qualified, count_range_or_alternatives, unsupported_count_literal, '
         'positive_count_required) and keeps its notation (digits, English cardinal or unsupported). Only an '
         "exact count enters the operand's uncertainty as the count the calculation uses; every other "
         'reading stays in the saved reading with its status, relation, approximate flag and reason, and a '
         'parent that is handed the cell also receives the reported value of a qualified count apart from '
         'the exact one.\n'
         'What is refused outright, because the selection would change what the number is: a numeral cut '
         "from a longer number ('3' of '3.5', a hyphen or a point next to it, 'twenty' of 'twenty one'), a "
         "numeral next to other number words or followed by 'and a half' (partial_source_count_token); a "
         'numeral that is a measurement, followed by a unit or a percent sign or preceded by words for a '
         'fraction or a relative signal (source_number_unit_role_mismatch); a numeral preceded by a '
         'plus-minus sign or by SD or SEM (uncertainty_is_not_count); and a numeral inside an arithmetic '
         'expression (source_arithmetic_expression_unsupported). The cardinal grammar is one finite grammar '
         "of number words (zero up to 999,999,999, 'and' after 'hundred', a hyphen only between tens and "
         'units); it does not read an article or a noun as a number.\n'
         'Why it is built so: the code says that qualifications never become an exact sample n and that the '
         "cardinal grammar recognizes number words only, never article or noun meanings. A count that is 'at "
         "least three' is not three.\n"
         'Where else it is used: the readers of other families that print a count of repeats beside a value '
         'call the same function, so what a count means is decided in one place.\n'
         'Fixed numbers: the largest cardinal the grammar reads is 999,999,999; a count of repeats never '
         'comes near it, and no decision of an Episode turns on it.',
 'shows': 'from function_library.literature.evolutionary_history_evidence_literature_kinetic_inputs import '
          '_count_reading\n'
          'from function_library.literature.evolutionary_history_evidence_literature_assay_inputs import '
          '_Sources\n'
          'from function_library.literature.evolutionary_history_evidence_literature_experimental_contracts '
          'import ExperimentalContractError\n'
          '\n'
          "SRC = 'source_' + 'a' * 24\n"
          '\n'
          'def read(text, numeral):\n'
          "    data = {(SRC, 'original'): {'artifact_ref': 'artifact_' + 'b' * 24, 'content': "
          'text.encode()}}\n'
          '    start = text.index(numeral)\n'
          "    selection = {'witness': {'source_ref': SRC, 'representation': 'original', 'start': 0, 'end': "
          "len(text.encode()), 'quote': text},\n"
          "                 'number_start': start, 'number_end': start + len(numeral)}\n"
          '    try:\n'
          '        got = _count_reading(selection, _Sources(lambda ref, rep: data[(ref, rep)]))\n'
          '    except ExperimentalContractError as error:\n'
          "        return 'refused ' + error.args[0].split(':')[0]\n"
          "    return got['status'], got['value'], got['relation']\n"
          '\n'
          "print(read('measured in three independent preparations', 'three'))\n"
          "print(read('at least three preparations', 'three'))\n"
          "print(read('between 3 and 5 preparations', '3'))\n"
          "print(read('a dozen preparations', 'dozen'))\n"
          "print(read('3.5 preparations', '3'))",
 'runs': 'python',
 'seen_in': (('literature/experimental_activity_evidence_literature_kinetic_inputs.py',
              'the same reader for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_kinetic_summary_precision_inputs.py',
              'imports _count_reading and _cardinal_count for the count of the one summary it reads'),
             ('literature/evolutionary_history_evidence_literature_measurement_comparison_inputs.py',
              'imports _count_reading for the counts printed beside compared measurements'),
             ('literature/evolutionary_history_evidence_literature_controlled_response_inputs.py',
              'imports _count_reading and _cardinal_count for the counts of controlled responses')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_assay_inputs/read_assay_inputs/a_printed_number_is_a_point_only_if_its_surroundings_say_so.py',
               'the same refusal of a selection that cuts a number short, for a measured number'),
              ('literature/lessons/evolutionary_history_evidence_literature_kinetic_inputs/read_kinetic_inputs/the_spread_printed_beside_a_value_is_read_in_parts_each_as_a_literal_and_the_parts_must_agree_before_anything_is_converted.py',
               "how the rest of a value's uncertainty (its statistic, magnitude, interval and level) is read "
               'beside the count'),
              ('literature/lessons/evolutionary_history_evidence_literature_kinetic_summary_precision_calculations/populate_kinetic_summary_precision/the_precision_of_one_reported_mean_keeps_three_counts_apart_and_what_the_source_supports_beside_what_is_stipulated.py',
               "where only an exact count can give a mean's variance, with three counts kept apart"))}
