LESSON = {'topic': 'A ratio of two activities is made only when what makes it a discrimination between two ions has '
          'been stated; each missing statement is named in the empty cell, and its variance comes only from '
          'a covariance of exactly those two activities',
 'use_when': 'dividing the activity of a protein for one ion by its activity for another, where the number '
             'means something only if the two are of one construct and one kind of quantity on one molecular '
             'basis, under matched or corrected conditions, and each really belongs to the intended protein '
             'and ion',
 'files': ('task.py',),
 'says': 'Point: on the route of two saved activities, activity_ratio and log_activity_ratio, and the '
         'variance cells built on them, are empty unless a short list of statements about the pair has been '
         'made and supported; the statements gate the ratio, they do not qualify it. Every statement is a '
         'value from a closed list that the Episode reading the source gave with a quoted passage, and '
         "'unknown' and 'conflicting' are values too. All the reasons that apply are collected: the first is "
         "the cell's reason and the cell lists all of them.\n"
         'The statements: the two intended ions are different (intended_ions); the two activities are of the '
         'same construct (subject_construct), the same kind of quantity, an ion-specific rate (quantity), '
         'and on the same molecular basis, or a common but unresolved molecular unit (normalization); the '
         'conditions other than the intended change are matched, and nothing is listed as different (a '
         "listed difference with 'matched' leaves the conditions unresolved), or they differ and a "
         'source-supported adjustment is bound to every listed difference (see the lesson on reading the '
         'pair); and each activity is attributed to the intended protein and ion (preferred_ion_attribution, '
         'alternative_ion_attribution), not to mixed contributors. A different construct, different '
         'quantities, a different basis or different conditions give their own reason, and an unknown or '
         'conflicting statement gives the unresolved one.\n'
         'Checks on the activities themselves: each is a populated corrected activity in per minute '
         '(otherwise selected_activity_unavailable or different_physical_quantities); the endpoint is a '
         'transport flux; the two are not one activity under two selections (the same selection, or the same '
         'canonical owner: reused_activity_not_ion_discrimination if their values are equal, '
         'shared_activity_estimator_inconsistent if they are not); one on an active-molecule basis and the '
         'other on a total-molecule basis is different_molecular_basis; a synthetic activity under a '
         'selection that is not synthetic is refused; a zero denominator is zero_denominator_estimator. Each '
         "activity's own cell is still shown if it is itself available.\n"
         'The ratio and its log: exact on fractions; the log needs a ratio above zero, and a ratio of zero '
         'gives ratio_not_positive. A signed pair (a negative activity) gives a ratio marked '
         'estimator_comparison_only.\n'
         'The variance: a first-order propagation, V = J C J-transpose, with C the two-by-two covariance of '
         'the activities, J = (1/B, -A/B^2) for the ratio A/B and (1/A, -1/B) for its log, computed exactly; '
         'the standard uncertainty is its square root. It is made only if the ratio was, the covariance '
         'document was accepted, and its variance status is known or estimated; otherwise the cell is empty '
         "and says covariance_not_selected, covariance_status_unknown, or the document's own refusal (owner "
         'or dependency mismatch, incompatible units, invalid, shared activity inconsistent). A missing or '
         'refused covariance never removes the ratio. The cells carry first_order_joint_covariance and '
         'no_reliability_probability.\n'
         'Circumstance: the design for a discrimination whose two numbers are compiled activities saved '
         'earlier. Matching units or a shared publication do not establish that two rates are comparable, '
         'which is why the statements above gate the ratio. Where the source itself prints the selectivity, '
         'the reported-ratio route is the one to use; where only printed limits are known, the threshold '
         'route, whose quotient is nominal.\n'
         'Fixed numbers: none takes a decision of an Episode; the eighty-digit square root only keeps the '
         'arithmetic accurate.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_ion_discrimination_inputs.py',
              'read_ion_discrimination_inputs, canonical_activity_owner: where the covariance, the '
              'adjustments and the statement of ownership of an activity are made that this calculator '
              'reads'),
             ('literature/evolutionary_history_evidence_literature_compiled_assay_calculations.py',
              'populate_compiled_assay: the calculator that makes the corrected activities this one '
              'compares'),
             ('literature/experimental_activity_evidence_literature_ion_discrimination_calculations.py',
              'the same code for the other kind of evidence')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_compiled_assay_storage/LiteratureCompiledAssayRepository/an_operand_from_another_familys_sheet_is_named_by_sheet_and_component_kept_as_received_and_known_by_where_it_was_read.py',
               'how the two activities are taken from compiled sheets by name, and how their ownership, the '
               'covariance and the claimed adjustments are checked before this calculator runs'),
              ('literature/lessons/experimental_activity_evidence_literature_binding_models/binding_model_operand_keys/a_covariance_belongs_to_named_physical_measurements.py',
               'the general rule: a covariance is accepted only for the exact measurements it describes'),
              ('literature/lessons/evolutionary_history_evidence_literature_ion_discrimination_calculations/populate_ion_discrimination/a_discrimination_between_two_ions_has_three_routes_and_each_gives_a_number_of_its_own_kind.py',
               "the other two routes, and what the sheet's cells are"),
              ('literature/lessons/evolutionary_history_evidence_literature_ion_discrimination_inputs/ion_discrimination_population_schema/the_form_asks_for_the_route_and_for_every_relation_that_makes_two_rates_comparable.py',
               'the form where each statement the ratio waits on is asked, with the quotes that support it'))}
