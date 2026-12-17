LESSON = {
    "topic": "The uncertainty of a partly corrected quantity comes from a joint covariance block that covers exactly its own "
             "operands, is first order, excludes the separate residual, and is never completed from a smaller or larger block",
    "use_when": "giving a variance to a derived quantity when a source supplies a covariance for some of the measurements "
                "(a rate with its amount) but not for all those a fully corrected quantity needs, so that the partial "
                "quantity keeps an uncertainty without it being passed off as the uncertainty of the fully corrected one",
    "files": ("task.py",),
    "says": (
        "Point: beside the cells of the correction model, populate_compiled_assay adds a propagated variance and a "
        "propagated standard uncertainty for three estimands, each from the joint covariance of its own operands: the "
        "measured endpoint per selected amount (q, E), the same calibrated (q, k, E), and the corrected activity (all six). "
        "A partly corrected quantity can then have a supported uncertainty while a contamination or condition "
        "correction is still unknown.\n"
        "Which block. The sheet may hold several covariance documents, each a joint block over some roles. For an "
        "estimand the first block whose roles include all of the estimand's roles is used; the covariance entries are "
        "read by role from it, whatever order the block lists them in. With no block at all the cell is empty "
        "(component_covariance_unreported); with blocks but none covering the roles, "
        "component_joint_covariance_not_supplied; with a block of unknown status, component_covariance_status_unknown. "
        "A larger block serves a smaller estimand by taking its sub-matrix; a smaller block is never extended with "
        "assumed independence (a missing covariance is never taken as zero).\n"
        "The arithmetic. The gradient of the estimand with respect to its operands is computed exactly on fractions from "
        "the effective operand values, and the variance is the quadratic form with the block, first order. A negative "
        "result is empty (invalid_propagated_variance) and is never clipped. The cells name the covariance document, the "
        "order of its roles, the operand keys, its variance status and origin, and say that the model is first-order "
        "propagation. They exclude the distinct residual variability and the uncertainty of other estimands, as the "
        "meaning of each cell says. Nothing is propagated when an operand of the estimand was replaced by an identity of "
        "an already applied stage (covariance_for_bypassed_correction_stages_unimplemented) or when q is a native "
        "normalized rate (normalized_native_uncertainty_not_selected).\n"
        "The total of the corrected activity (effect variance, its square root, precision, source profile and presence "
        "index) is different: it needs the full six-role block and the separate residual variance as well. When the "
        "full block is missing the total cells are emptied with the reason even if the corrected activity is populated, "
        "so the uncertainty of a partial quantity is never read as the uncertainty of the fully corrected one. When a "
        "full block is present the sheet's variance status is unknown if the source says unknown, estimated if the "
        "block or the source says estimated, and known otherwise; the presence cells still need 'known' and the "
        "declared observation model, as the lesson on the calculator says.\n"
        "Circumstance: use per-estimand blocks when sources print the covariance of the measurements of one titration or "
        "one rate and not of every operand; use the single six-by-six covariance of the calculator it wraps when the full "
        "joint is supplied, as then the total is filled.\n"
        "Fixed numbers: none takes a decision; the number of roles of each estimand is the formula's own."
    ),
    "seen_in": (
        ("literature/evolutionary_history_evidence_literature_compiled_assay_inputs.py",
         "_covariance_blocks: what a block must be (owners, units, dependency keys, symmetry, positive semidefinite) "
         "before it reaches this function"),
        ("literature/evolutionary_history_evidence_literature_compiled_assay_storage.py",
         "compiled_assay_cells_schema: the uncertainty record each cell holds (estimand component, scope, "
         "covariance document, role order, operand keys, status, origin, model)"),
    ),
    "leads_to": (
        ("literature/lessons/evolutionary_history_evidence_literature_activity_calculations/populate_corrected_activity/"
         "the_uncertainty_of_a_corrected_rate_comes_only_from_a_supplied_covariance.py",
         "the calculator's own uncertainty of the fully corrected rate, from a six-by-six covariance"),
        ("literature/lessons/evolutionary_history_evidence_literature_activity_calculations/populate_corrected_activity/"
         "a_presence_score_is_given_only_under_a_declared_model_and_stays_a_proposed_index.py",
         "the profile and index cells that still need the full block, a known variance and a declared model"),
    ),
}
