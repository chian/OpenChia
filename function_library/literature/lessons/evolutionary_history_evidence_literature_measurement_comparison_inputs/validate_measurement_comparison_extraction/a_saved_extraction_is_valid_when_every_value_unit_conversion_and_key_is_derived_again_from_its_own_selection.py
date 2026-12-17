LESSON = {'topic': 'A saved extraction is valid when every number, unit scale, conversion multiplier, owner key and '
          'covariance block in it can be derived again from the selection kept beside it, with no source '
          'read, and the compiled inputs carry keys that make one comparison one contribution',
 'use_when': 'checking a stored reading of a document before anything is calculated from it or handed on, so '
             'that a record that was edited, truncated or assembled from other pieces is refused, and so '
             'that the same two printed measurements under one assertion are known as one comparison '
             'wherever they were selected',
 'files': ('task.py',),
 'with': ('compile_measurement_comparison_inputs', 'validate_measurement_comparison_calculation_inputs'),
 'says': 'Point: validate_measurement_comparison_extraction(extraction) re-derives, field by field, what the '
         'reader would have saved from the selection stored in the same record, and raises a contract error '
         'naming the field when any part differs. It reads no source and recomputes no scientific value; it '
         'checks that the saved pieces belong together. The pattern of this check is in the lesson on the '
         'check of a saved sheet; this is what it holds here.\n'
         'What is checked. The record fits its closed schema; the list of sources equals the retained '
         "artifacts and holds the selection's source. For each role: the saved selection equals the selected "
         'one, role and origin agree (synthetic when the source kind is a synthetic fixture, reported '
         'otherwise), each saved witness has the length of its quote and belongs to a retained artifact, the '
         "numeral's token is the slice of the quote its offsets name, its owner key is made again from the "
         'artifact and the byte span, its exact and float values agree, its meanings equal the chosen '
         'values, and the reasons required by a meaning are present (a non-detection, unknown semantics, a '
         'bound or a range must carry its reason, so a number that cannot be used as a point cannot be saved '
         'without saying so). The canonical value must equal the native value times the scale derived again '
         'from the selected unit text alone (comparison_native_unit_conversion_mismatch). The physical '
         "identity and dependency keys are made again. Each relationship's value and quotes equal the "
         'selected ones. Each conversion is derived again from its saved coefficient readings: each reading '
         'is checked to be the slice of its own saved field, with its owner key, and is read again from that '
         'field alone under a local identity, so a source fragment is never passed off as the whole bytes of '
         'the original; the multiplier saved must equal the one derived (the common coefficient over the '
         'detected one, both positive, status supported and direction the same). Covariance blocks are '
         'rebuilt from the document text they kept and must equal what is saved; their artifact must be a '
         'retained one; an unavailable block must carry a reason; overlapping blocks must agree. Finally, '
         'quantities that share an owner or a physical identity must agree in value, unit and meaning.\n'
         'compile_measurement_comparison_inputs(extraction) validates the extraction first and then makes '
         "the inputs the calculator takes: the estimates' values without their selections, the conversions, "
         'relationships and covariance blocks, and two keys. The assertion key is the identity of the '
         'assertion selected. The contribution key is the identity of the assertion together with the sorted '
         'owner keys of the left and right estimates, so the same two printed measurements compared under '
         'the same assertion are one contribution wherever and however often they were selected, and the '
         'cells of one comparison share it. validate_measurement_comparison_calculation_inputs checks the '
         'compiled inputs the same way (the saved values against the selection, the conversions, the '
         'relationships, the covariance blocks), requires every multiplier to be positive and supported, and '
         'requires both keys to equal the ones derived again.\n'
         'Fixed numbers: none.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_measurement_comparison_calculations.py',
              'populate_measurement_comparison starts by validating its inputs with the last of these '
              'checks, and gives the cells of the comparison the contribution key made here (the cells of '
              'the optical correction get a key of their own)'),
             ('literature/evolutionary_history_evidence_literature_measurement_comparison_storage.py',
              'populate runs read, compile and calculate in one call; read (of a saved sheet) requires the '
              'saved inputs to equal what the saved extraction holds')),
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_kinetic_validation/validate_saved_kinetic/a_saved_sheet_is_checked_against_what_it_answers_without_rereading_or_recomputing.py',
               'the general check of a saved sheet that this one instances: the selection, the reading and '
               'the calculation checked to belong together, with no source read and nothing recalculated'),
              ('literature/lessons/evolutionary_history_evidence_literature_measurement_comparison_calculations/validate_measurement_comparison_sheet/a_saved_comparison_sheet_is_valid_when_it_matches_its_schema_and_equals_what_its_inputs_produce.py',
               'the check of the sheet made from these compiled inputs, which calculates it again and '
               'requires the saved sheet to be equal'),
              ('literature/lessons/evolutionary_history_evidence_literature_measurement_comparison_calculations/populate_measurement_comparison/two_reports_of_one_quantity_are_put_on_one_scale_and_compared_in_steps_each_open_only_under_what_it_needs.py',
               'what the calculator makes of the compiled inputs, and how the contribution key made here '
               'marks every cell of one comparison'),
              ('literature/lessons/experimental_activity_evidence_literature_measurement_comparison_calculations/populate_measurement_comparison/the_path_of_a_comparison_from_a_models_selection_to_a_cell_a_judge_reads.py',
               "the whole path this check is the third step of, from the model's selection to the saved cell "
               'a judge reads'))}
