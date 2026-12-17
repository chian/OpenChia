LESSON = {'topic': 'The reader of a kinetic comparison: the model selects where each value, its unit and its meaning '
          'are; code converts the unit by an exact table, leaves an unreadable value empty with its reason, '
          'and refuses a selection that cuts a token or contradicts what is printed beside the number',
 'use_when': 'reading two reported values of an enzyme kinetic parameter (Km, kcat or catalytic efficiency) '
             'from a paper, where the unit may sit in a table header away from the number, a value may be a '
             'limit or approximate, and the units of the values must be made comparable without a model '
             'typing any number',
 'files': ('task.py',),
 'with': ('kinetic_arguments_schema',),
 'says': 'read_kinetic_inputs(selection, read_source=) reads from the exact bytes of one source and gives '
         "the calculator's inputs together with everything it kept (the quotes, the selectors, the reading "
         'of each unit and spread, the reasons a value is unavailable) and the sources it touched. It does '
         'no acquisition, no scoring and no model call; the caller authorizes each read through read_source. '
         'Exact quotes establish custody of the words, not that the meaning given to them is right or that a '
         'kinetic observation model applies, so every stated meaning keeps its own quotes. The pattern '
         'lessons for the reader and for the request form say why a number is never typed; this lesson says '
         'what is particular to the kinetic family.\n'
         'The form the model fills (kinetic_arguments_schema) is closed and has two operands, each null when '
         'the source reports no value, and five meanings of the comparison. An operand holds: the parameter '
         'kind, as a meaning with quotes; the four subject literals and seven context literals, each a quote '
         'or null; an optional quote naming the physical observation the value came from; the measurement, '
         'which is a number selector and a unit quote (the unit is selected apart from the number, so it may '
         'be a column header); the qualification of the value (reported_point, source_qualified_approximate, '
         'unknown, conflicting); and the uncertainty selectors. The offsets of a quoted passage are bytes of '
         "the source, while the numeral's two positions are characters inside that quote; the two differ as "
         'soon as the text holds a character such as the plus-minus sign. A meaning needs one quote, two '
         "different quotes for 'conflicting', and none for 'unknown'.\n"
         "How a value is read. The numeral is read as a literal, and a comparator before it ('>', 'at most') "
         "makes it a limit with its relation and 'about' makes it approximate; a numeral cut from a longer "
         'number, a number inside an arithmetic expression, a range, a percent in place of a rate, or one '
         "that is a count of experiments ('n = 12', '12 experiments') is refused. The unit quote must be the "
         "whole unit token of its field (a selection that cuts 'mM' down to 'M' is refused as "
         'partial_source_kinetic_unit). It is read through a table of spellings for the kind: Km in M, mM, '
         'uM or nM becomes uM; kcat written per minute or per second, in several spellings, becomes per '
         'minute; catalytic efficiency written with a concentration and a time in either order becomes per '
         'uM per minute; the scales are exact fractions (a thousand for each step of concentration, sixty '
         'for a second). If a unit is also printed right after the number it must be the same unit as the '
         'selected one, or the call is refused (source_kinetic_unit_mismatch).\n'
         'What is left empty rather than refused. A whole, well-formed selection that says less than the '
         'calculator needs gives an operand that is unavailable with its reason, so the rest of the '
         'comparison is still read: a unit the table does not know (per hour) is '
         'unsupported_source_kinetic_unit, a number with no unit is source_kinetic_unit_unreported, a '
         'qualification of unknown or conflicting makes the operand missing or conflicting, and a parameter '
         'kind of unknown or conflicting drops the operand to null with its reason; no operand at all is '
         "source_measurement_unreported. The canonical operand has origin 'calculated' when the unit was "
         "scaled, 'reported' when it was not, and 'synthetic' for a synthetic fixture. Its measurement id is "
         'made from where the number lies in the source, and its physical measurement id from the quote '
         'naming the physical observation, or null when none was given. The reader ends by running the '
         "calculator's input validator, so what it returns is what the calculator accepts.\n"
         'Why it is built so: a number is exactly what the document prints, in the unit it was printed in, '
         'converted by a table anyone can read; a selection that cut a token or disagrees with the print is '
         'refused instead of repaired, and what the document does not say stays unknown rather than being '
         'guessed.\n'
         'Fixed numbers: the unit scales are equivalences, and a spelling the table does not know is made '
         'unavailable, never converted by guess. No decision of an Episode turns on them.',
 'shows': 'from function_library.literature.evolutionary_history_evidence_literature_kinetic_inputs import '
          'read_kinetic_inputs\n'
          'from function_library.literature.evolutionary_history_evidence_literature_experimental_contracts '
          'import ExperimentalContractError\n'
          '\n'
          "SRC = 'source_' + 'a' * 24\n"
          "TEXT = 'Km of the wild type was 12 \\u00b1 0.5 mM (n = 3).'\n"
          "DATA = {(SRC, 'original'): {'artifact_ref': 'artifact_' + 'b' * 24, 'content': TEXT.encode()}}\n"
          '\n'
          'def span(piece):\n'
          '    start = len(TEXT[:TEXT.index(piece)].encode())\n'
          "    return {'source_ref': SRC, 'representation': 'original', 'start': start, 'end': start + "
          "len(piece.encode()), 'quote': piece}\n"
          '\n'
          'def numeral(piece):\n'
          '    start = TEXT.index(piece)\n'
          "    return {'witness': span(TEXT), 'number_start': start, 'number_end': start + len(piece)}\n"
          '\n'
          'def meaning(value, *pieces):\n'
          "    return {'value': value, 'witnesses': [span(p) for p in pieces]}\n"
          '\n'
          'def operand(unit_piece):\n'
          "    uncertainty = {'statistic': meaning('sd', '\\u00b1 0.5'), 'magnitude': numeral('0.5'), "
          "'interval': None, 'unit': None,\n"
          "                   'unit_relationship': meaning('same_as_parameter', 'mM'), 'confidence_level': "
          "None, 'count': numeral('3'),\n"
          "                   'repetition_basis': meaning('unspecified'), 'estimate_basis': "
          "meaning('unknown')}\n"
          "    return {'parameter_kind': meaning('Km', 'Km'), 'subject': {k: None for k in ('organism', "
          "'genotype', 'molecule', 'construct')},\n"
          "            'context': {k: None for k in ('substrate', 'preparation', 'experiment', "
          "'experimental_system', 'conditions', 'endpoint', 'normalization')},\n"
          "            'measurement_identity': None, 'measurement': {'number': numeral('12'), 'unit': "
          'span(unit_piece)},\n'
          "            'qualification': meaning('reported_point', 'was 12'), 'uncertainty': uncertainty}\n"
          '\n'
          "unknown = meaning('unknown')\n"
          "selection = {'version': 'a105_kinetic_source_selection', 'source_ref': SRC, 'source_kind': "
          "'primary_source',\n"
          "             'numerator': operand('mM'), 'denominator': None,\n"
          "             'comparison': {k: unknown for k in ('subject_relationship', "
          "'parameter_definition_relationship',\n"
          "                            'substrate_arrangement', 'comparison_scope', "
          "'nonintended_conditions_relationship')}}\n"
          'read = lambda ref, rep: DATA[(ref, rep)]\n'
          'out = read_kinetic_inputs(selection, read_source=read)\n'
          "n = out['calculation_inputs']['numerator']\n"
          "print(n['value'], n['unit'], n['origin'], n['uncertainty']['magnitude'], "
          "n['uncertainty']['count'])\n"
          "print(out['calculation_inputs']['denominator'], out['input_unavailable_reasons']['denominator'])\n"
          'try:\n'
          "    read_kinetic_inputs(dict(selection, numerator=operand('M')), read_source=read)\n"
          'except ExperimentalContractError as error:\n'
          "    print('refused:', error.args[0].split(':')[0])",
 'runs': 'python',
 'seen_in': (('literature/experimental_activity_evidence_literature_kinetic_inputs.py',
              'the same reader for the other kind of evidence; only the import of the contract error '
              'differs'),
             ('literature/evolutionary_history_evidence_literature_rate_native_inputs.py',
              '_number reads each numeral with its limit and approximation, and _field_contexts bounds the '
              'neighbouring text to the table cell or paragraph'),
             ('literature/evolutionary_history_evidence_literature_kinetic_storage.py',
              'populate calls this reader with a read_source that authorizes each source'),
             ('literature/evolutionary_history_evidence_literature_compiled_assay_inputs.py',
              'reuses the unit tables (_UNIT_TABLES, _normalize) and, as read_spread, the number reader this '
              'one imports')),
 'leads_to': (('literature/lessons/literature_perturbation_inputs/read_perturbation_inputs/the_reader_of_a_family_reads_every_number_from_the_bytes.py',
               'the reader of a family in general, and why no number is typed'),
              ('literature/lessons/literature_perturbation_inputs/perturbation_population_schema/the_request_form_of_a_reader_has_no_field_for_a_number.py',
               'why the form holds quotes, positions and meanings and no field for a number'),
              ('literature/lessons/evolutionary_history_evidence_literature_assay_inputs/read_assay_inputs/a_printed_number_is_a_point_only_if_its_surroundings_say_so.py',
               "the same guard on a selected number's neighbouring text in another family"),
              ('literature/lessons/evolutionary_history_evidence_literature_kinetic_calculations/validate_kinetic_inputs/the_input_of_the_kinetic_calculator_is_closed_and_every_unknown_is_a_stated_value_or_a_null_with_its_reason.py',
               "the shape this reader's output must have, which the reader checks itself before returning"),
              ('literature/lessons/evolutionary_history_evidence_literature_kinetic_inputs/read_kinetic_inputs/the_spread_printed_beside_a_value_is_read_in_parts_each_as_a_literal_and_the_parts_must_agree_before_anything_is_converted.py',
               'how the spread selectors of an operand are read in parts and must agree with the statistic '
               'before anything is converted'))}
