LESSON = {
    "topic": "The input of a calculator is a closed form in which every field is required, what is not known is written "
             "as an explicit null or 'unknown', and a stated relationship must come with a witness",
    "use_when": "defining what a calculator accepts when its numbers come from a document read by a reader: closed "
                "shape, nothing defaulted, and unknown, unreported and not supplied kept apart so each can be refused "
                "or carried on its own terms",
    "files": ("task.py",),
    "says": (
        "validate_binding_interaction_inputs(inputs) checks the one shape the four-cell calculator accepts and returns "
        "a detached copy; it checks representations, and says nothing of whether a source is true or who may read it. "
        "Every level has exactly its fields (a missing or extra field is refused, closed_fields_required), so a "
        "caller cannot leave a field out and have a default stand in.\n"
        "What is unknown is said, not omitted. A role with no operand is null. An operand whose parameter is printed "
        "as not reported has relation unreported and a null value; any other operand has a finite positive value and a "
        "relation among eq, lt, le, gt, ge. Context fields and canonical identities are source text or null, each "
        "null meaning unknown. Uncertainty is null (not supplied) or a closed object, and null is distinct from the "
        "supplied statistic unreported. A symmetric spread may belong to sd, sem or unspecified and may itself be null "
        "(a known statistic with an unavailable magnitude); a confidence interval has no symmetric spread, its "
        "interval may be null or two individually nullable endpoints (an endpoint outside the positive domain is "
        "retained, a missing one never means infinity, two given endpoints must be ordered), and its confidence level "
        "may independently be null but is a probability strictly between 0 and 1 when given. Counts are integers of "
        "at least one and an exact count cannot be below the minimum count. An unreported parameter can carry no "
        "uncertainty statistic other than unreported.\n"
        "A relationship (within each form, ligand correspondence, parameter definition, separate assays, common "
        "conditions) has a status from a short closed list in which unknown is always allowed; any status other than "
        "unknown must come with at least one witness, a source passage named as a byte span of text, a table cell or "
        "an image region. A claim with no witness is refused.\n"
        "The calculator decides, from these fields alone, which cells to fill and which to leave empty with a "
        "reason, and an unknown it is shown (null, unknown, unreported) is what it names as that reason. Refusing a malformed input loudly (an error "
        "with a code and the field) is different from the unmet scientific prerequisites of a valid input, which "
        "never raise; they empty the cells that need them.\n"
        "Fixed numbers: none takes a decision; the minimum of one is the least a count can be."
    ),
    "seen_in": (
        ("literature/evolutionary_history_evidence_literature_binding_interaction_calculations.py",
         "_uncertainty and _witness: the closed uncertainty object and the three kinds of witness"),
        ("literature/evolutionary_history_evidence_literature_binding_interaction_inputs.py",
         "the reader calls this validator on the inputs it assembles, so a reader and a calculator cannot drift apart"),
        ("literature/experimental_activity_evidence_literature_binding_interaction_calculations.py",
         "the same code for the other kind of evidence; only an import line differs"),
    ),
    "leads_to": (
        ("literature/lessons/evolutionary_history_evidence_literature_rate_native_inputs/native_pair_reason/"
         "two_values_of_one_quantity_are_compared_only_when_the_source_states_what_makes_them_comparable.py",
         "what the calculator does with the fields once they are accepted"),
    ),
}
