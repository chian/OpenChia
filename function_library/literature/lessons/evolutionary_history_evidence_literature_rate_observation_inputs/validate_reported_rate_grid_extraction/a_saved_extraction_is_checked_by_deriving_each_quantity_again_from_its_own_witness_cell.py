LESSON = {'topic': 'A kept extraction is checked without the source: every key, label and quantity is derived again '
          'from the witness cell stored beside it, so a value cannot have been changed apart from the cell '
          'it came from',
 'use_when': 'trusting a result that was read from a document earlier and kept, when the document itself is '
             'no longer opened, and what is kept must still be exactly what the cell it cites would give',
 'files': ('task.py',),
 'says': 'validate_reported_rate_grid_extraction(extraction) is pure: it opens no workbook and no document, '
         "and it returns a copy of the extraction if it holds. (The artifact's bytes are authenticated by "
         'the reader that made the extraction and by the store that keeps it; its docstring says so.) It '
         'checks, in this order: the extraction against its closed schema; that the units are named by their '
         'witnesses; that the sampling interpretation is consistent; that the retained context witnesses are '
         'exactly those the arguments select, in order and without repeats (grid_detached_context_mismatch); '
         "that the custody (the artifact is 'artifact_' plus the workbook's hash, the source and the "
         'worksheet are the ones selected) agrees with the arguments; that the roster of curves and points '
         "is the one the arguments' layout gives; and for every cell witness, that it sits at the address "
         'the layout assigns it, carries the custody of the whole extraction, and says it is a formula cache '
         'exactly when it has a formula.\n'
         'The step to copy is the last one: each stored quantity (status, reason, bound, exact value, exact '
         "limit, origin, key) must equal what _grid_quantity computes from that quantity's own witness. A "
         "kept 'observed' that its witness cell would classify as censored, or a changed exact value, is "
         'refused (grid_detached_quantity_mismatch); so is a curve, point or representation key that is not '
         'the identity of the locations it names, and a label whose stored text is not the text the '
         'arguments expected or that is a formula, an error or an error-typed cell. Because a kept value is '
         'a function of its witness, anything derived from the extraction can be trusted to the extent the '
         'witness is.\n'
         'The unit check is of the same kind: for a unit witness, the text it holds is normalised (micro '
         "signs to 'u', a minus sign to '-', a superscript -1 to '-1'), and the unit code must be exactly "
         "the one spelling found there. A rate unit followed by a division sign, by 'per' or by a per-mass "
         "or per-time exponent (as in 'mg^-1') is refused as unsupported (grid_unit_spelling_unsupported); "
         'two different units in one witness are ambiguous; none found is unsupported; a code that is not '
         'the one found is a mismatch (grid_unit_code_witness_mismatch). The same holds for concentrations '
         '(M, mM, uM, nM, not followed by a division).\n'
         "Why: the function's docstring says this validation is pure and does not reacquire or reinterpret "
         'the original source; what it holds a kept extraction to is its own witnesses.\n'
         'Fixed numbers: none.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_rate_observation_inputs.py',
              'read_reported_rate_grid ends with this check; _grid_quantity is the one derivation the check '
              'repeats'),
             ('literature/evolutionary_history_evidence_literature_rate_observation_calculations.py',
              'populate_reported_curve_precision starts by validating the extraction it is given'),
             ('literature/experimental_activity_evidence_literature_rate_observation_inputs.py',
              'the same code for the other kind of evidence')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_rate_observation_inputs/read_rate_observations/a_table_or_workbook_is_read_by_code_from_the_places_the_model_names_and_a_fact_that_does_not_fit_refuses_the_read.py',
               'the reader whose output this check holds to'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_observation_storage/LiteratureReportedCurveRepository/a_second_versioned_view_of_the_same_operation_leaves_what_was_saved_before_meaning_what_it_meant.py',
               'the store that repeats the same kind of check on a saved sheet'))}
