LESSON = {'topic': 'The BRET form: ratios are kept apart from concentrations, and the controls and the direct tests '
          'against random collision are asked as yes or no facts',
 'use_when': 'writing the form a model fills for an experiment whose headline numbers are ratios or signal '
             'units next to a few true constants, and whose meaning rests on controls and on tests of one '
             'particular artefact',
 'files': ('task.py', 'credit.py'),
 'leads_to': [('literature/lessons/literature_leaf_extraction/answer_schema/the_form_a_model_fills_for_a_kind_is_that_kinds_grader_input.py',
               "how this form is derived field by field from the kind's record, with no free text and no "
               'second schema'),
              ('literature/lessons/literature_leaf_extraction/keep_leaf_record/every_stated_value_is_quoted_and_the_quote_is_found_once_by_code.py',
               'how every stated value of a filled form is checked against the text before the record is '
               'held, and how a failing form is refused'),
              ('literature/lessons/literature_spr_record/fact/the_experiments_stated_result_as_a_yes_or_no_fact.py',
               "what a yes or no fact holds, why silence is unknown, and how the experiment's stated result "
               'counts when no number is given'),
              ('literature/lessons/literature_pulldown_converter/convert_pulldown/a_result_that_is_an_observation_fills_no_effect_and_travels_beside_the_sheet_at_its_full_value.py',
               'the grading side of a method like this one, whose own result is that a signal was seen: no '
               'effect is filled, the stated result travels beside the sheet, and what is adjusted where the '
               'method can also report a constant')],
 'seen_in': (('literature/literature_bret_record.py',
              'QUANTITIES and UNITS (ratio and mBU beside the concentration units), FACTS (the two direct '
              "tests of random collision), the five plain choices, and the docstring's account of what the "
              'form keeps and why'),
             ('literature/literature_bret_extraction.py',
              'MEANING: the look-alike fields held apart in words; validate_answer: a number above 0, a unit '
              "from the field's list"),
             ('literature/literature_leaf_extraction.py',
              'BRET_INSTRUCTIONS: the method described, what decides how much it means, and the fields not '
              'to confuse')),
 'says': 'One BRET or NanoBRET experiment in cells is read into a record of twenty-one quantities, five '
         'plain choices and fourteen yes or no facts; the shared design of the form, the quotes and the '
         'record is taught in the lessons this leads to, and only what is particular to this kind is here.\n'
         "Ratios are not concentrations. The kind's numbers are mostly the BRET50 of the pair and of its "
         "negative control (the acceptor-to-donor ratio at half of the plateau, unit 'ratio'), BRETmax and "
         "the BRET ratios of the pair, of the negative control and of the donor alone (unit 'ratio' or milli "
         'BRET units), the lowest and highest ratio of the titration with the number of points, the tracer '
         'concentration, the R squared and the number of independent experiments. Only the apparent KD, the '
         "Ki, their two spreads, the tracer's own KD and the tracer concentration are in a concentration "
         'unit, and these are mostly unavailable, since a cell experiment mostly reports no constant. The '
         "form says so in each field's meaning: a BRET50 is not a KD even when the passage calls it an "
         'apparent affinity; an IC50 is not a Ki unless the passage itself calls it one; a DNA amount or a '
         'concentration given for the ratio series is not offered, so that field is left unavailable with '
         'the reason unit_not_in_vocabulary and nothing is converted. A designer whose method reports a '
         'dimensionless ratio beside a constant does the same: separate fields, a unit list for each, and a '
         'statement of what is not the field. Every number must be above 0, and a number not given is '
         'unavailable, never 0.\n'
         "The four spreads (of the BRET50, of the control's BRET50, of the pair's BRET ratio, of the "
         "control's BRET ratio) are four fields, each only for its own value, beside the spreads of the KD "
         'and the Ki; one choice, the spread kind, says what every stated spread is. A confidence interval '
         'given as a lower and an upper limit is not a half-width and is left unavailable.\n'
         'The controls and the tests of the artefact are facts, because the sheet side must know whether '
         'each was done. They are donor alone, acceptor alone, a negative pair used and whether it gave no '
         'specific signal, expression levels measured in the same cells, background subtracted (which also '
         'tells whether the stated ratios are net or raw), fusion orientation swapped, a tracer displaced by '
         'a competitor and independent experiments, with the stated result, interaction detected. Two facts '
         'are direct tests of random collision: a stated comparison (an F-test, an extra sum-of-squares '
         'test, AIC) favouring the hyperbola over a straight line, and the BRET ratio staying constant when '
         'the total expression changes at a fixed ratio. A statement that a curve saturated or fitted with a '
         'high R squared is not the first test; it is the fact saturation_shown and the number '
         "fit_r_squared. Every fact is yes only when the passage says it; for 'this method alone was used' "
         'that means saying so, since describing the method that was used is not saying no other was used.\n'
         'Where several fields look alike the meaning text keeps them apart by the pair they belong to (pair '
         'under test, negative control, donor alone), and a constant cited from earlier work or from another '
         'method is not stated. A passage with a saturation titration and a tracer titration with its '
         'apparent KD states the KD; other quantities in the passage do not make it ambiguous. With several '
         'BRET experiments in a passage the instructions ask for the one that tests the two proteins the '
         'passage is about.\n'
         'Kept for the reviewer and not asked as a criterion: BRETmax alone, the KD, the Ki and their '
         'spreads, and the plain choices (format, donor, acceptor, expression, spread kind). The format is '
         'the one choice a criterion reads, to mark saturation or competition not applicable. The two '
         'preparations (donor-fused and acceptor-fused protein) and the dataset are references to records '
         'that no passage states, so they are left unknown and supplied by the caller.\n'
         'Fixed numbers: none beyond the shared ones; a number above 0 is a validity requirement of a '
         'measured ratio or constant, and no decision of an Episode turns on it.',
 'shows': 'from function_library.literature import literature_bret_extraction as bret\n'
          '\n'
          "chunk = 'NanoBRET titration gave a BRET50 of 0.05 for the pair; the control reached half of its "
          "plateau only at a ratio of 0.4.'\n"
          "answer = {name: {'status': 'unavailable', 'value': None, 'quote': None, 'support': None,\n"
          "                 'reason': 'not_stated_in_passage', **({'unit': None} if name in bret.UNITS else "
          '{})}\n'
          '          for name in bret.field_names()}\n'
          "answer['bret50'] = {'status': 'stated', 'value': 0.05, 'unit': 'ratio', 'quote': 'a BRET50 of "
          "0.05', 'support': 'direct', 'reason': None}\n"
          "answer['bret_format'] = {'status': 'stated', 'value': 'saturation_titration', 'quote': 'NanoBRET "
          "titration', 'support': 'direct', 'reason': None}\n"
          'record = bret.record_from_answer(bret.validate_answer(answer, chunk), chunk, 500, '
          "'bret:p:500-612', 'p', 'a')\n"
          "# the BRET50 is a ratio with its quote's span; the control's BRET50 was not given, so it is "
          'unavailable, never 0\n'
          "assert record['quantities']['bret50']['unit'] == 'ratio'\n"
          "assert record['quantities']['bret50_negative_control']['status'] == 'unavailable'\n"
          "assert record['bret_format'] == 'saturation_titration' and record['donor'] is None\n"
          "assert record['facts']['hyperbola_preferred_over_linear']['answer'] == 'unknown'",
 'runs': 'python'}
