LESSON = {
    "topic": "The request that has a binding sheet made: a source, five literal labels and the parameter kind, plus the "
             "Episode's own reading of the assay design and of how the protein was arranged, each backed by quoted spans",
    "use_when": "asking for a calculation on a table of fitted parameters where the Episode must say what experiment it "
                "is, and where what it believes about the design (a competition or a direct isotherm; one preparation or "
                "separate ones) must be shown to rest on the document's own words",
    "files": ("task.py",),
    "says": (
        "binding_population_schema is the closed form the Episode fills: source_ref and representation (a retained "
        "transcription of an image, a primary table, or a synthetic fixture), the literal subject, state and experiment "
        "labels, the reference and test ligand labels, the parameter kind (ic50 or reported_hill_kd), the design "
        "(equilibrium_competition, direct_binding_isotherm, other, unknown, conflicting), the protein arrangement "
        "(single_preparation, separate_preparations, protein_mixture, unknown, conflicting), and a list of "
        "interpretation witnesses, each a span of a source's bytes (source, original or text representation, start, end) "
        "with its quote. It has no field for a number: the numbers are read from the table's bytes by the reader, and the "
        "labels are matched literally with no aliasing.\n"
        "The design and the arrangement are the Episode's interpretation, recorded beside the sheet and passed on with "
        "every cell; they change no arithmetic. What the form demands of them is the part particular to this family: "
        "'unknown' is a complete answer and needs no witness; any other value needs at least one witness; 'conflicting' "
        "(the document says two things) needs at least two different spans. A quote must equal the bytes at its span, "
        "and a bad quote is refused rather than repaired.\n"
        "Why: the instruction asks the Episode to establish whether the parameter is a competition IC50 or a direct Kd and whether protein species coexist in one preparation or were tested separately, and to keep them apart in the comparison; the witnesses let a reader check each answer against the document's own words.\n"
        "Fixed numbers: none. The counts of witnesses (one, two for 'conflicting') only say that support is present; the Episode still chooses every value."
    ),
    "seen_in": (
        ("literature/evolutionary_history_evidence_literature_assay_inputs.py",
         "_witness_schema and the witness check: a span of the retained bytes whose quote must match exactly"),
        ("literature/literature_binding_prompt.py",
         "BINDING_TASK is the instruction that tells the Episode which meanings to establish (the tracer and competitor, "
         "the fitted parameter and its model, whether protein species coexist)"),
    ),
    "leads_to": (
        ("literature/lessons/literature_perturbation_inputs/perturbation_population_schema/the_request_form_of_a_reader_has_no_field_for_a_number.py",
         "the same request-form principle for the other families"),
        ("literature/lessons/evolutionary_history_evidence_literature_binding_storage/LiteratureBindingRepository/a_transcribed_table_is_accepted_only_with_its_original_image_in_custody.py",
         "what happens next when the table is a transcription of an image"),
    ),
}
