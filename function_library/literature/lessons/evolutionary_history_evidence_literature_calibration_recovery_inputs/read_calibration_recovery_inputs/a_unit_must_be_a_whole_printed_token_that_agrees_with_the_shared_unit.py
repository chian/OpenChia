LESSON = {
    "topic": "A unit is accepted only as a whole printed token that agrees with the shared unit, scaled by exact "
             "fractions to one base unit, and a stated recovery is a percent or a fraction and never an amount",
    "use_when": "reading amounts (or rates) and a stated percentage from a paper where one header or sentence gives a "
                "unit to many numbers, and a number may carry a different unit beside it, so that no number is read "
                "in a unit the source did not print for it",
    "files": ("task.py",),
    "says": (
        "read_calibration_recovery_inputs(arguments, read_source=...) keeps what the Episode selected, after checking "
        "each span against the bytes read_source returns (the callback owns the authorization of the source; this "
        "reader acquires nothing). What is particular to this family is its handling of units.\n"
        "The shared unit is a span of its own, read with the characters around it within the same table field. It is "
        "refused as partial_source_unit when a letter or a unit mark comes just before it or a letter, a digit or a "
        "unit mark just after it (a selected 'mol' cut from 'nmol' or from 'mol/min'), and a bare '1' is refused "
        "when a digit or a sign touches it. It must be one of a closed table of spellings (pmol, "
        "nmol, umol and the 'mole' spellings, alone or per minute, with 'min-1' written either way), each with an exact "
        "multiplier to nmol or nmol/min (1/1000, 1, 1000); a spelling not in the table is "
        "unsupported_calibration_unit and is never converted by guess. The record keeps the unit as printed, the base "
        "unit and the multiplier, and each number keeps both its native value and its value in the base unit as an "
        "exact fraction.\n"
        "A number's own unit overrides nothing. If the text right after a number carries an amount unit that differs "
        "from the shared unit after conversion, or a percent sign or a molar sign, or a unit of the mole family written "
        "in a form outside the table, the call is refused as explicit_calibration_unit_mismatch; "
        "a plus-or-minus sign after the number is not a unit and a number with no unit printed beside it takes the "
        "shared one. The stated recovery is read the other way round: its own unit span must say 'fraction' "
        "(or dimensionless, or 1) or 'percent' (or %, per cent) to match the choice the Episode made, and a percent is "
        "stored as a fraction by 1/100; a percent sign beside it that contradicts the choice, or an amount unit "
        "beside it, is explicit_recovery_unit_mismatch. When no unit span is given the numbers keep no unit and the "
        "calculator empties every amount with shared_unit_not_supplied; the reader supplies none.\n"
        "Each number must be a point: a number printed as an upper limit is refused (point_calibration_number_required; for the "
        "spread, plain_source_point_required), and an approximation, a lower bound, an interval or a relative spread is "
        "refused earlier by the number reader under its own code. Each number gets a measurement key made from "
        "the artifact and the byte positions it was read at, so the same printed number selected in two roles is one "
        "measurement and two equal numbers elsewhere are two. The origin (reported, derived, synthetic) is taken from "
        "the kind of source, and five limits are recorded on every extraction: source quotes do not prove scientific "
        "roles; shared units do not establish comparison linkage; no target measurement is supplied; replicate "
        "independence is not established; denominator uncertainty and covariance are not supplied.\n"
        "Fixed numbers: the multipliers are exact equivalences between spellings of units, and the table of spellings is closed; "
        "none takes a decision from an Episode."
    ),
    "shows": (
        "from function_library.literature.evolutionary_history_evidence_literature_calibration_recovery_inputs import read_calibration_recovery_inputs\n"
        "text = b'Spike recovery. Expected 50 pmol. Measured 46 nmol. SD 2 pmol. Reporter standard added to plasma.'\n"
        "ref = 'source_' + 'a' * 24\n"
        "def span(s):\n"
        "    i = text.index(s.encode())\n"
        "    return {'source_ref': ref, 'representation': 'original', 'start': i, 'end': i + len(s), 'quote': s}\n"
        "def number(sentence, num):\n"
        "    k = sentence.index(num)\n"
        "    return {'witness': span(sentence), 'number_start': k, 'number_end': k + len(num)}\n"
        "args = {'source_ref': ref, 'source_kind': 'synthetic_fixture', 'experiment': span('Spike recovery'), 'analyte': None,\n"
        "        'matrix': span('plasma'), 'endpoint': None, 'blank_treatment': None, 'expected_quantity_basis': None,\n"
        "        'control_kind': {'value': 'reporter_standard', 'witnesses': [span('Reporter standard added')]},\n"
        "        'applicability': {'value': 'unknown', 'witnesses': []},\n"
        "        'nominal': number('Expected 50 pmol', '50'), 'measured': number('Measured 46 nmol', '46'),\n"
        "        'measured_spread': None, 'reported_recovery': None, 'shared_unit': span('pmol'),\n"
        "        'reported_recovery_unit': None, 'spread_kind': {'value': 'unknown', 'witnesses': []}}\n"
        "try:\n"
        "    read_calibration_recovery_inputs(args, read_source=lambda r, rep: {'artifact_ref': 'artifact_' + 'b' * 24, 'content': text})\n"
        "except Exception as error:\n"
        "    print(error.code, error.field)"
    ),
    "runs": "python",
    "seen_in": (
        ("literature/evolutionary_history_evidence_literature_calibration_recovery_calculations.py",
         "turns a missing unit into shared_unit_not_supplied and a unit of the wrong dimension for the control into "
         "control_dimension_mismatch"),
        ("literature/evolutionary_history_evidence_literature_partner_source_fields.py",
         "read_source_number reads each numeral as a whole token and its relation (point or bound), and _unit_contexts "
         "and _unit_continuation read the characters around a unit"),
        ("literature/evolutionary_history_evidence_literature_assay_inputs.py",
         "_Sources, the witness check and the interpretation check (one quote needed for a reading, two for "
         "'conflicting', none for 'unknown') this reader is built on"),
        ("literature/experimental_activity_evidence_literature_calibration_recovery_inputs.py",
         "the same reader for the other kind of evidence; the code is the same"),
    ),
    "leads_to": (
        ("literature/lessons/literature_perturbation_inputs/read_perturbation_inputs/"
         "the_reader_of_a_family_reads_every_number_from_the_bytes.py",
         "the principle of the reader every family follows"),
        ("literature/lessons/evolutionary_history_evidence_literature_calibration_recovery_inputs/"
         "calibration_recovery_extraction_schema/the_record_the_reader_keeps_can_be_checked_again_by_the_calculator_without_the_source.py",
         "what the reader keeps, and how the calculator checks it without the source"),
    ),
}
