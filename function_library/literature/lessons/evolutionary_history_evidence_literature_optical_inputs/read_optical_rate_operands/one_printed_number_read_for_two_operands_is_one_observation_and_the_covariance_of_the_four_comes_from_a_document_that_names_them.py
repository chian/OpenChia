LESSON = {'topic': 'When one printed number or one physical measurement serves two operands of a calculation they are '
          'one observation under one local alias, and the covariance of the four operands is accepted only '
          'from a document that names them in order',
 'use_when': 'a derived number rests on several operands read from one paper where the same value may appear '
             'twice (a path length quoted once for both cuvettes, one calibration used for sample and blank) '
             'and the uncertainty of the result depends on how the operands vary together, so that treating '
             'reused values as independent, or a missing covariance as zero, would make the result look more '
             'certain than the paper allows',
 'files': ('task.py',),
 'says': 'Point: after the operands are read, read_optical_rate_operands decides which of the four (sample '
         'slope, blank slope, epsilon, path length, in that fixed order) are really one observation, and '
         'reads a covariance of the four only from a separate source document written for exactly these four '
         'readings.\n'
         'Reuse. Each operand gets a measurement key made from where its number was read (the source, the '
         'artifact, and the byte span of the numeral inside the quotation), and, where the model selected a '
         "passage that says which physical observation it is, a physical key made from that passage's place. "
         'Two operands that share either key are one observation; the grouping joins groups through shared '
         'keys, so one shared numeral that also has a separate physical witness on one of its two '
         'occurrences still joins them. A group gets one local alias, hashed from its keys, and every '
         'operand of the group carries it. The group is refused when its operands have different dimensions '
         '(reused_identity_dimension_mismatch), or when its operands that have values have different units '
         'or different values. The alias is local to the sheet: operands in different groups imply nothing '
         'about independence, and the alias is not a physical identity across sheets. Each operand also '
         "carries an owner key, hashed from its measurement key, its stated meanings, the experiment's "
         'literals, its role, its kind, the signal kind and its qualification, which is what a covariance '
         'document names.\n'
         'Covariance. The selection may name one covariance source. It is read as JSON of a closed form: the '
         'version, the order of the four, then for each of the four its measurement key, physical key, owner '
         'key and the unit string printed for it, the 4x4 matrix, its origin (reported, derived, synthetic) '
         'and its status (known, estimated, unknown). Every one of those lists must equal what this reader '
         'computed for the same four operands, or the call is refused '
         '(optical_covariance_owner_or_unit_mismatch); so a covariance that was written for other numbers, '
         'or in other units, cannot be attached. A covariance may only be named when all four operands have '
         'a number and a known unit (complete_covariance_owners_required). The matrix must be finite, '
         'exactly symmetric and positive semidefinite; it is then converted entry by entry to the canonical '
         "units by the two operands' multipliers, checked again, and for operands in one reuse group the "
         'rows and columns must agree. With no covariance named the status is unknown and the matrix is '
         'empty: an absent covariance is never taken as independence or as zero.\n'
         "The code's comments say: reuse aliases are local to the sheet and imply no independence between "
         'sheets, an unknown covariance never means zero, and the supplied status stays in the snapshot and '
         'the conditional facts, so the cell says whether the variance rests on a known or an estimated '
         'covariance.\n'
         'Fixed numbers: the test for positive semidefiniteness scales the matrix by its largest entry and '
         'allows the smallest eigenvalue to be as low as minus 64 x 4 machine epsilons, which only tolerates '
         "the eigensolver's rounding of a singular matrix: no entry is repaired or changed, and no decision "
         'of an Episode turns on it.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_optical_calculations.py',
              '_validate repeats the reuse checks on the operands it is given (same dimension, same value, '
              'same rows and columns of the covariance) and refuses the same positive-semidefinite test, so '
              'a calculator never trusts the reader'),
             ('literature/evolutionary_history_evidence_literature_optical_validation.py',
              '_dependencies and _covariance rebuild the groups, keys and converted matrix from the saved '
              'readings alone and require equality with what was saved')),
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_binding_models/binding_model_operand_keys/a_covariance_belongs_to_named_physical_measurements.py',
               'the general rule: a covariance is accepted only for the exact measurements it describes, and '
               'distinct keys never show independence'),
              ('literature/lessons/evolutionary_history_evidence_literature_activity_calculations/populate_corrected_activity/a_rate_is_corrected_by_one_formula_and_each_correction_applies_only_when_the_stated_meanings_make_it_apply.py',
               'what the calculator does with the four operands and the matrix, and how it checks the reuse '
               'groups again rather than trust the reader'),
              ('literature/lessons/experimental_activity_evidence_literature_compiled_assay_inputs/read_compiled_assay_inputs/a_covariance_document_is_checked_on_floats_with_an_allowance_or_on_fractions_with_none.py',
               'the choice between checking a covariance on floats with an allowance, as here, and on exact '
               'fractions with none'))}
