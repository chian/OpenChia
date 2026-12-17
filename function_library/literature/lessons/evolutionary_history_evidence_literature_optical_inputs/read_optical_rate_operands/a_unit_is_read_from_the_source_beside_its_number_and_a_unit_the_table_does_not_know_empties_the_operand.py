LESSON = {'topic': 'An optical rate is built from four operands (two absorbance slopes, an extinction coefficient, a '
          'path length), each read as a number with its own printed unit, and a unit that is partial, '
          'mismatched or unknown never borrows another',
 'use_when': 'reading, from a paper, the numbers a spectrophotometric rate is worked out from (a slope of '
             'absorbance over time for a reaction and for its background, the extinction coefficient and the '
             'cell path length), where the same quantity is printed in many spellings and scales (AU or mAU, '
             'per minute or per second, M, mM or uM, cm or mm) and a wrong unit would change the rate by '
             'orders of magnitude without any sign of it',
 'files': ('task.py',),
 'says': 'Point: read_optical_rate_operands gives back, for the sample slope, the blank slope, the '
         "extinction coefficient (epsilon) and the path length, each a number read from the source's bytes "
         'together with the unit printed for it, scaled by an exact fraction to one canonical unit '
         '(absorbance per minute, mM^-1 cm^-1, cm). The wavelength is read too, but only as context: it '
         'never enters the arithmetic (the saved sheet marks its operand context_only).\n'
         'How the unit is read. The model selects the span that holds the unit as well as the span that '
         "holds the number. Code normalises the unit's spelling (tags, spaces and carets dropped; the "
         'unicode minus, superscript one and the two micro signs mapped; case kept, since mAU is not MAU and '
         'M is not mM) and looks it up in a closed table of spellings, each with an exact multiplier: '
         "absorbance, AU and mAU alone, or per minute or per second in the written forms '/min' and 'min-1'; "
         'epsilon as M, mM or uM with -1cm-1, 1/(Mcm) or L mol-1 cm-1; path length in cm, mm or m; '
         "wavelength in nm, um or m. A spelling not in the table does not stop the call: the operand's value "
         'stays empty and its reason is unsupported_source_optical_unit.\n'
         'What is refused outright, so that a unit is never guessed. A selected unit that is only part of a '
         "longer printed unit (a letter just before it, or a '/', '^', minus or exponent just after it, or "
         "'per min' following) is refused as a partial unit. When a unit is printed right after the selected "
         'number, it must be the same unit as the selected one, otherwise the call is refused; when a '
         "printed physical or optical unit sits there but is not one of the table's, it is refused too, so "
         'that an unsupported unit cannot take a compatible unit from somewhere else in the text. Only where '
         'no unit is printed next to the number (a table header holds it) may the selected unit stand alone. '
         'A number that scales to a non-finite float, or to zero from a nonzero value, is refused '
         '(numerical_model_range). An extinction coefficient, a path length or a wavelength with a known '
         'unit, printed as a plain point that is zero or negative, is refused; a slope may be zero or '
         'negative.\n'
         'What empties an operand without refusing the call. Each operand carries its list of reasons it '
         'cannot be used: no number selected, no unit selected, an unsupported unit, a printed limit '
         '(censored) in place of a point, a printed approximation, or a stated qualification of unknown or '
         'conflicting. The number is read by the shared reader of printed numbers, which recognises limits '
         'and approximations; an operand with any reason has no value passed on, so a limit or an '
         'approximation never becomes a point in the rate. The qualification reported_point means a reported '
         'point estimate, never zero physical uncertainty. For the two slopes there are two more reasons: '
         'the signal kind is not an absorbance slope (static absorbance and an absorbance difference are not '
         'rates; an unknown kind is unknown), and the unit read is not absorbance per minute.\n'
         'The origin of a value follows from where it came from: a primary source gives reported, a retained '
         'extraction gives derived, a synthetic fixture gives synthetic; a value whose unit needed a '
         'multiplier other than 1 is marked derived whatever the source.\n'
         "The code's own comment on the refusal of an unsupported printed unit: an unsupported printed "
         'physical or optical quantity cannot borrow a remote compatible unit, and a header unit is '
         'permitted when no adjacent unit exists. The unit has its own selected span, is checked against '
         'what is printed beside the number, and anything the table cannot say exactly leaves the operand '
         'empty with its reason named.\n'
         "Fixed numbers: the table's multipliers (1, 1/1000, 60, 1000, 1/10, 100, 10^9) are the definitions "
         'of the units; they take no decision from an Episode.\n'
         'The same unit reading is reused where another family reads an extinction coefficient: the reader '
         "of the comparison of two estimates calls this file's unit functions for its extinction-coefficient "
         'roles.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_measurement_comparison_inputs.py',
              "its extinction-coefficient roles read the unit with this file's _unit, _explicit_unit, "
              '_normalize and unit table, so the same spellings and refusals hold there'),
             ('literature/evolutionary_history_evidence_literature_optical_validation.py',
              "carries its own copy of the unit table (_units) so that a saved sheet's units are checked "
              'without calling the reader')),
 'leads_to': (('literature/lessons/literature_perturbation_inputs/read_perturbation_inputs/the_reader_of_a_family_reads_every_number_from_the_bytes.py',
               'what every reader of a family does: the model says where, code reads the number from the '
               'bytes'),
              ('literature/lessons/evolutionary_history_evidence_literature_optical_inputs/optical_arguments_schema/the_request_form_of_an_optical_rate_says_where_each_operand_and_each_meaning_is_and_has_no_field_for_a_number.py',
               'the form the model fills to name where each operand and its unit are printed'),
              ('literature/lessons/evolutionary_history_evidence_literature_optical_inputs/read_optical_rate_operands/one_printed_number_read_for_two_operands_is_one_observation_and_the_covariance_of_the_four_comes_from_a_document_that_names_them.py',
               'the next step of the same reader: which operands are one observation, and how a covariance '
               'of the four is accepted only from a document that names them'),
              ('literature/lessons/evolutionary_history_evidence_literature_activity_calculations/populate_corrected_activity/a_rate_is_corrected_by_one_formula_and_each_correction_applies_only_when_the_stated_meanings_make_it_apply.py',
               'how the calculator turns the four operands into the optical rate and which stated meanings '
               'it needs first'))}
