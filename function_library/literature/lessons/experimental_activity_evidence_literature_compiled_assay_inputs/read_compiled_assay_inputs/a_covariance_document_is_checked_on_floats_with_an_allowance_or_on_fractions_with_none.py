LESSON = {'topic': 'One check of a supplied covariance document in two forms: on floats, with an allowance for the '
          'rounding of the eigenvalue computation, where the matrix goes to a float calculator, and on exact '
          'fractions with none, where the arithmetic after it is exact',
 'use_when': 'accepting a covariance (or any joint uncertainty) that a source supplies as a file, for '
             'operands that a calculator will combine, and choosing whether the document is read as floats '
             'or as exact fractions',
 'files': ('task.py',),
 'says': 'Point: both forms ask the same of a document: it names the operands it covers by the keys, units '
         'and dependency keys the reader derived itself, it is a square, finite, exactly symmetric, positive '
         'semidefinite matrix, it carries a basis, an origin and a variance status (a missing matrix only '
         'with an unknown status), operands that rest on one quantity have equal values and equal rows, and '
         'documents that overlap agree on every shared entry and status. Where they differ is what a number '
         'is read as and how definiteness is decided.\n'
         'Floats with an allowance (_covariance_blocks, for the within-assay sheet). A number is read as a '
         'float from a decimal token (an exponent is allowed), and a nonzero token that would become zero is '
         'refused (numerical_model_range). The matrix may cover any subset of the six roles in any order, '
         'and every role it names must have an eligible operand. Symmetry is tested on the numbers as '
         'written and again on the float array. Definiteness is decided on the matrix divided by its largest '
         'entry: no negative variance, and no eigenvalue below minus 64 times the machine epsilon times the '
         'matrix size. The allowance absorbs the rounding of the eigenvalue computation and is validation '
         'arithmetic, so no choice of an Episode turns on it. The matrix goes on as floats to the calculator '
         'that wraps the corrected-activity formula, which works on floats.\n'
         'Exact fractions with none (_common_covariance, for the two-arm assessment). Every number of the '
         'file, integer or decimal, is read as a fraction. Only estimates that are points may be named. '
         'Definiteness is decided by elimination on the fractions, choosing a positive diagonal as pivot, '
         'refusing a negative diagonal and refusing a zero pivot that leaves a nonzero remainder, so a '
         'matrix with one slightly negative direction is refused, which a floating test with an allowance '
         'can pass. The matrix is kept as numerator and denominator strings and the calculator multiplies it '
         'as fractions.\n'
         "Circumstance: take the exact form where the document's numbers are printed decimals and everything "
         'after the check is exact arithmetic, as in the two-arm assessment; take the float form where the '
         'matrix is handed to a calculator that works on floats, as in the within-assay sheet. A document '
         'that names fewer operands than the quantity needs is a joint block of those operands only: neither '
         'form completes it.\n'
         'Fixed numbers: 64 times epsilon times the size is the allowance of the float form. The exact form '
         'has none.',
 'seen_in': (('literature/experimental_activity_evidence_literature_compiled_assay_inputs.py',
              '_common_covariance: the exact form, beside _covariance_blocks, the float form'),
             ('literature/experimental_activity_evidence_literature_compiled_assay_calculations.py',
              '_matrix and _block_for take the float document; populate_common_assessment multiplies the '
              'exact one as fractions')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_compiled_assay_storage/LiteratureCompiledAssayRepository/an_operand_from_another_familys_sheet_is_named_by_sheet_and_component_kept_as_received_and_known_by_where_it_was_read.py',
               'The float form in use: what an operand of the compiled sheet carries and what its covariance '
               'document must name.'),
              ('literature/lessons/evolutionary_history_evidence_literature_compiled_assay_calculations/populate_common_assessment/a_comparison_of_two_arms_carries_a_named_alternative_beside_it_and_a_number_resting_on_an_assumption_never_sits_in_value.py',
               'The exact form in use: the variance of the log residual it feeds.'),
              ('literature/lessons/experimental_activity_evidence_literature_binding_models/binding_model_operand_keys/a_covariance_belongs_to_named_physical_measurements.py',
               'The pattern behind both forms: a covariance belongs to named physical measurements.'),
              ('literature/lessons/evolutionary_history_evidence_literature_transport_calculations/populate_transport_response/a_variance_of_the_response_only_from_a_supplied_covariance_of_the_three_named_measurements.py',
               'A third test of the same kind, every principal minor of a three-by-three matrix checked on '
               'fractions.'))}
