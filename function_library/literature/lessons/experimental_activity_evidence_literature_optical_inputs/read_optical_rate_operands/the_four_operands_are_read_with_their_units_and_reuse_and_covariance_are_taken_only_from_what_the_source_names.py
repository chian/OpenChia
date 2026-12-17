LESSON = {'topic': 'The reader of an optical rate: four numbers each read from the source with its own printed unit, '
          'shared readings joined into one observation, a covariance accepted only from a document that '
          'names the four, and a unit reading that another reader reuses',
 'use_when': 'reading from a paper the numbers a derived quantity rests on where the same quantity is '
             'printed in many spellings and scales (AU or mAU, per minute or per second, M, mM or uM, cm or '
             'mm), the same value may serve two operands, and the uncertainty of the result depends on how '
             'the operands vary together',
 'files': ('task.py',),
 'says': "Point: read_optical_rate_operands takes the model's selection (checked against the closed form "
         'first) and gives back the observations the calculator needs and the reasons any is missing. Each '
         'of the sample slope, the blank slope, epsilon and the path length is a number read from the '
         "source's bytes with the unit printed for it, scaled by an exact fraction to one canonical unit; "
         'the wavelength is read as context only and never enters the arithmetic. Selections supply meanings '
         'and verified quotes establish custody; the reader does no source acquisition, runs no calculator '
         'and decides nothing for an Episode.\n'
         'Units. The unit has its own selected span and is looked up, after its spelling is normalised, in a '
         'closed table of spellings with exact multipliers. A spelling not in the table empties the operand '
         'with a reason and does not stop the call. A unit that is only part of a longer printed unit, a '
         'unit printed next to the number that differs from the selected one, or a printed optical unit the '
         'table does not know, is refused outright, so that an unsupported unit cannot borrow a compatible '
         'one from elsewhere in the text. A limit or an approximation in place of a point, a missing number '
         'or unit, a stated qualification of unknown or conflicting, and for a slope a signal that is not an '
         'absorbance slope, each empty the operand and are kept as its reasons; reported_point means a '
         'reported point estimate, never zero physical uncertainty.\n'
         'Reuse and covariance. Operands that share a measurement key (where the numeral was read) or a '
         'physical key (a selected passage saying which observation it is) are one observation under one '
         'local alias; the alias implies nothing about independence across sheets. A covariance is read only '
         'from a separate document whose ordered keys and unit strings equal what this reader computed for '
         'the same four operands, so a covariance written for other numbers or units cannot be attached; it '
         'must be finite, symmetric and positive semidefinite, and is converted to the canonical units. With '
         'none named the status is unknown and the matrix empty: an absent covariance is never independence '
         'or zero.\n'
         'What is particular to this copy. Its unit functions and table are also called by the reader of the '
         'comparison of two estimates in the same evidence kind for its extinction-coefficient roles, so the '
         'same spellings and refusals hold there; the evolutionary-history copy of the reader is the same '
         'code, and its lessons say each part in full.\n'
         "Fixed numbers: the unit table's multipliers (1, 1/1000, 60, 1000, 1/10, 100, 10^9) are the "
         'definitions of the units; the positive-semidefinite test scales the matrix by its largest entry '
         'and tolerates a smallest eigenvalue down to minus 64 x 4 machine epsilons, which only absorbs '
         'eigensolver rounding of a singular matrix and repairs no entry. No decision of an Episode turns on '
         'these.',
 'seen_in': (('literature/experimental_activity_evidence_literature_measurement_comparison_inputs.py',
              "reads the unit of its extinction-coefficient roles with this file's _unit, _explicit_unit, "
              '_normalize and unit table'),
             ('literature/experimental_activity_evidence_literature_optical_validation.py',
              'rebuilds every derived field of what this reader saved, with its own copy of the unit table')),
 'leads_to': [('literature/lessons/evolutionary_history_evidence_literature_optical_inputs/read_optical_rate_operands/a_unit_is_read_from_the_source_beside_its_number_and_a_unit_the_table_does_not_know_empties_the_operand.py',
               'the unit table, its spellings and exact multipliers, and every refusal of a partial, '
               'mismatched or unknown unit, in full'),
              ('literature/lessons/evolutionary_history_evidence_literature_optical_inputs/read_optical_rate_operands/one_printed_number_read_for_two_operands_is_one_observation_and_the_covariance_of_the_four_comes_from_a_document_that_names_them.py',
               'how operands are joined into one observation by their measurement and physical keys, and '
               'what a covariance document must name to be accepted, in full'),
              ('literature/lessons/experimental_activity_evidence_literature_kinetic_validation/validate_saved_kinetic/how_far_the_check_of_a_saved_sheet_derives_again_associations_only_or_every_value_rebuilt_from_saved_text.py',
               'how the check of a saved optical reading rebuilds every value from the saved text with a '
               'unit table of its own, and what that choice catches'),
              ('literature/lessons/experimental_activity_evidence_literature_optical_inputs/optical_arguments_schema/the_request_form_of_an_optical_rate_says_where_each_operand_and_meaning_is_and_has_no_field_for_a_number.py',
               'the closed form the model fills before this reader runs, with its six meanings and no field '
               'for a number')]}
