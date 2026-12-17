LESSON = {
    "topic": "The request that has a recovery pair read: the source, six quoted descriptions of the experiment, three "
             "readings from closed lists (what the control is, whether it applies, what the spread is), the four "
             "numbers as spans and the units as spans, and no field for a measured value",
    "use_when": "designing the closed form an Episode fills to have a spike or standard recovery read from a paper, where "
                "the Episode must say what was added, what was measured and what each printed number is, and must not "
                "be able to type any of the numbers",
    "files": ("task.py", "episode.py"),
    "says": (
        "calibration_recovery_population_schema() is the closed form of one reader call for this family, and every "
        "field is required; the six literals, the four numbers and the two units may be null. It holds: source_ref and source_kind (a primary source, a retained "
        "extraction or a synthetic fixture, which decides whether the numbers count as reported, derived or "
        "synthetic); six literals each a quoted span or null, which say what the experiment is (experiment, analyte, "
        "matrix, endpoint, blank_treatment and expected_quantity_basis, the last the source of the expected "
        "quantity); three readings, each a value from a closed list with the quoted spans that support it "
        "(control_kind: reporter_standard, enzyme_activity_spike, unknown, conflicting; applicability: "
        "same_matrix_same_endpoint_supported, different_matrix_or_endpoint, unknown, conflicting; spread_kind: SD, "
        "SEM, unspecified, unknown); four numbers (nominal, measured, measured_spread, reported_recovery), each a "
        "selector, which is the passage that holds it and the character positions of the numeral inside it, or null; "
        "shared_unit, the span that gives the unit of the amounts and their spread; and reported_recovery_unit, "
        "whether the stated recovery is a fraction or a percent, with the span that says so.\n"
        "There is no field for a number: the Episode says where the expected amount and the measured amount are and what "
        "they mean, and the reader reads their value from the source's bytes. The instruction for this family asks "
        "the Episode to establish what was added or prepared, what was measured, the matrix, the endpoint, the blank "
        "treatment and where the expected quantity came from; to tell a reporter-standard recovery from an "
        "enzyme-activity spike; and not to take a common unit or a neighbouring table row as proof that two "
        "quantities are the intended comparison. It also asks that the kind of spread (SD, SEM, unspecified) be kept "
        "as printed and that no missing uncertainty, blank or correction factor be assumed. A quotation that matches "
        "the source is custody of the words, not proof of what they mean: the closed lists keep 'unknown' available, "
        "and a reading with no span is refused except 'unknown'.\n"
        "Fixed numbers: a reading needs one quoted span, 'conflicting' needs two different spans and 'unknown' needs none; the "
        "Episode still chooses the reading, so no decision is taken from it. The lists are the vocabulary the calculator and the rows use."
    ),
    "shows": (
        "from function_library.literature.evolutionary_history_evidence_literature_calibration_recovery_inputs import calibration_recovery_population_schema\n"
        "schema = calibration_recovery_population_schema()\n"
        "print(sorted(schema['properties']))\n"
        "print(schema['properties']['control_kind']['properties']['value']['enum'])\n"
        "print(schema['properties']['spread_kind']['properties']['value']['enum'])"
    ),
    "runs": "python",
    "seen_in": (
        ("literature/literature_calibration_recovery_prompt.py",
         "CALIBRATION_RECOVERY_TASK is the instruction shown with this form: what to establish, what not to assume"),
        ("literature/evolutionary_history_evidence_literature_calibration_recovery_storage.py",
         "populate takes these arguments, validates them against this form and saves them as the selection beside the sheet"),
        ("literature/experimental_activity_evidence_literature_calibration_recovery_inputs.py",
         "the same form for the other kind of evidence; the code is the same"),
    ),
    "leads_to": (
        ("literature/lessons/literature_perturbation_inputs/perturbation_population_schema/"
         "the_request_form_of_a_reader_has_no_field_for_a_number.py",
         "the principle of the request form every family follows"),
        ("literature/lessons/evolutionary_history_evidence_literature_calibration_recovery_inputs/"
         "read_calibration_recovery_inputs/a_unit_must_be_a_whole_printed_token_that_agrees_with_the_shared_unit.py",
         "what the reader does with the unit spans and the number selectors"),
    ),
}
