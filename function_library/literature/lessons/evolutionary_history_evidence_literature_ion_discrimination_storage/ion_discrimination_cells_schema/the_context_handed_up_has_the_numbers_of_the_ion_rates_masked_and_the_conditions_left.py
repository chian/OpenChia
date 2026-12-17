LESSON = {'topic': 'The context handed up with a cell has the numbers of the ion rates masked and the conditions '
          'left: a quoted passage shows its text with any rate, spread, control value or fraction replaced, '
          'while a pH, a concentration, a voltage or a name with a digit stays',
 'use_when': 'handing a parent the scientific setting of a result (which protein, preparation, ions, '
             'conditions) quoted from text that also holds other measurements, when the parent asked for '
             'particular cells only and the setting itself carries numbers that matter',
 'files': ('messages/final_to_parent.py',),
 'says': 'Point: ion_discrimination_cells_schema() is the exact type of what a parent receives for each '
         'requested component: the cell itself, and beside it the sheet reference, the evidence source, the '
         "route, the setting (each arm's fields and the intended ions and change), the eight relationship "
         "statements with their supporting passages, the operands' meanings, the listed differences and "
         'adjustment bindings (with whether each was verified), the covariance status and origin, the '
         'sources in scope and the positions withheld. The numerical definitions of the cells are in the '
         'type and are never prompt instructions. replication_status is always '
         'not_evaluated_by_this_component.\n'
         'How the passages are shown. Each supporting passage is given with its place in the source and a '
         'display text; in the display text, the positions of the numerals selected as operands are replaced '
         "by '[unrequested numerical operand]', and so is any number written as a rate with its unit (a "
         'number followed by ions/s, /s, /min, s-1, per s, per min or fold), as a spread after a '
         'plus-or-minus, as a control value after a word such as recovery, calibration, amount, contaminant '
         'or normalization factor (or after q, g, k, E, u or v), or as a fraction; every number in a passage '
         "that comes from the covariance document is replaced. The passage's status is then "
         'unrequested_numbers_withheld. A pH, an ionic concentration, a membrane voltage and a number inside '
         'an identifier such as a construct name are not rate displays and stay. The positions of the '
         'numerals selected as operands are listed under withheld_locations.\n'
         "A saved activity's free-text literals carry no operand positions, so none can be told from a "
         'number nobody asked for: a literal that holds any number is withheld whole and marked '
         'unrequested_numerical_scope_unresolved, and a literal with no number is kept.\n'
         'The cells and the masks are made by code from what was saved, not chosen by a model.\n'
         'Circumstance: use a masked display when the context is quoted from text that holds numbers of the '
         'result.\n'
         'Fixed numbers: none; the patterns are a bounded grammar of how a rate, a spread, a control value '
         'and a fraction are written, and a number outside them stays visible.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_compiled_assay_storage.py',
              'common_assessment_cells_schema: the same display policy for the corrected-rate family'),
             ('literature/evolutionary_history_evidence_literature_ion_discrimination_inputs.py',
              'ion_discrimination_population_schema: the passages and relationship lists that are shown '
              'here'),
             ('literature/evolutionary_history_evidence_literature_assay_grading_inputs.py',
              'where a grader receives these cells by namespace, sheet reference and component'),
             ('literature/evolutionary_history_evidence_literature_ion_discrimination_storage.py',
              '_safe_meaning, _safe_literal and _project_saved: where the masks are applied'),
             ('literature/experimental_activity_evidence_literature_ion_discrimination_storage.py',
              'the other kind of evidence: the same masks')),
 'leads_to': [('literature/lessons/evolutionary_history_evidence_literature_compiled_assay_calculations/common_assessment_sheet_schema/numbers_nobody_asked_for_are_masked_in_the_context_a_sheet_hands_up_and_the_sources_stay_with_the_host.py',
               'the same masking in the sheet of the common assessment, which also marks a passage it cannot '
               'classify as unresolved and keeps the sources and withheld positions in a separate custody '
               'section for the host'),
              ('literature/lessons/evolutionary_history_evidence_literature_compiled_assay_storage/LiteratureCompiledAssayRepository/an_operand_from_another_familys_sheet_is_named_by_sheet_and_component_kept_as_received_and_known_by_where_it_was_read.py',
               "how this family's two activities are taken from compiled sheets by sheet and component and "
               'kept as received'),
              ('literature/lessons/evolutionary_history_evidence_literature_active_site_storage/LiteratureActiveSiteRepository/what_a_returned_row_carries_beside_its_value_and_how_numbers_nobody_asked_for_are_kept_out_of_it.py',
               "the ways a family's rows keep numbers nobody asked for out of their context, of which "
               'masking is one')]}
