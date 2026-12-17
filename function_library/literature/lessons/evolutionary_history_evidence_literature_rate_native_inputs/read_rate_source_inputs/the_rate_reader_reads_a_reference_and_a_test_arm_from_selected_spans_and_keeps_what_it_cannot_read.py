LESSON = {'topic': 'Reading a reported rate of a reference arm and a test arm from spans of a document the model '
          'selected: a value in a base unit, a status, the meanings and relationships kept with their '
          'quotes, and unknown kept as unknown',
 'use_when': 'extracting two reported rates (a reference and a test preparation) from the markup of a paper, '
             "with each rate's unit, spread, count and sampling basis, so that a difference, a ratio or a "
             'fractional decrease can be worked out later by code, and nothing is guessed about what the '
             'paper does not say',
 'files': ('task.py',),
 'shows': 'from function_library.literature.evolutionary_history_evidence_literature_rate_native_inputs '
          'import read_rate_source_inputs, native_pair_reason\n'
          '\n'
          'text = "<tr><td>WT</td><td>12.5</td><td>umol/min</td></tr><tr><td>mutant</td><td>&lt; '
          '0.5</td><td>nmol/min</td></tr>"\n'
          'data = {("s1", "original"): {"artifact_ref": "a1", "content": text.encode()}}\n'
          '\n'
          'def span(piece):\n'
          '    start = text.index(piece)\n'
          '    return {"source_ref": "s1", "representation": "original", "start": start, "end": start + '
          'len(piece)}\n'
          '\n'
          'def arm(piece, digits, unit):\n'
          '    first = piece.index(digits)\n'
          '    number = {"witness": span(piece), "number_start": first, "number_end": first + len(digits)}\n'
          '    meanings = ("subject", "construct", "preparation", "experiment", "label", "condition", '
          '"endpoint", "normalization", "measurement_identity")\n'
          '    return {**{name: None for name in meanings}, "rate": {"number": number, "unit": span(unit)},\n'
          '            "uncertainty": {"kind": "unreported", "magnitude": None, "unit": None, '
          '"kind_witnesses": [],\n'
          '                            "count": None, "sampling_basis": {"value": "unspecified", '
          '"witnesses": []}}}\n'
          '\n'
          'unknown = {"value": "unknown", "witnesses": []}\n'
          'arguments = {"input_mode": "native_source_spans", "source_ref": "s1", "source_kind": '
          '"primary_source",\n'
          '             "experiment": None,\n'
          '             "arms": {"reference": arm("12.5", "12.5", "umol/min"), "test": arm("&lt; 0.5", '
          '"0.5", "nmol/min")},\n'
          '             "comparison": {"subject_relation": unknown, "endpoint_relation": unknown,\n'
          '                            "normalization_relation": unknown, "intended_change": None},\n'
          '             "dependence": unknown, "observation_model": {"value": "none", "witnesses": []}}\n'
          'out = read_rate_source_inputs(arguments, read_source=lambda ref, rep: data[(ref, rep)])\n'
          'reference, test = out["rows"]\n'
          'assert (reference["value"], reference["unit"], reference["status"]) == (12.5, "umol/min", '
          '"observed")\n'
          'assert (test["value"], test["unit"], test["status"], test["bound"]) == (0.0005, "umol/min", '
          '"censored", "lt")\n'
          'assert native_pair_reason(out) == "source_endpoint_relationship_unknown"\n',
 'runs': 'python',
 'seen_in': (('literature/experimental_activity_evidence_literature_rate_native_inputs.py',
              'the same reader for the other kind of evidence; its number reader differs in one switch (see '
              'the lesson on approximate numbers)'),
             ('literature/evolutionary_history_evidence_literature_rate_calculations.py',
              'the calculator takes the rows of this reader and fills the cells; the pair reason and each '
              "row's status and bound are used there"),
             ('literature/evolutionary_history_evidence_literature_rate_storage.py',
              'one call reads with this reader, calculates and saves; reading back checks the saved '
              'extraction with the validators of this file'),
             ('literature/evolutionary_history_evidence_literature_rate_domains.py',
              'what is done with a censored row: it stays a limit through the arithmetic')),
 'leads_to': (('literature/lessons/literature_perturbation_inputs/read_perturbation_inputs/the_reader_of_a_family_reads_every_number_from_the_bytes.py',
               'the reader of every family of measurement is built this way: the model says where and what, '
               'code reads the number'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_native_inputs/read_rate_source_inputs/only_a_rate_may_be_a_limit_or_approximate_its_spread_and_count_must_be_plain_points.py',
               'how the number of each operand is read'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_native_inputs/read_rate_source_inputs/a_rate_unit_is_one_the_table_knows_or_one_the_source_defines.py',
               'how the unit of each operand is read'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_native_inputs/native_pair_reason/two_values_of_one_quantity_are_compared_only_when_the_source_states_what_makes_them_comparable.py',
               'when the two arms may be compared'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_native_inputs/validate_native_extraction/a_saved_rate_extraction_is_rederived_from_its_saved_spans_and_matched_to_the_selection_that_made_it.py',
               'how the extraction this reader returns is checked later against its saved spans and the '
               'selection that made it')),
 'says': 'The reader takes the arguments the model filled (one source, the kind of source, an experiment '
         'quote, up to two arms named reference and test, how the arms compare, and two model choices) and a '
         'callback that returns the exact bytes of a source. It returns one row for each arm given and the '
         'context the row needs later. A row holds the rate as a value in the base unit of its dimension, '
         'the unit, a status, a bound, whether the number was printed as approximate, an origin, an '
         'uncertainty, and the exact place of every operand in the source.\n'
         'What each arm is made of: eight meanings (subject, construct, preparation, experiment, label, '
         'condition, endpoint, normalization), each a quote or null; a quote that names the physical '
         'measurement (used to tell whether two arms are one observation); the rate, as a selector of its '
         'number and a quote of its unit; and an uncertainty with its kind (sd, sem, unspecified, '
         'unreported), the selector of its magnitude, its own unit if it has one, the quotes that say what '
         'the kind is, the selector of its count, and its sampling basis (biological preparations, technical '
         'measurements, unspecified). A missing arm, meaning or number is null and the reader makes nothing '
         'up for it.\n'
         'What the model must say and what it need not: the three relationships of the arms (subject, '
         'endpoint, normalization), each same, different or unknown; whether the arms are independent; and '
         'the observation model. Any answer other than unknown, none or unspecified must carry at least one '
         'quote that supports it; unknown needs none and stays unknown. A matching quote proves where the '
         'words are, not that the meaning the model gave them is right.\n'
         'How a row comes out: the number is multiplied by an exact fraction for its unit into the base unit '
         'of its dimension (amount per minute, concentration per minute, per minute, amount per minute per '
         'mg; amount and concentration are different dimensions and are never converted into each other). '
         'The status is observed when the number is a point, censored when it is a limit (the bound says lt, '
         'le, gt or ge and the value is the limit), and unavailable when there is no number or its unit is '
         "missing or not one the reader can convert; the reason is kept with the unit's record, or is that "
         'no unit was selected. The origin is synthetic only when the kind of source is a synthetic fixture. '
         "A spread without its own unit takes the rate's unit; a spread whose unit is of another dimension "
         "than the rate's is refused. The kind of an uncertainty must be unreported exactly when there is no "
         'magnitude; sd and sem need quotes that say so; a count must be a plain whole number of at least '
         "one. The extraction's subject is set only when the model said the subject is the same for both "
         'arms.\n'
         'What it does not do: it does not compare, score or judge the arms, does not acquire a source, does '
         'not call a model and does not repair a selection. A selection that breaks a rule fails the whole '
         'call with a code that says which.\n'
         'Fixed numbers: none takes a decision of an Episode. The unit factors are exact equivalences, a '
         'count must be a whole number of at least one, and the two arms named reference and test are the '
         'structure of this family.'}
