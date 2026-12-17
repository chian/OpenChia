LESSON = {'topic': 'A sheet that hands up its context with the numbers nobody asked for masked, partial context '
          'marked as unresolved, and the sources and withheld positions kept in a separate custody section',
 'use_when': 'returning the scientific setting of a numerical result (organism, construct, substrate, '
             'conditions) to a parent that asked only for particular numbers, where the setting is quoted '
             'from text that also holds other measurements and handing those up would deliver numbers nobody '
             'requested',
 'files': ('messages/final_to_parent.py',),
 'with': ('populate_common_assessment',),
 'says': 'Point: the sheet of the common assessment holds the requested cells, and beside them a context '
         "made from the request's own passages with every number that is not part of what was asked either "
         'masked or withheld, so the context cannot return, in words, numbers the parent did not request. '
         'What the host must keep to check the sheet later is held apart.\n'
         "How the context is made. Every passage the model gave in the request (for example the assertion's "
         "organism, molecule, construct, substrate, product or ligand, system and conditions, each arm's "
         'construct, assay, endpoint, denominator, preparation and conditions, and the passages that support '
         'each relationship) becomes a context entry with its place in the source, a display text and a '
         'status. The positions of the numerals of the estimates selected for the sheet are masked inside '
         "the display text ('[unrequested numerical operand]'); the estimates' own passages are not repeated "
         'as context at all, since that would show their quotes again. A passage that still holds a number '
         'that cannot be classified is shown with its numbers replaced and marked '
         "'numerical_scope_unresolved' with the reason unrequested_numerical_scope_unresolved, and a sheet "
         'that has any such entry says its numerical scope is only partly resolved: it states a partial '
         'implementation scope and does not call the scientific content absent. Names that are digits with '
         'letters (a point variant such as a residue change, a bounded family of chemical names, one named '
         'protein) and a condition that is only settings (a pH, a temperature, a concentration) are kept as '
         'they are, in the fields meant for names and conditions; anything shaped like a statistic attached '
         'to a number (a binding constant or a spread written with its value) is withheld whatever field it '
         'stands in.\n'
         "What is separate. The sheet's host custody section holds the sources, the artifacts they were read "
         "as and the withheld locations; the saved inputs hold the request's own passages unchanged and are "
         'never rewritten into new quotes. The cells, the relationship meanings (as values from the closed '
         "lists), the model meanings, the identity of each estimate's owner, population and assay, and the "
         'dependence list are the closed, scoped part. The annotation credit is null and the sheet lists '
         'what is left unfinished.\n'
         'Circumstance: use this when a result is handed to a parent in controlled fields and the context '
         'that explains it is taken from free text; a parent that is to see a quoted passage whole is a '
         "different design, and then the numbers in it are the parent's to see.\n"
         'Fixed numbers: none. The name patterns above are a bounded grammar (a point variant, one family of '
         'chemical names, one protein), not a general parser of chemical identifiers; text outside them that '
         'holds a number takes the unresolved status.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_compiled_assay_storage.py',
              "common_assessment_cells_schema: the closed form in which the sheet's cells carry these "
              'sections to the parent'),
             ('literature/evolutionary_history_evidence_literature_product_coupling_storage.py',
              '_meaning: the display policy that masks the positions of selected numerals and withholds '
              'unclassified numbers')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_compiled_assay_storage/LiteratureCompiledAssayRepository/an_operand_from_another_familys_sheet_is_named_by_sheet_and_component_kept_as_received_and_known_by_where_it_was_read.py',
               'how the sheet and its custody are saved and read back'),
              ('literature/lessons/evolutionary_history_evidence_literature_active_site_storage/LiteratureActiveSiteRepository/what_a_returned_row_carries_beside_its_value_and_how_numbers_nobody_asked_for_are_kept_out_of_it.py',
               'the five ways the stores keep numbers nobody asked for out of what they hand up, of which '
               'masking in place is one, and when each is wanted'),
              ('literature/lessons/evolutionary_history_evidence_literature_compiled_assay_calculations/populate_common_assessment/a_comparison_of_two_arms_carries_a_named_alternative_beside_it_and_a_number_resting_on_an_assumption_never_sits_in_value.py',
               'the two-arm comparison whose sheet hands up this context beside its cells'))}
