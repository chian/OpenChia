LESSON = {'topic': 'The input of the kinetic calculator is a closed form: every field is required, a value arrives in '
          "the parameter's canonical unit, an unknown is a stated value or a null with its reason, and the "
          'relationships of the comparison are stated meanings from short lists',
 'use_when': 'defining what a calculator accepts when its numbers were read from documents by a reader: one '
             'closed shape, no defaults, a value that is missing or limited told apart from one that is '
             "reported, and an unknown relationship carried as the value 'unknown' rather than left out",
 'files': ('task.py',),
 'says': 'validate_kinetic_inputs(inputs) accepts the one shape populate_kinetic_contrast works from and '
         'returns a detached copy; it checks representations only, and says nothing of whether a source is '
         "true or whether the two values may be compared (that is populate_kinetic_contrast's part). A "
         'malformed input is refused loudly with a code and the field (closed_fields_required, '
         'unsupported_kinetic_meaning, canonical_kinetic_parameter_unit_required, '
         'kinetic_status_relation_mismatch and the like). Every level has exactly its fields, so a caller '
         'cannot leave one out and have a default stand in.\n'
         'The input holds a version, a numerator and a denominator (each an operand, or null for a value the '
         'source does not report), and five relationships of the comparison, each one value of a short list '
         "in which 'unknown' and 'conflicting' are always members: whether the subject is the same molecule "
         'and construct, whether the parameter is defined the same way, whether the substrates were assayed '
         'separately or mixed, whether the comparison is of reported protocols or of common conditions, and '
         'whether the other conditions were matched.\n'
         'An operand has a parameter kind (Km, kcat or catalytic efficiency) and, for a value, the canonical '
         'unit of that kind (uM, per minute, per uM per minute): any other unit is refused, because '
         'converting a unit belongs to the reader. Its status is point, censored, missing or conflicting, '
         'and the status fixes the relation: a point is eq, a censored value is one of lt, le, gt, ge, a '
         'missing or conflicting one is none. A point or a censored value carries its number and no '
         'unavailable reason; a missing or conflicting one carries no number and may carry a reason from a '
         'closed list (unit unreported, unit not supported, qualification unknown or conflicting, number out '
         'of range, and so on), and one whose unit is unreported or unsupported carries no unit. Its origin '
         'is reported, graph derived, calculated or synthetic; its measurement id is required text; its '
         'physical measurement id is text or null, null meaning the identity of the physical observation is '
         'not known. The four subject fields and the seven context fields are source text or null. The '
         'source locator is closed, with a non-empty span, and a synthetic source must have the synthetic '
         'origin.\n'
         'The uncertainty is a closed object. Its statistic is sd, sem, ci, unspecified or unreported, and '
         'the statistic fixes what else it may hold: a ci may have an interval of two ordered numbers and a '
         'confidence level strictly between 0 and 1, and never a magnitude (a half-width is not accepted in '
         'its place); any other statistic has neither interval nor level; unreported has no magnitude; a '
         'magnitude is not negative; a count is an integer of at least one or null; what was repeated '
         '(biological preparations, technical measurements, unspecified) and what the estimate summarizes (a '
         'fit to an averaged curve, a spread between fitted parameters, unknown) are closed lists.\n'
         'Why: the calculator decides from these fields alone which cells to fill and which to leave empty '
         'with a reason, so every unknown has to reach it as an unknown it can name. The reader ends by '
         'running this validator on what it assembled, so the reader and the calculator cannot drift apart, '
         'and the saved-sheet check restates the uncertainty rules over what was saved. Refusing a malformed '
         'input is a different thing from the unmet scientific prerequisites of a valid input, which never '
         'raise.\n'
         'Fixed numbers: none takes a decision. A count of at least one is the least a count can be, and a '
         'confidence level is a probability.',
 'seen_in': (('literature/experimental_activity_evidence_literature_kinetic_calculations.py',
              'the same code for the other kind of evidence; only the import of the contract error differs'),
             ('literature/evolutionary_history_evidence_literature_kinetic_inputs.py',
              'read_kinetic_inputs ends by calling this validator on the inputs it assembles'),
             ('literature/evolutionary_history_evidence_literature_kinetic_validation.py',
              'restates the operand rules over the saved reading, without calling this function')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_binding_interaction_calculations/validate_binding_interaction_inputs/the_input_of_a_calculator_is_closed_and_says_what_is_unknown.py',
               'the same kind of form for four binding estimates, where every stated relationship needs a '
               'witness'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_native_inputs/native_pair_reason/two_values_of_one_quantity_are_compared_only_when_the_source_states_what_makes_them_comparable.py',
               'what the calculator does with the fields once accepted: the ordered checks before two '
               'parameters are compared'),
              ('literature/lessons/evolutionary_history_evidence_literature_kinetic_inputs/read_kinetic_inputs/the_kinetic_reader_converts_units_by_an_exact_table_and_empties_a_value_it_cannot_read_but_refuses_a_selection_that_cuts_a_token_or_contradicts_the_print.py',
               'the reader that assembles these inputs from the source and ends by running this validator'),
              ('literature/lessons/experimental_activity_evidence_literature_kinetic_validation/validate_saved_kinetic/how_far_the_check_of_a_saved_sheet_derives_again_associations_only_or_every_value_rebuilt_from_saved_text.py',
               'how the check of a saved kinetic sheet states these operand rules again over what was saved, '
               'without calling this function'))}
