LESSON = {'topic': 'A printed fraction is read as a percent or a plain fraction with its limit sign and its '
          'approximation kept, and a number that is not a fraction point is refused',
 'use_when': "reading a share, a yield or a percentage from a document where the paper prints '<5%', 'about "
             "40%' or '0.35', so that what the source says (a limit, an approximation, the scale) is kept in "
             "the number's cell for the sheet that scores, and a span that is really a spread, a range, a "
             'concentration or a time is refused',
 'files': ('task.py',),
 'says': "Point: read_product_partition_inputs turns the model's selection of two fractions into two "
         'quantities, a and b, each with the fraction (1 is the whole) as a float and as an exact fraction '
         "string ('13/20'), a status (observed, censored or unavailable), a bound (none, lt, le, gt, ge), an "
         'approximate flag, and the basis, stage and qualification the model stated. The pattern of a reader '
         '(the model says where, code reads the number from the bytes, no number among the arguments) is in '
         'the lesson on the reader of a family; this lesson is what is particular to a fraction.\n'
         'A fraction keeps its dimension. The scalar reader for rates refuses percentages; this reader keeps '
         'the percent unit and the bounds a fraction is printed with, and does not relabel the number as a '
         "rate. The unit table is '%', 'percent' and 'per cent' (scale 1/100) and 'fraction' and "
         "'dimensionless' (scale 1), read case-blind with markup removed. A unit outside the table, or no "
         'unit selected, does not refuse the call: the quantity is unavailable with '
         'unsupported_source_fraction_unit or source_fraction_unit_unreported, and the other fraction is '
         'still read. A unit span cut short is refused (partial_source_fraction_unit).\n'
         "What the number's own surroundings may say. A limit sign before the number is read, not refused: "
         "'less than', 'below', '<' give lt; 'at most', 'no more than', '<=' give le; 'more than', 'above', "
         "'>' give gt; 'at least', '>=' give ge; the number is then a censored value, not a point. A mark of "
         "approximation ('about', 'approximately', '~') sets approximate, and so does a qualification of "
         "'source_qualified_approximate'. Refused, with a code that says why: two different comparators on "
         "one number; a negated comparator ('not less than'); a number that is a spread (preceded by a "
         'plus-or-minus sign or by SD or SEM, uncertainty_is_not_fraction_point); a number inside arithmetic '
         "('2 x 10', a slash, a plus or a power next to it); a range or an interval ('30-40%', 'between'); "
         "'or more' or 'or less' after it; a detection limit; a numeral joined to other characters (a digit, "
         'letter, point or sign touching the span) or written with a comma; a value that is not finite or '
         "underflows to zero. A unit printed next to the number must be the unit the model selected: '%' "
         "printed and 'fraction' selected is refused, and so is a printed amount, volume, mass or time unit "
         "('35 mM'), because that number is not a fraction at all (source_fraction_unit_mismatch).\n"
         'Why it keeps limits and approximations: the reader only verifies custody, scalar syntax and unit '
         'conversion, and assigns no meaning beyond them, and the instruction for this family tells the '
         "model to preserve lower and upper limits and approximation. A paper that says '<5%' therefore "
         'travels as a censored status with its bound, and the cell for it is empty with '
         'censored_measurement.\n'
         'Each number gets a measurement key made from where it was read (the source, the artifact and the '
         'byte offsets of the numeral), so two fractions selected from the same printed number have one key '
         'and the calculator can refuse to treat them as two observations. Two equal numbers printed in two '
         'places have two keys.\n'
         'The scalar is reused: the readers of an active fraction (the active-site family) and of the '
         'numerals in a concentration window read their fraction-like numbers with this same function.\n'
         'Fixed numbers: none takes a decision of an Episode. The scale of a percent is 1/100 by the meaning '
         'of the unit; the lists of comparator words and the table of units are spellings, and a spelling '
         'not in them is kept as unavailable or refused, never converted by guess.',
 'shows': 'from '
          'function_library.literature.evolutionary_history_evidence_literature_product_partition_inputs '
          'import read_product_partition_inputs\n'
          "text = b'Product A was less than 5% and product B was about 65% of the total.'\n"
          "ref = 'source_' + 'a' * 24\n"
          'def span(word, inside=None):\n'
          '    base = text.index((inside or word).encode()) + (inside or word).index(word)\n'
          "    return {'source_ref': ref, 'representation': 'original', 'start': base, 'end': base + "
          "len(word), 'quote': word}\n"
          'def quantity(passage, number, identity, qualification):\n'
          '    place = passage.index(number)\n'
          "    meanings = {name: None for name in ('subject', 'organism', 'construct', 'preparation', "
          "'compound', 'endpoint', 'condition', 'stage', 'time', 'denominator', 'measurement_basis')}\n"
          "    return {'meanings': meanings | {'measurement_identity': span(identity)},\n"
          "            'measurement': {'number': {'witness': span(passage), 'number_start': place, "
          "'number_end': place + len(number)}, 'unit': span('%', passage)},\n"
          "            'basis': {'value': 'amount_fraction', 'witnesses': [span('of the total')]}, 'stage': "
          "{'value': 'unknown', 'witnesses': []},\n"
          "            'qualification': qualification}\n"
          "arguments = {'source_ref': ref, 'source_kind': 'synthetic_fixture', 'experiment': None,\n"
          "             'quantities': {'a': quantity('less than 5%', '5', 'Product A', {'value': "
          "'reported_point', 'witnesses': [span('was')]}),\n"
          "                            'b': quantity('about 65%', '65', 'product B', {'value': "
          "'source_qualified_approximate', 'witnesses': [span('about')]})},\n"
          "             'relationships': {name: {'value': 'supported', 'witnesses': [span('of the total')]} "
          "for name in ('same_preparation', 'same_endpoint', 'shared_denominator')},\n"
          "             'evidence': []}\n"
          'extraction = read_product_partition_inputs(arguments, read_source=lambda reference, '
          "representation: {'artifact_ref': 'artifact_' + 'b' * 24, 'content': text})\n"
          "for role in ('a', 'b'):\n"
          "    row = extraction['quantities'][role]\n"
          "    print(role, row['exact_fraction'], row['status'], row['bound'], row['approximate'])",
 'runs': 'python',
 'seen_in': (('literature/evolutionary_history_evidence_literature_active_site_inputs.py',
              'the reader of a reported active fraction calls this scalar (imported as _fraction_number) for '
              'that one role and reads its other numbers with another scalar'),
             ('literature/evolutionary_history_evidence_literature_concentration_window_inputs.py',
              'the numerals of a text field are read with this scalar (imported as _lexical_number), then '
              'checked against the visible text'),
             ('literature/evolutionary_history_evidence_literature_product_partition_calculations.py',
              'what the calculator does with the status, the bound and the approximate flag'),
             ('literature/experimental_activity_evidence_literature_product_partition_inputs.py',
              'the same reader, kept for the other kind of evidence; the code is the same')),
 'leads_to': (('literature/lessons/literature_perturbation_inputs/read_perturbation_inputs/the_reader_of_a_family_reads_every_number_from_the_bytes.py',
               'the pattern every reader of a family follows, of which this lesson says only what is '
               'particular to a fraction'),
              ('literature/lessons/evolutionary_history_evidence_literature_assay_inputs/read_assay_inputs/a_printed_number_is_a_point_only_if_its_surroundings_say_so.py',
               'the opposite choice: a reader that takes a number only as a point and refuses a printed '
               'limit or an approximation outright'),
              ('literature/lessons/evolutionary_history_evidence_literature_product_partition_inputs/validate_product_partition_extraction/the_selection_names_what_each_fraction_is_through_closed_lists_and_a_saved_extraction_is_derived_again.py',
               'what the model states about the two fractions, and how the saved result is checked by '
               'deriving it again'))}
