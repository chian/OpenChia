LESSON = {'topic': 'A saved reading of a trace is checked against the selection it carries: what was kept of each '
          'passage, mark, owner and covariance must still be what the selection said, with no source opened',
 'use_when': 'trusting a reading that was made earlier, and again at the door of a calculation, when the '
             'reading holds both what the Episode selected and what code made of it, and nothing may be read '
             'again or recomputed from the sources',
 'files': ('task.py',),
 'says': 'Point: the extraction that read_endpoint_signal_inputs returns carries, inside it, the closed '
         'selection it was made from. validate_endpoint_signal_extraction checks that the two agree, field '
         'by field, and returns a detached copy. It opens no source and looks at no picture; it can '
         'therefore be run on a saved reading at any time. It is the same kind of check as the validation of '
         'a saved sheet described in the lesson named below; populate_endpoint_signal calls it before it '
         'makes any cell.\n'
         'What it checks. The extraction fits its closed form and its selection is checked again for '
         "geometry; the source and its kind equal the selection's. Every context passage kept equals the "
         'quote selected (the saved form adds only the artifact reference) and has no error beside it; the '
         'sampling window equals the selected meaning and box. Every relationship kept has the selected '
         "value, the same boxes and the same quoted passages. Every point's observation has the selected x, "
         'y and enclosure, no error, an ink count of at least one, the same quoted passages, and an owner '
         "that is made again, from the picture's source, its artifact and the pixel, and must equal the one "
         'saved; a physical-estimate owner must be there exactly when a passage was selected for it, and '
         'equal what that passage makes. A covariance, where it has no error, is made exact and must again '
         'be symmetric and positive semidefinite, its owners must be those of the points under its basis, '
         'its float form must be the float of its exact form, and two roles with one owner must have one y '
         'and identical rows and columns.\n'
         "What it cannot check, since it opens nothing: that the picture's bytes still hash to the saved "
         'value and that the ink count is the one the picture gives. Those were checked when the reading was '
         'made, and a reader that must know them again reads the source again. The check is of belonging '
         'together, not of re-reading.\n'
         'Where it is used: read_endpoint_signal_inputs runs it on its own result before returning, and '
         'populate_endpoint_signal runs it first, so no cell is made from a reading that disagrees with its '
         'selection. It raises an error with a code and the field (extraction_point_mismatch, '
         'extraction_owner_mismatch, covariance_owner_mismatch and the like) and stops.\n'
         'Fixed numbers: none; the only count tested is that at least one ink pixel supported each point.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_endpoint_signal_calculations.py',
              'populate_endpoint_signal validates the extraction before it makes a cell'),
             ('literature/experimental_activity_evidence_literature_endpoint_signal_inputs.py',
              'the same code, made for the other kind of evidence; nothing differs in what it does')),
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_kinetic_validation/validate_saved_kinetic/a_saved_sheet_is_checked_against_what_it_answers_without_rereading_or_recomputing.py',
               'the pattern of the check of a saved sheet, which confirms that the saved parts belong '
               'together without reading a source'),
              ('literature/lessons/evolutionary_history_evidence_literature_completion_time_inputs/validate_completion_time_extraction/a_saved_time_extraction_is_checked_by_deriving_each_time_again_from_what_it_kept.py',
               'the same kind of check for times read from text, which derives each time again from the kept '
               'number and unit'))}
