LESSON = {'topic': "A reading passes through stages (the model's request, the reader's extraction, the calculator's "
          'inputs, the sheet), each with a closed form, and a saved stage is accepted only if deriving it '
          'again from the stage before gives the same thing; how far that check goes is the variation',
 'use_when': 'keeping a reading of a document in stages that are saved and used later (calculated from, '
             'handed on, read back), so that a stage edited alone, a retained extraction or a test fixture '
             'is caught or accepted by code without rereading the document, and so that nothing passes from '
             'one stage to the next that its form does not name',
 'files': ('task.py',),
 'says': 'Point: each stage of a reading has a closed form (every field named and no other, every choice '
         "from a fixed list, and in the model's request no field where a measured number could be typed), "
         'and a saved stage is accepted only when it is what the stage before it gives again: the derived '
         'fields are worked out once more from what was kept and must be equal. The check needs no source, '
         'so a retained extraction or a synthetic fixture can be calculated from, and a stage changed after '
         'it was made is refused with a code and the field. A check of this kind proves that the saved '
         'stages agree with one another, not that a quotation is in the real source: that was checked when '
         'the reader ran. Four families of measurement show how far such a check can go; each is built '
         'twice, once for each kind of evidence, with the same code.\n'
         'Concentration window (this file): the whole chain. validate_concentration_window_extraction first '
         'requires the selection saved in the extraction to be the selection given, with a matching digest. '
         'Given read_source it reads the sources again, runs the reader and requires an identical '
         "extraction, which re-establishes custody (every workbook member's digest and the geometry of every "
         'association included). Without it, it lays each quoted passage at its own position in an otherwise '
         'blank copy of its source, so the neighbours of a numeral and of a unit can be examined, and '
         'rebuilds every reading, coefficient and the scientific context from those passages; whether a '
         "formula's cache stood behind a cell is taken from the saved reasons, since no workbook is read. "
         "The code's own note on this path says it makes no byte reauthentication. "
         'compile_concentration_window_inputs runs that retained-only check and copies the extraction '
         "losslessly into the calculator's inputs with the extraction's digest and a covariance context that "
         "holds the document's meaning and none of its matrix values; "
         'validate_concentration_window_calculation_inputs requires the inputs to equal what compile gives. '
         'populate_concentration_window begins by checking that its inputs agree among their own parts, and '
         'validate_concentration_window_sheet runs it again and requires the same sheet; because the '
         'arithmetic is exact on fractions the comparison has no tolerance. The five closed forms '
         '(selection, extraction, calculation inputs, sheet, covariance document) are built from one set of '
         'shared definitions, so every stage uses the same definition of a passage, a cell slice, a reading '
         "and a reasons record; the sheet's cell names its unit, formula, meaning, origin, uncertainty "
         'method, interpretation scope and each category of reasons from lists, and its annotation credit '
         'can only be null. This copy has an accessor for each of the five forms; the copy for the other '
         'kind of evidence has the one for the sheet only.\n'
         'Amounts behind a molecular activity (active site): both directions. '
         'validate_active_site_extraction checks every key, that each meaning has the quotes its value '
         'needs, that each unit is one quote or two distinct conflicting ones and agrees with the unit '
         "table, and that each quantity's derived fields (exact value, unavailable reason, both keys, bound, "
         'approximate flag, origin) equal what the reader derives again from the saved number and unit. '
         'active_site_selection_from_extraction rebuilds from the extraction the request the model would '
         'have given, dropping everything code derived; it must pass the closed request form and name '
         'exactly the sources the extraction lists, and validate_active_site_selection requires the saved '
         'request to equal it. Checking both ways catches an extraction or a request changed alone. The '
         'calculator begins with this check.\n'
         'Product and cofactor (product coupling): everything from the kept tokens. '
         'validate_product_coupling_extraction re-derives from the record alone each raw token from its '
         'selector, the byte positions and measurement key, the exact value, float and reason (a '
         "non-detection, a range, an approximation, a plain number), each unit's canonical form and "
         "multiplier, the quote count of each meaning, the stoichiometric account's model key, and the "
         "covariance's owners, units, basis, symmetry and positive semidefiniteness. The reader calls it on "
         'its own result, so the reader can never make what it would refuse, and the calculator calls it '
         "first. A retained extraction's numbers are marked derived, a fixture's synthetic, and only a "
         "primary source's reported. The sheet's form fixes each cell's formula and meaning to its component "
         'as constants (product_coupling_cell_schema), so a cell saved under another formula or meaning is '
         'refused, and requires the fourteen qualifications verbatim.\n'
         'Electrical activity (channel): the projection. Three closed forms in a row: the request '
         '(channel_population_schema), the extraction that keeps every number with its token, exact and '
         'float values, unit multiplier, key, span and origin (channel_extraction_schema), and the inputs of '
         'the calculator. channel_calculation_inputs validates the extraction against its form again and '
         'passes on only the values, exact values, measurement keys, covariance, variance status, the kind '
         'of current, the arrangement relation and the origin; the calculator never sees a quote, a witness '
         'or a source, and checks its own numerical inputs at its door. There is no separate re-derivation '
         'of a saved extraction here; the store checks a saved one against its form and its request when it '
         'reads it back.\n'
         "When a designer wants which. Recompute and compare (the window's sheet, the derived fields of a "
         'reading) where the step is pure (no source, clock or model) and its inputs are at hand, so it can '
         'run again cheaply and exactly. Rebuild the request from the extraction (active site) where the '
         'request is saved beside its result and either could be changed alone. Re-establish custody with '
         'the real source (the window with read_source) where it matters that the quotations are in the '
         'source; use the retained-only check where only the saved record is held. Project to a narrower '
         'form (channel) where the next step must see numbers and their keys and nothing it could judge the '
         'source by. When a store reads a saved sheet back, every one of these families checks that the '
         'saved pieces belong together and does not recompute, so that reading returns the committed '
         'result.\n'
         'Fixed numbers: none; the sizes of the closed lists are the forms.',
 'with': ('compile_concentration_window_inputs',
          'validate_concentration_window_calculation_inputs',
          'concentration_window_selection_schema',
          'concentration_window_extraction_schema',
          'concentration_window_calculation_inputs_schema',
          'concentration_window_covariance_schema'),
 'seen_in': (('literature/evolutionary_history_evidence_literature_concentration_window_inputs.py',
              'validate_concentration_window_extraction (with and without read_source; _retained_reader and '
              '_SparseSources), compile_concentration_window_inputs, '
              'validate_concentration_window_calculation_inputs and the five schema accessors built from '
              'shared definitions'),
             ('literature/experimental_activity_evidence_literature_concentration_window_inputs.py',
              "the same reader and checks for the other kind of evidence, with an accessor for the sheet's "
              'form only'),
             ('literature/evolutionary_history_evidence_literature_concentration_window_calculations.py',
              '_self_validate, which populate_concentration_window begins with, and '
              'validate_concentration_window_sheet, which recomputes the sheet and requires it equal'),
             ('literature/experimental_activity_evidence_literature_concentration_window_calculations.py',
              'the same code, in the copy for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_active_site_inputs.py',
              'validate_active_site_extraction, active_site_selection_from_extraction and '
              'validate_active_site_selection: the check in both directions'),
             ('literature/experimental_activity_evidence_literature_active_site_inputs.py',
              'the same checks, in the copy for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_active_site_calculations.py',
              'populate_active_site_components begins with validate_active_site_extraction'),
             ('literature/experimental_activity_evidence_literature_active_site_calculations.py',
              'the same code, in the copy for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_product_coupling_inputs.py',
              'validate_product_coupling_extraction, called by the reader on its own result; '
              'product_coupling_population_schema and product_coupling_extraction_schema'),
             ('literature/experimental_activity_evidence_literature_product_coupling_inputs.py',
              'the same code, in the copy for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_product_coupling_calculations.py',
              'product_coupling_cell_schema and product_coupling_sheet_schema: formula and meaning fixed per '
              'component, the qualifications required verbatim; populate_product_coupling begins with the '
              'check of the extraction'),
             ('literature/experimental_activity_evidence_literature_product_coupling_calculations.py',
              'the same code, in the copy for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_channel_inputs.py',
              'channel_population_schema, channel_extraction_schema and channel_calculation_inputs: three '
              'closed forms and the projection that leaves every quote behind'),
             ('literature/experimental_activity_evidence_literature_channel_inputs.py',
              'the same code, in the copy for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_channel_calculations.py',
              "_validate: the calculator's own check of its inputs at its door"),
             ('literature/experimental_activity_evidence_literature_channel_calculations.py',
              'the same code, in the copy for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_concentration_window_storage.py',
              'read: checks the saved pieces against one another by digest and runs none of these checks'),
             ('literature/evolutionary_history_evidence_literature_active_site_storage.py',
              'read: checks custody and the relation of selection and extraction without redoing the '
              'derivation')),
 'leads_to': (('literature/lessons/literature_perturbation_inputs/perturbation_population_schema/the_request_form_of_a_reader_has_no_field_for_a_number.py',
               "why the first of these forms, the model's request, has no field where a measured number "
               'could be typed'),
              ('literature/lessons/experimental_activity_evidence_literature_kinetic_validation/validate_saved_kinetic/a_saved_sheet_is_checked_against_what_it_answers_without_rereading_or_recomputing.py',
               'the other design: a saved sheet checked against what it answers, field by field, with no '
               'arithmetic redone'),
              ('literature/lessons/evolutionary_history_evidence_literature_calibration_recovery_inputs/calibration_recovery_extraction_schema/the_record_the_reader_keeps_can_be_checked_again_by_the_calculator_without_the_source.py',
               'the same kind of kept record in the recovery family, which the calculator itself checks '
               'again before it works out any cell'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_storage/LiteratureRateRepository/a_saved_sheet_is_taken_again_on_a_replay_and_on_a_read_by_checks_each_family_chose_how_deep_to_make.py',
               "how deep each family's store checks a saved sheet when it reads it back, from parts checked "
               'against parts to the calculator run again'),
              ('literature/lessons/evolutionary_history_evidence_literature_channel_calculations/populate_channel_components/a_derived_quantity_with_a_physical_meaning_is_filled_only_under_the_premise_the_source_states.py',
               'what the calculators of these four families make from the checked stages, and what an unmet '
               'premise does to each cell'))}
