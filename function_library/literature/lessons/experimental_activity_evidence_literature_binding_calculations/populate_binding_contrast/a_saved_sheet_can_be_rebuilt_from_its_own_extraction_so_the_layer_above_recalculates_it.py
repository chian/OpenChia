LESSON = {
    "topic": "A descriptive sheet that carries its own extraction and is made by deterministic code, so a layer built "
             "on it can rebuild it and refuse it unless the rebuilt sheet is identical",
    "use_when": "building a second calculation on top of a saved sheet (a statistical model, a second scoring) where the "
                "upper layer must not rest on a sheet that was edited, saved by other code or saved under an older "
                "version of the calculation",
    "files": ("task.py",),
    "says": (
        "This is the calculator of the binding store that the family registers and that the model layer imports. What it "
        "computes is taught in the lessons of the same calculator in the other evidence copy (listed under leads_to): "
        "ten cells, a printed limit keeping its direction, one physical cell counted once, the cells that need an "
        "observation model left empty with their reason. What is particular to building it this way is that the sheet "
        "can be made again.\n"
        "The returned sheet holds the extraction it was made from (the parameter kind, the unit, the uncertainty basis, "
        "the stated minimum experiment count, the reference and test rows), and populate_binding_contrast makes the same "
        "sheet from the same extraction every time: no clock, no random choice, no outside read, and every cell's "
        "formula, origin and reason is a fixed string. The model layer relies on this. Before it adds anything it takes "
        "the extraction back out of the saved sheet, calls populate_binding_contrast on it and compares the two "
        "serializations (keys sorted, no non-finite numbers allowed); if they differ it refuses the sheet "
        "(binding_sheet_recalculation_mismatch). So what the upper layer builds on is a sheet the calculator itself "
        "would make, checked by recalculating, not trusted because it was stored.\n"
        "The model layer also calls this module's own selection of an arm, its search for cells read two ways and its "
        "naming of a physical cell, so that the arm a supplied covariance is said to describe is exactly the arm this "
        "sheet selected, and 'the same measurement' is decided in one place.\n"
        "Use it when a saved result will have another layer put on it: keep the inputs in the saved sheet, make the "
        "calculation deterministic and its serialization canonical, and have the upper layer rebuild before it relies. "
        "Where nothing is built on a sheet, there is no need to carry the extraction in it.\n"
        "Fixed numbers: none."
    ),
    "shows": (
        "import json\n"
        "from function_library.literature.experimental_activity_evidence_literature_binding_calculations import populate_binding_contrast\n"
        "def row(value, ligand, index):\n"
        "    source = {'source_ref': 's1', 'artifact_ref': 'a1', 'representation': 'primary_table', 'table_id': 't1',\n"
        "              'row_index': index, 'locator': {'row_index': index, 'column': 'IC50'}, 'expression': 'printed'}\n"
        "    return {'value': value, 'relation': 'eq', 'reported_spread': None, 'origin': 'reported', 'source': source,\n"
        "            'subject': 'P', 'state': 'apo', 'experiment': 'competition', 'ligand': ligand}\n"
        "def extraction(test_value):\n"
        "    return {'version': 'binding_parameter_extraction', 'parameter_kind': 'ic50', 'unit': 'nM',\n"
        "            'uncertainty_basis': 'unknown', 'minimum_experiment_count': None,\n"
        "            'reference_rows': [row(10.0, 'L1', 0)], 'test_rows': [row(test_value, 'L2', 1)]}\n"
        "def text(sheet):\n"
        "    return json.dumps(sheet, sort_keys=True, allow_nan=False)\n"
        "saved = populate_binding_contrast(extraction(40.0))\n"
        "print(text(saved) == text(populate_binding_contrast(extraction(40.0))))\n"
        "print(text(saved) == text(populate_binding_contrast(extraction(41.0))))\n"
    ),
    "runs": "python",
    "seen_in": (
        ("literature/experimental_activity_evidence_literature_binding_models.py",
         "_validated_sheet takes the extraction back out of a saved sheet, calls populate_binding_contrast and refuses "
         "the sheet unless the serializations are identical; _selected and _operand_keys use this module's _select, "
         "_conflicting_identities and _physical_identity"),
        ("literature/experimental_activity_evidence_literature_binding_storage.py",
         "LiteratureBindingRepository.populate calls this function and saves the sheet it returns, with its extraction"),
    ),
    "leads_to": (
        ("literature/lessons/evolutionary_history_evidence_literature_rate_native_inputs/native_pair_reason/"
         "two_values_of_one_quantity_are_compared_only_when_the_source_states_what_makes_them_comparable.py",
         "what the calculator computes, which cells it leaves empty and how they meet the grader (the same code in the other evidence copy)"),
        ("literature/lessons/evolutionary_history_evidence_literature_binding_calculations/populate_binding_contrast/a_printed_limit_keeps_its_direction_through_the_ratio.py",
         "how an arm printed as a limit passes through the arithmetic"),
        ("literature/lessons/evolutionary_history_evidence_literature_binding_calculations/populate_binding_contrast/one_physical_cell_counts_once_and_a_conflict_empties_the_arm.py",
         "how the one reading of each arm is chosen, which the model layer reuses"),
        ("literature/lessons/experimental_activity_evidence_literature_binding_models/populate_binding_model/a_likelihood_ratio_only_under_a_declared_model_and_a_supplied_covariance.py",
         "the layer that rebuilds this sheet and adds the model cells"),
    ),
}
