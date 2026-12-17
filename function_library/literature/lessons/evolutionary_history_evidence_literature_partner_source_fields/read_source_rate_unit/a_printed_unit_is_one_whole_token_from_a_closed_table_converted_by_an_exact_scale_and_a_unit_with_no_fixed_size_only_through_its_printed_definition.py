LESSON = {'topic': 'A printed unit is one whole token from a closed table of spellings, converted only by an exact '
          'scale; a unit printed beside a number may not contradict the one selected; a unit with no fixed '
          'size is converted only through the definition the source prints, and a saved unit is checked by '
          'working it out again',
 'use_when': 'reading the unit of a number a source prints (a specific activity per mg, a rate per minute or '
             'second, a concentration, a fold ratio, a unit of enzyme activity such as U/mg) and converting '
             'it to a base unit, where a unit cut out of a longer one, split over two table cells, guessed, '
             "contradicted by what is printed beside the number, or borrowed from another paper's definition "
             'would make the number wrong by a factor',
 'files': ('task.py',),
 'with': ('validate_source_spread_unit', 'convert_source_number'),
 'says': 'Point. A unit is read by code from the span the Episode selected, as one whole printed token '
         'looked up in a closed table of spellings, and converted only by the exact scale the table gives; a '
         'spelling not on the table is refused, never converted by guess. What is printed right beside the '
         'number may not contradict the unit selected for it. A unit whose size differs from paper to paper '
         '(U/mg) is on no table: it is converted only through the definition the paper prints, every part of '
         'which the Episode selects as a span and code checks and computes from, and no field of any form '
         'takes a scale.\n'
         'How a unit is read, the same in every reader. The text is made plain (tags removed, entities '
         'decoded, blanks removed, both micro signs and the Greek mu written u, superscript minus and one '
         'written -1, the caret dropped) and looked up. A unit that is a piece of a longer one is refused '
         '(partial_source_rate_unit): a letter, underscore, micro sign, slash, superscript or caret just '
         'before it, or after it a letter, digit, slash, underscore, power or percent sign, or a blank '
         "followed by a slash, a power, or letters carrying a power of minus one; so 'min' selected out of "
         "'kcat/min' is not a unit. A unit selected across two table fields is refused, so 'nmol/min' in one "
         "cell and '/mg' in the next is never one unit, and the look beside a unit stops at its table "
         'field.\n'
         'The tables differ by reader, each holding the units its quantities come in. read_source_rate_unit: '
         'pmol/min/mg (nmol/min/mg times 1000, umol/min/mg times 1,000,000), per_min (per_s times 60) and '
         'uM/min (nM/min times 0.001), each also in the negative-power spellings (umol min-1 mg-1, min-1, '
         "s-1, 1/min, per min, uM min-1); amounts per minute without 'per mg', mM/min and U/mg are not on "
         "it. It assigns no denominator: what 'per mg' is counted against stays the Episode's selection. "
         'read_ion_unit: per_s (s-1, 1/s, per_s), per_min (min-1, 1/min, per_min; scale 1/60 to a rate per '
         'second), ions_per_s (ion/s, ions/s, ion/sec, ions/second) and dimensionless (fold, -fold, '
         'dimensionless), the scale held as an exact fraction; an unknown spelling is '
         'unsupported_source_unit, which its caller turns into an unavailable cell. The paragraph readers '
         'hold their units inside their sentence grammar: umol or nmol per minute per mg into umol/min/mg, '
         'and uM, nM, mM into uM (nM 0.001, mM 1000). The record of reported rates and the reader of the '
         'rate family keep tables of their own.\n'
         'A unit printed beside the number. A unit may be selected from somewhere else (a column heading, a '
         'legend), so a number with nothing printed beside it keeps the unit selected. What is printed '
         'directly after the numeral, inside its field, may not contradict it. validate_source_spread_unit, '
         'for a spread: a supported rate unit printed there must be the saved one with the saved multiplier '
         '(source_spread_unit_mismatch), and text that starts like a rate unit but is not supported is '
         'refused (unsupported_explicit_spread_unit). check_explicit_unit, for a rate or ratio of ions, '
         'applies the same rule to its own quantities and goes further: after a plus-or-minus it reads the '
         "spread's own numeral (which must be a plain non-negative absolute value: no relation, no "
         "approximation, no percent, CV or RSD) and looks for the unit after that; '-fold' is allowed only "
         'where a ratio is expected; a ratio carries no rate unit, and a rate whose selected unit is '
         'dimensionless is refused; a percent, a temperature, a mass, an amount, a volume, a length, a molar '
         'concentration, a time word, a count or an ion count printed after the number, or a current, '
         'voltage or conductance, is refused when a ratio is expected or when it is not the selected rate '
         'unit (source_number_unit_role_mismatch).\n'
         'Converting. convert_source_number multiplies the exact decimal token (raw_number) by the exact '
         'multiplier and rounds once, so 0.3 nmol is exactly 300 pmol, after checking that both records '
         "still say what they were read as (the token's float is the saved value; the raw unit parses to the "
         'saved unit and multiplier). The ion reader keeps the value and the scale as fractions.\n'
         'A unit the paper defines for itself. read_defined_rate_unit reads U/mg (blanks aside; a longer '
         "unit or 'per' after it is refused) only through the paper's definition, nominated in "
         'defined_rate_unit_schema as eight parts: the sentence (bridge), the clause, the amount as a number '
         "selector, the amount unit, the time unit, the endpoint, the endpoint's entity and the definition's "
         'entity. Every part is found again in the bytes, and the amount is read with read_source_number in '
         'the role condition, so it must be a plain positive point. The endpoint the definition names must '
         'be, span for span, the endpoint the caller passes for the arm whose number is converted, and the '
         "entity in the clause must be the endpoint's entity (whole words, compared after Unicode "
         'compatibility normalisation): a definition written for another substance or another endpoint '
         'cannot be borrowed, and a missing endpoint is refused (defined_unit_endpoint_required). The parts '
         'must sit in place: the clause inside the sentence, and amount, amount unit (pmol, nmol, umol), '
         "entity and time unit (min, minute, s, second) in that order with nothing between but 'of' after "
         "the amount unit and 'per' (optionally after oxidized, reduced or formed) before the time unit; the "
         "code's comment gives the reason: exact gaps by position keep a token repeated in another branch of "
         "a definition for several endpoints from being selected in its place. The sentence must open 'one "
         "unit was defined as' or 'one unit was equivalent to', may name 'the oxidation, reduction or "
         "formation of' once, and every branch of it (split at commas and 'or') must be a whole clause of "
         'that shape, with the selected clause one of them; it must not begin inside a word nor stop before '
         'a continuation of itself. The scale is computed, amount times 1, 1000 or 1,000,000 times 1 or 60, '
         "into pmol/min/mg. The module's docstring says what this establishes: the bytes and the lexical "
         "structure of the relationship; that the definition belongs to the experiment stays the Episode's "
         'interpretation, which the tie to the endpoint narrows. Where no definition is selected the number '
         'is not converted: the reader of quoted rates keeps the U/mg text with the reason '
         'source_defined_unit_definition_required. A definition in any other wording is refused '
         '(defined_unit_bridge_unsupported): the phrase lists are what this reader can compute a scale from '
         "exactly, not a test of what a definition is, which stays the Episode's reading; the reader of "
         'measurement comparisons catches that one refusal and accepts one more shape. '
         'parsed_defined_rate_unit_schema is the saved form of the unit, each part with the artifact it was '
         'read from.\n'
         'The check of a saved unit, and where it lives. The copies for evolutionary history add four '
         'functions. convert_defined_source_number works the scale out again from the saved definition and '
         'refuses a stored multiplier that differs (defined_unit_conversion_mismatch), so an edited record '
         'does not convert. validate_defined_spread_unit reads the spread and the defined unit again from '
         'their saved spans and requires both to equal what was saved; a U/mg printed beside a spread then '
         'needs a unit that carries its definition (defined_unit_spread_definition_required), since U/mg has '
         'no size without one, and a unit of activity it cannot read (U, mU, units) is refused; with a '
         'defined unit, a plain rate unit printed beside the spread must come to the same canonical unit and '
         'multiplier (source_spread_unit_mismatch); a unit with no definition gets the plain check of '
         'validate_source_spread_unit. In the library only validate_defined_spread_unit calls one of these '
         '(validate_source_spread_unit), and read_defined_rate_unit itself is called only by '
         'validate_defined_spread_unit. The copies for experimental activity have neither pair; there, as '
         'here, the reader of quoted rates keeps its own near copy of the defined-unit reading and takes '
         '_definition_scale and _definition_selection from the module to work a saved unit out again.\n'
         'Which to use. A closed table where a unit has one size everywhere; the printed definition where '
         'its size is set by each paper; a table of spellings that converts nothing (the readers of some '
         'other families) where every number is to stay in the unit printed. Check what is printed beside a '
         'number whenever its unit was selected from elsewhere.\n'
         'Fixed numbers: 1000, 1,000,000, 60, 1/60 and 0.001 are the exact sizes of units; the tables and '
         'word lists are the closed vocabulary the readers can read exactly. None takes a decision of an '
         'Episode.',
 'shows': 'from function_library.literature.evolutionary_history_evidence_literature_assay_inputs import '
          '_Sources\n'
          'from function_library.literature.evolutionary_history_evidence_literature_experimental_contracts '
          'import ExperimentalContractError\n'
          'from function_library.literature.evolutionary_history_evidence_literature_partner_source_fields '
          'import (\n'
          '    convert_source_number, read_source_number, read_source_rate_unit, '
          'validate_source_spread_unit)\n'
          'from '
          'function_library.literature.evolutionary_history_evidence_literature_ion_discrimination_numbers '
          'import (\n'
          '    check_explicit_unit, read_ion_number, read_ion_unit)\n'
          'from function_library.literature.evolutionary_history_evidence_literature_partner_defined_units '
          'import (\n'
          '    convert_defined_source_number, read_defined_rate_unit)\n'
          '\n'
          'def code(call):\n'
          '    try:\n'
          '        return call()\n'
          '    except ExperimentalContractError as error:\n'
          '        return error.code\n'
          '\n'
          'def at(text, piece, inside=None):\n'
          '    i = text.index(inside) + inside.index(piece) if inside else text.index(piece)\n'
          '    start = len(text[:i].encode())\n'
          "    return {'source_ref': 's1', 'representation': 'original', 'start': start, 'end': start + "
          'len(piece.encode())}\n'
          '\n'
          'def sources(text):\n'
          "    return _Sources(lambda ref, representation: {'artifact_ref': 'a1', 'content': "
          'text.encode()})\n'
          '\n'
          'def unit(text, printed):\n'
          '    found = code(lambda: read_source_rate_unit(at(text, printed), sources=sources(text)))\n'
          "    return found if isinstance(found, str) else (found['canonical_unit'], found['multiplier'])\n"
          '\n'
          "assert unit('<td>nmol/min/mg</td>', 'nmol/min/mg') == ('pmol/min/mg', 1000)\n"
          "assert unit('<td>s<sup>-1</sup></td>', 's<sup>-1</sup>') == ('per_min', 60)\n"
          "assert unit('<td>mM/min</td>', 'mM/min') == 'unsupported_source_rate_unit'\n"
          "assert unit('<td>kcat/min</td>', 'min') == 'partial_source_rate_unit'\n"
          "assert unit('<td>nmol/min</td><td>/mg</td>', 'nmol/min') == 'unsupported_source_rate_unit'\n"
          '\n'
          "text = 'Activity was 4.0 +/- 0.3 nmol/min/mg in the mutant; the wild type was 2.0 umol/min/mg.'\n"
          "spread = read_source_number({'witness': at(text, '0.3'), 'number_start': 0, 'number_end': 3},\n"
          "                            sources=sources(text), role='spread')\n"
          "nmol = read_source_rate_unit(at(text, 'nmol/min/mg'), sources=sources(text))\n"
          "umol = read_source_rate_unit(at(text, 'umol/min/mg'), sources=sources(text))\n"
          'assert convert_source_number(spread, nmol) == 300.0\n'
          'assert validate_source_spread_unit(spread, nmol, sources=sources(text)) is None\n'
          'assert code(lambda: validate_source_spread_unit(spread, umol, sources=sources(text))) == '
          "'source_spread_unit_mismatch'\n"
          '\n'
          "table = 'unit s-1 | rate 12 % of control'\n"
          "rate = read_ion_number({'witness': at(table, '12'), 'number_start': 0, 'number_end': 2}, "
          'sources=sources(table))\n'
          "per_second = read_ion_unit(at(table, 's-1'), sources=sources(table))\n"
          'assert code(lambda: check_explicit_unit(rate, per_second, sources=sources(table), '
          "dimensionless=False)) == 'source_number_unit_role_mismatch'\n"
          '\n'
          "paper = ('One unit was defined as 1 umol of NADH oxidized per min. '\n"
          "         'NADH oxidation was followed at 340 nm. Specific activity was 3 U/mg.')\n"
          "clause = '1 umol of NADH oxidized per min'\n"
          "selection = {'kind': 'source_defined_rate_unit', 'witness': at(paper, 'U/mg'), 'definition': {\n"
          "    'bridge': at(paper, 'One unit was defined as 1 umol of NADH oxidized per min.'), 'clause': "
          'at(paper, clause),\n'
          "    'amount': {'witness': at(paper, '1', clause), 'number_start': 0, 'number_end': 1},\n"
          "    'amount_unit': at(paper, 'umol', clause), 'time_unit': at(paper, 'min', clause),\n"
          "    'endpoint': at(paper, 'NADH oxidation'), 'endpoint_entity': at(paper, 'NADH', 'NADH "
          "oxidation'),\n"
          "    'definition_entity': at(paper, 'NADH', clause)}}\n"
          "defined = read_defined_rate_unit(selection, sources=sources(paper), endpoint=at(paper, 'NADH "
          "oxidation'))\n"
          "assert (defined['canonical_unit'], defined['multiplier']) == ('pmol/min/mg', 1000000.0)\n"
          "number = read_source_number({'witness': at(paper, '3', 'was 3 U/mg'), 'number_start': 0, "
          "'number_end': 1},\n"
          "                            sources=sources(paper), role='rate')\n"
          'assert convert_defined_source_number(number, defined) == 3000000.0\n'
          "assert code(lambda: convert_defined_source_number(number, {**defined, 'multiplier': 5.0})) == "
          "'defined_unit_conversion_mismatch'\n"
          'assert code(lambda: read_defined_rate_unit(selection, sources=sources(paper),\n'
          "                                           endpoint=at(paper, 'Specific activity'))) == "
          "'defined_unit_endpoint_mismatch'\n",
 'runs': 'python',
 'seen_in': (('literature/evolutionary_history_evidence_literature_partner_source_fields.py',
              'read_source_rate_unit with _rate_unit (the closed table and its scales) and '
              '_unit_continuation (a unit that goes on); validate_source_spread_unit and '
              "convert_source_number, the check of a printed spread's unit and the exact conversion"),
             ('literature/experimental_activity_evidence_literature_partner_source_fields.py',
              'the same reading of a unit, without validate_source_spread_unit and convert_source_number'),
             ('literature/evolutionary_history_evidence_literature_partner_defined_units.py',
              'read_defined_rate_unit, the two forms, _definition_scale (placement, sentence shape and '
              'computed scale), and the checks of a saved unit: convert_defined_source_number and '
              'validate_defined_spread_unit; the reader of a controlled response offers '
              "defined_rate_unit_schema beside a printed unit (UnitSelection) and checks a definition's "
              "scale with _definition_scale, and the delivery of a rate's meaning carries "
              'parsed_defined_rate_unit_schema as the saved form of the unit'),
             ('literature/experimental_activity_evidence_literature_partner_defined_units.py',
              'the same reading of a defined unit and the same forms, without the two checks of a saved '
              'unit'),
             ('literature/evolutionary_history_evidence_literature_ion_discrimination_numbers.py',
              'read_ion_unit (its table, scales as fractions) and check_explicit_unit (the unit beside a '
              'rate or a ratio, through a plus-or-minus)'),
             ('literature/experimental_activity_evidence_literature_ion_discrimination_numbers.py',
              'the same code for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_prose_reader.py',
              '_unit: the two units of the paragraph grammar, each a small table with exact factors'),
             ('literature/experimental_activity_evidence_literature_prose_reader.py',
              'the same code for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_html_quantity_reader.py',
              "the Km's concentration units and their factors, inside the grammar"),
             ('literature/experimental_activity_evidence_literature_html_quantity_reader.py',
              'the same code for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_rate_native_inputs.py',
              'the reader of quoted rates: its own table, its near copy of the defined-unit reading, and the '
              'reason given when U/mg has no definition selected'),
             ('literature/evolutionary_history_evidence_literature_measurement_comparison_inputs.py',
              'catches defined_unit_bridge_unsupported only, and accepts one more sentence shape'),
             ('literature/evolutionary_history_evidence_literature_ion_discrimination_inputs.py',
              "_read_quantity: an unsupported ion unit becomes an unavailable cell; a ratio's unit must be "
              'dimensionless')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_partner_source_fields/read_source_number/a_printed_number_is_read_by_code_from_the_place_an_episode_named_and_the_text_around_it_decides_whether_and_as_what.py',
               'the number the unit belongs to, and how the text around it decides what it may be'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_native_inputs/read_rate_source_inputs/a_rate_unit_is_one_the_table_knows_or_one_the_source_defines.py',
               'the same choice between a table and a printed definition in the reader of quoted rates, with '
               'its own table'),
              ('literature/lessons/literature_perturbation_summary/populate_summary_restoration/the_summary_form_of_an_intervention_adds_what_spreads_counts_and_covariances_support_read_from_text_a_raw_table_or_a_figure.py',
               'the other design: tables of spellings of one unit that convert nothing, so a number stays in '
               'the unit it was printed in'),
              ('literature/lessons/evolutionary_history_evidence_literature_measurement_comparison_inputs/read_measurement_comparison_inputs/a_unit_is_made_canonical_from_the_source_and_a_conversion_between_endpoints_is_a_ratio_of_printed_coefficients.py',
               'the reader of a comparison of two estimates, which catches the one refusal of an unfamiliar '
               'definition wording, accepts one more shape, and reads a conversion between endpoints from '
               'printed coefficients'))}
