LESSON = {
    "topic": "The record the reader keeps holds each number with its native and converted values, its byte positions and "
             "its measurement key, so that the calculator can check it again and refuse an edited record without "
             "opening any source",
    "use_when": "designing what a reader hands to a calculator when the calculator may receive a record that was kept "
                "earlier (a retained extraction, a fixture, a saved sheet) and must refuse one that no longer agrees "
                "with itself, though it cannot read the source",
    "files": ("task.py",),
    "says": (
        "calibration_recovery_extraction_schema() is the closed shape of what read_calibration_recovery_inputs returns: "
        "the source and artifact references; the six literals each with its value and the witness that holds it; the "
        "three readings with their quotes; the shared unit and the recovery unit each with the printed text, the base "
        "unit and the exact multiplier; for each of the four numbers the selector, the printed token, the native "
        "value as a float and as an exact fraction, the value in the base unit as both, the unit, the byte positions "
        "of the numeral, the measurement key and the origin; the origins; every source touched; and the limits that "
        "hold of every extraction. A record is complete enough to be checked without reading anything.\n"
        "The calculator does that check first (its _validate, run by populate_calibration_recovery): the fields are "
        "exactly these; the source named is among those touched; every quotation's byte length equals its span; the "
        "origin matches the kind of source; each literal equals its quote; each reading has the quotes it needs (one, "
        "two for 'conflicting', none for 'unknown') and a unit's printed text equals its quote and parses to the unit "
        "and multiplier kept (a stated recovery's unit to 1 or 1/100); and for each number the printed token equals "
        "its exact fraction and its float, a spread is not negative, the converted value is the native value times "
        "the unit's multiplier, the selector's positions fall inside its quotation, the byte positions follow from "
        "them, and the measurement key is the one that those positions of that artifact give. Any disagreement "
        "refuses the record with a named code (calibration_number_record_mismatch, calibration_conversion_record_mismatch, "
        "calibration_measurement_binding_mismatch and the like). It cannot tell whether a quotation is what the source "
        "holds: that was checked when the reader ran, and again when a saved sheet is read back against its sources.\n"
        "So a retained extraction or a synthetic fixture can be calculated from with no source at all; the numbers of "
        "the first are marked derived and those of the second synthetic, and only a primary source's are marked "
        "reported.\n"
        "Fixed numbers: none."
    ),
    "shows": (
        "from function_library.literature.evolutionary_history_evidence_literature_calibration_recovery_inputs import read_calibration_recovery_inputs\n"
        "from function_library.literature.evolutionary_history_evidence_literature_calibration_recovery_calculations import populate_calibration_recovery\n"
        "text = b'Spike recovery. Expected 50 pmol. Measured 46 pmol. SD 2 pmol. Reporter standard added to plasma.'\n"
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
        "        'nominal': number('Expected 50 pmol', '50'), 'measured': number('Measured 46 pmol', '46'),\n"
        "        'measured_spread': None, 'reported_recovery': None, 'shared_unit': span('pmol'),\n"
        "        'reported_recovery_unit': None, 'spread_kind': {'value': 'unknown', 'witnesses': []}}\n"
        "record = read_calibration_recovery_inputs(args, read_source=lambda r, rep: {'artifact_ref': 'artifact_' + 'b' * 24, 'content': text})\n"
        "print(populate_calibration_recovery(record)['cells']['recovery']['value'])\n"
        "record['observations']['measured']['native_value'] = 47.0\n"
        "try:\n"
        "    populate_calibration_recovery(record)\n"
        "except Exception as error:\n"
        "    print(error.code, error.field)"
    ),
    "runs": "python",
    "seen_in": (
        ("literature/evolutionary_history_evidence_literature_calibration_recovery_calculations.py",
         "_validate re-checks the record field by field before any cell is made"),
        ("literature/evolutionary_history_evidence_literature_calibration_recovery_storage.py",
         "_sheet_schema embeds this record in the saved sheet, and the saved sheet's bindings are re-checked against the "
         "sources when it is read back"),
        ("literature/experimental_activity_evidence_literature_calibration_recovery_inputs.py",
         "the same record for the other kind of evidence; the code is the same"),
    ),
    "leads_to": (
        ("literature/lessons/evolutionary_history_evidence_literature_rate_native_inputs/native_pair_reason/"
         "two_values_of_one_quantity_are_compared_only_when_the_source_states_what_makes_them_comparable.py",
         "what the calculator makes from a record that passes"),
    ),
}
