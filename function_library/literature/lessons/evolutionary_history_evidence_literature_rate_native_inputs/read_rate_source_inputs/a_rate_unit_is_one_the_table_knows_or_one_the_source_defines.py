LESSON = {'topic': 'A rate unit is converted only from a closed table of spellings, a unit the source defines for '
          'itself (U/mg) only through the definition the source prints, and the unit printed beside a number '
          'must be the unit selected',
 'use_when': 'converting reported rates (amount per minute, concentration per minute, per minute, amount per '
             'minute per mg, activity in units per mg) to a base unit, so that nothing is converted by a '
             'guess about what a unit means, and a unit that cannot be converted leaves a value empty with '
             'its reason',
 'files': ('task.py',),
 'shows': 'from fractions import Fraction\n'
          'from function_library.literature.evolutionary_history_evidence_literature_rate_native_inputs '
          'import _plain_unit\n'
          '\n'
          'assert _plain_unit("\\u00b5mol min\\u22121 mg\\u22121") == ("umol/min/mg", Fraction(1))\n'
          'assert _plain_unit("nM/min") == ("uM/min", Fraction(1, 1000))\n'
          'assert _plain_unit("s-1") == ("per_min", Fraction(60))\n'
          'assert _plain_unit("U/mg") is None\n',
 'runs': 'python',
 'seen_in': (('literature/experimental_activity_evidence_literature_rate_native_inputs.py',
              'the same functions'),
             ('literature/evolutionary_history_evidence_literature_experimental_contracts.py',
              'the table of units: each has a dimension and an exact multiplier into the base unit of that '
              'dimension'),
             ('literature/evolutionary_history_evidence_literature_partner_defined_units.py',
              'the reader of a source-defined unit, with its definition and its conversion, for the other '
              'consumers of a defined unit'),
             ('literature/evolutionary_history_evidence_literature_partner_source_fields.py',
              'the shared reader of a plain rate unit and of a printed spread unit, with the same rules for '
              'a whole unit token'),
             ('literature/evolutionary_history_evidence_literature_rate_domains.py',
              'uses the same scale when an operand becomes an interval'),
             ('literature/evolutionary_history_evidence_literature_measurement_comparison_inputs.py',
              'uses this unit reader and the check of the printed unit'),
             ('literature/evolutionary_history_evidence_literature_controlled_response_inputs.py',
              'uses this unit reader and the check of the printed unit')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_rate_native_inputs/read_rate_source_inputs/only_a_rate_may_be_a_limit_or_approximate_its_spread_and_count_must_be_plain_points.py',
               'the number the unit belongs to, and what the reader refuses in the text around it'),
              ('literature/lessons/evolutionary_history_evidence_literature_partner_source_fields/read_source_rate_unit/a_printed_unit_is_one_whole_token_from_a_closed_table_converted_by_an_exact_scale_and_a_unit_with_no_fixed_size_only_through_its_printed_definition.py',
               'the shared readers this reading mirrors: the shared closed table, the full reading of a '
               'defined unit, and the check of a saved unit')),
 'says': 'A rate is only worth working with when its unit is certain, and a unit is certain in two cases: it '
         'is a spelling the table lists, or the source itself says what it means.\n'
         'The table. The unit text has tags and spaces removed, the two micro signs written as u, a '
         'superscript minus and one written as -1. It is then looked up in a closed list: the units of the '
         'table (umol/min, nmol/min, mmol/min, uM/min, nM/min, per_min, per_s, umol/min/mg, nmol/min/mg), '
         'the spellings with a negative power (umol min-1, umol min-1 mg-1, uM min-1, min-1, s-1, 1/min, per '
         "min) and nothing else. A hit gives the base unit of the unit's dimension and an exact multiplier "
         '(nM is 0.001 of uM; per second is 60 per minute). Amount per minute and concentration per minute '
         'are different dimensions and a conversion between them is never made. This reader refuses only a '
         'spread whose unit is of another dimension than its rate (incompatible_rate_dimensions); the '
         'calculator that takes the rows gives two arms of different dimensions no difference or ratio, with '
         'the same reason.\n'
         'A unit not on the list is not refused. The unit is kept as selected and marked unavailable, with '
         'the reason unsupported_source_rate_unit, and the value of its row stays empty. The exception is '
         'the text U/mg: units of activity have no universal size, so it is marked unavailable with the '
         "reason source_defined_unit_definition_required, until the model selects the source's own "
         'definition. That selection is a unit quote of U/mg and, with it, the sentence that defines it (it '
         'begins "one unit was defined as" or "one unit was equivalent to"), the clause inside it that holds '
         'the amount, the amount (a number selector, read as a plain point), its amount unit (pmol, nmol or '
         'umol), the entity of the definition, the time unit (minute or second), and the endpoint. The '
         'endpoint the definition names must be the endpoint quote of the same arm, the entity must be the '
         'endpoint\'s entity, and the pieces must follow each other inside the clause with only "of" after '
         'the amount unit and "per" (optionally after oxidized, reduced or formed) before the time unit. The '
         'size of one unit is read from that, and the unit is then umol per minute per mg.\n'
         'A unit quote is also refused when it is only part of a longer unit: a letter, underscore, micro '
         'sign, slash, superscript or power sign just before it, a continuation just after it, or "per" '
         'after it (partial_source_rate_unit; defined_unit_partial_rate_unit for the unit quote of a '
         'definition).\n'
         'The unit beside the number. When a supported unit is printed right after the number in the same '
         'field, it must be the selected unit with the same multiplier, and a printed U/mg needs a '
         'source-defined selection; otherwise the call is refused (source_spread_unit_mismatch, or '
         'source_defined_unit_definition_required). This catches a unit quote chosen from somewhere else in '
         'the document. When nothing printed follows, the selected unit stands. A spread with no unit of its '
         'own takes the unit of the rate.\n'
         'Why so: a unit of activity "deliberately" has no universal conversion in the library\'s reader of '
         'defined units, and the table says in its own comment that concentration per time and amount per '
         'time have different dimensions on purpose.\n'
         'Fixed numbers: none takes a decision of an Episode. The multipliers are exact equivalences of '
         'units, the factor one million turns the pmol of a definition into umol, and sixty turns seconds '
         'into minutes.'}
