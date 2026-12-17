LESSON = {'topic': 'A covariance of the selected estimates is a document of its own, read as exact fractions, and '
          'kept as available only if it names the very estimates, units and dependencies read, is symmetric '
          'and is positive semidefinite; otherwise it is kept as an unavailable block with its reason',
 'use_when': 'accepting a covariance (or any matrix of uncertainties) that a source or a derivation supplies '
             'for several estimates, where a wrong or mismatched matrix would silently give a false '
             'variance, and where a bad document must be reported rather than crash the read or be quietly '
             'dropped',
 'files': ('task.py',),
 'says': 'Point: read_measurement_comparison_inputs takes the references of covariance documents in the '
         'selection and reads each one into a block. The block is either available, with an exact matrix '
         'that the calculator may use, or unavailable, with the reason it was not accepted. A bad document '
         'never raises and is never dropped: it becomes an unavailable block, so the cell that needed a '
         'covariance can say why it is empty. (That a covariance is accepted only for the exact measurements '
         'it describes is the pattern lesson on covariance ownership; this lesson is the reading of the '
         'document in this family.)\n'
         "The document is JSON from the retained source's own bytes, with fixed fields: the roles it covers, "
         'the owner key, unit and dependency keys of each, the matrix (or null), a basis that must be the '
         'joint covariance of the selected estimates, a variance status (known, estimated or unknown), an '
         'origin (reported, derived, synthetic), the systematic coverage it declares, and a derivation (a '
         'reported estimator covariance, an exact linear transform, estimated from observations, a synthetic '
         'model). Numbers are parsed straight to exact fractions; a duplicated key, a non-finite constant, '
         'text that is not JSON or not UTF-8, or a field set that is not exactly the fixed one makes an '
         'unavailable block (covariance_json_invalid, covariance_basis_status_invalid).\n'
         'The checks, in order: the roles must be a non-empty list of distinct known roles; every covered '
         'role must be one that was read with a canonical value (covariance_estimate_owner_unavailable); the '
         "document's owner keys, units and dependency keys must equal those of the estimates as read, so "
         'that a matrix made for other numbers is never attached to these '
         '(covariance_owner_unit_dependency_mismatch); the matrix must be square, of the right size, all '
         'exact numbers, exactly symmetric and positive semidefinite (covariance_invalid_shape, '
         'covariance_nonfinite_numeric, covariance_not_symmetric, covariance_not_positive_semidefinite); and '
         'two roles that are one owner must have identical rows and columns. Positive semidefiniteness is '
         'decided by exact elimination with pivoting, so there is no tolerance: a negative diagonal fails, '
         'and when no positive pivot is left the rest must be exactly zero. A document whose variance status '
         'is unknown is kept with its matrix but unavailable (covariance_status_unknown).\n'
         'Two blocks that give different values, or different statuses, for the same estimates are both made '
         'unavailable (covariance_overlap_conflict) rather than one being chosen. The calculator then uses '
         'only available blocks that cover any of the estimates a cell needs, requires them together to give '
         'every pair of those estimates and the matrix over exactly those estimates to be positive '
         'semidefinite, and calls the result estimated if any block was.\n'
         "The block keeps the document's text, so a saved sheet can be checked later by reading the block "
         'again from that text; if the bytes could not be decoded, the block is unavailable and holds no '
         'text and no numbers, and an available block without its text is refused when checked.\n'
         'Fixed numbers: none; exactness replaces any tolerance.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_measurement_comparison_calculations.py',
              '_covariance_for takes the available blocks that overlap the needed estimates and builds the '
              'matrix of the roles a cell uses; its reasons are what an empty variance cell says'),),
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_binding_models/binding_model_operand_keys/a_covariance_belongs_to_named_physical_measurements.py',
               'why a covariance is tied to its estimates by keys made from the physical measurements, and '
               'why two distinct keys never show that two measurements are independent'),
              ('literature/lessons/evolutionary_history_evidence_literature_measurement_comparison_calculations/populate_measurement_comparison/a_difference_is_standardized_and_combined_only_from_a_supplied_joint_covariance.py',
               'what the calculator does with the available blocks: how it joins them into the matrix a cell '
               'needs and works the variance of the difference, the standardized difference and the combined '
               'estimate from it'),
              ('literature/lessons/experimental_activity_evidence_literature_compiled_assay_inputs/read_compiled_assay_inputs/a_covariance_document_is_checked_on_floats_with_an_allowance_or_on_fractions_with_none.py',
               'the same acceptance of a covariance document made in two forms, on floats with an allowance '
               'or on exact fractions with none, and when each is the right one'),
              ('literature/lessons/experimental_activity_evidence_literature_measurement_comparison_calculations/populate_measurement_comparison/the_path_of_a_comparison_from_a_models_selection_to_a_cell_a_judge_reads.py',
               "the whole path of a comparison this reading is part of, from the model's selection to the "
               'saved cell a judge reads, and where the covariance blocks go after the reader'))}
