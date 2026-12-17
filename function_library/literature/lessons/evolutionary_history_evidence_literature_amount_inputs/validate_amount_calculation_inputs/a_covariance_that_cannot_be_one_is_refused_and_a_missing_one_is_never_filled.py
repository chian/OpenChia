LESSON = {'topic': 'A covariance that cannot be one is refused, and a covariance that is missing is never filled in',
 'use_when': 'putting a check at the door of a calculation that propagates the uncertainty of two measured '
             'numbers from a supplied two-by-two covariance, so that a malformed or contradictory matrix '
             'stops the calculation loudly and an absent one leaves the uncertainty empty',
 'files': ('task.py',),
 'says': 'Point: validate_amount_calculation_inputs is the check the calculator makes on its inputs before '
         'any arithmetic. It takes operands already owned by the source (the reader established the '
         'scientific roles, bases and pairing) and refuses anything that is not a well-formed, finite input '
         'with a code and the field. It returns a detached copy.\n'
         'What it requires of each amount: the fields exactly those of a closed list; a status of observed, '
         'censored, unavailable or conflicting that agrees with whether a value is present, and with the '
         'bound (an observed value has no bound, a censored one has one, a conflicting one has none); a unit '
         'and a measurement key whenever there is a value; an approximation flag that is true whenever the '
         'source qualified the amount as approximate; and an unavailable reason only on an unavailable '
         'amount. A negative or noisy estimated amount is allowed.\n'
         'What it requires of the covariance: either none, with no origin and a variance status of '
         "'unknown'; or a matrix with an origin and a status that is not 'unknown', both amounts present, "
         'two rows of two finite numbers, exactly symmetric, no negative variance on the diagonal, and no '
         'eigenvalue of the matrix (scaled by its largest entry) below minus 128 times the machine epsilon. '
         'When the two amounts share a measurement key or a physical observation key, they are one '
         "measurement, so their values and units must be equal and the matrix's two rows and two columns "
         'must be equal (shared_measurement_covariance_mismatch). An unknown covariance is never turned into '
         'an independent-observation model: the calculator then empties the variance cells and says so.\n'
         'What it raises and what it passes over: a malformed or contradictory matrix raises with a code and '
         'the field; a missing matrix does not raise, the uncertainty cells are left empty with a reason. '
         'The calculator separately empties a variance that comes out negative '
         '(invalid_propagated_variance).\n'
         'Fixed numbers: 128 times the machine epsilon, on the matrix scaled by its largest entry, is the '
         'allowance for rounding in deciding that a matrix is positive semidefinite. It excludes no '
         'covariance that an Episode would judge valid, so no decision of an Episode turns on it.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_amount_calculations.py',
              'populate_amount_components calls this check first; a missing covariance reaches it as '
              'amount_covariance_unreported'),),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_rate_native_inputs/native_pair_reason/two_values_of_one_quantity_are_compared_only_when_the_source_states_what_makes_them_comparable.py',
               'what the amount calculator compares once its inputs pass: the two kinds of amount comparison '
               'and the checks that make two amounts comparable'),
              ('literature/lessons/experimental_activity_evidence_literature_binding_models/binding_model_operand_keys/a_covariance_belongs_to_named_physical_measurements.py',
               'why a covariance is accepted only for the measurements it names'))}
