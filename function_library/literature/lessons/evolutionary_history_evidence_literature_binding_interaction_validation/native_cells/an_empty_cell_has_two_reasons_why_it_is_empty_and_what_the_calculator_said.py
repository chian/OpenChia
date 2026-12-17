LESSON = {'topic': 'The returned cells are copied from what was read and calculated, with no arithmetic of their own, '
          'and an empty cell says why it is empty apart from what the calculator said',
 'use_when': 'turning a reading and a calculation into the cells another Episode will receive, so that a '
             'cell that could not be filled tells the receiver whether the source was unusable, the reading '
             'disagreed with itself, or the calculator refused',
 'files': ('task.py', 'messages/final_to_parent.py'),
 'says': 'native_cells(extraction, calculation) builds the eight returned cells by copying: the four '
         "parameter cells from each role's retained reading, and the other four (the two within-form ratios, "
         "interaction_ratio, log_interaction) from the calculator's cells, or from nothing when the "
         'calculator did not run. It does no arithmetic and parses no source.\n'
         "A parameter cell is populated when the role's canonical measurement exists and is a point (the "
         'value is filled) and reported_limit when it is a printed limit (the number is a threshold with its '
         'relation and bound_kind printed_limit). Otherwise it is conflicting when its reading is '
         'conflicting (transcriptions that disagree, or the same printed cell read two ways) and unavailable '
         "in every other case, with unavailable_reason made from the reading's status (source_unreadable, "
         'source_ambiguous, source_reported_unavailable, source_not_selected and so on). A derived cell is '
         'populated when the calculator computed it, reported_limit when it was limit arithmetic (bound_kind '
         'reported_limit_arithmetic) and unavailable otherwise.\n'
         "Two reasons for an empty derived cell. calculation_unavailable_reason is the calculator's own "
         'reason (for instance ligand_roles_not_distinct or opposing_reported_limits) and is null when the '
         "calculator did not run. unavailable_reason is why the cell is empty at all: the calculator's "
         'reason when it ran, and when it did not, the status of the inputs (common_parameter_kind_unknown, '
         '_conflicting or _source_unavailable). A receiver can then tell a comparison that was refused for '
         'what it was from one never attempted because the common parameter kind was not established. Origin '
         'is synthetic or visual_transcription for the parameters (by the kind of source) and derived for '
         'the others.\n'
         'Why: the saved snapshot is the numeric truth, and a returned cell must be a copy of it; the same '
         'function is used to build the cells and to check the saved ones '
         '(validate_saved_binding_interaction compares what is stored with what native_cells gives), so a '
         'cell cannot be stored that differs from its sources.\n'
         'Fixed numbers: none.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_binding_interaction_validation.py',
              '_raw_cell and native_cells; COMPONENTS and the closed lists of reasons'),
             ('literature/evolutionary_history_evidence_literature_binding_interaction_storage.py',
              'populate builds the cells with this function and project_cells hands them on'),
             ('literature/experimental_activity_evidence_literature_binding_interaction_validation.py',
              'the same code for the other kind of evidence; only import lines differ')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_active_site_storage/LiteratureActiveSiteRepository/what_a_returned_row_carries_beside_its_value_and_how_numbers_nobody_asked_for_are_kept_out_of_it.py',
               'the closed rows these cells become for the parent'),
              ('literature/lessons/experimental_activity_evidence_literature_kinetic_validation/validate_saved_kinetic/how_far_the_check_of_a_saved_sheet_derives_again_associations_only_or_every_value_rebuilt_from_saved_text.py',
               'the check that runs before saving and on every read'))}
