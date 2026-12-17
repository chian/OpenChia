LESSON = {'topic': 'A saved time extraction is checked by deriving each time again from the number and unit it kept, '
          "and by rebuilding the model's own selection from it, reading no source",
 'use_when': 'trusting later, and again at the door of a calculation, a saved reading of times in a '
             'document: what the model selected, what the reader derived from it and what the calculator '
             'will be given must still belong together, with no source opened and nothing fitted',
 'files': ('task.py',),
 'with': ('completion_time_selection_from_extraction', 'validate_completion_time_selection'),
 'says': "Point: the reader of this family saves a rich extraction beside the model's own selection; "
         'validate_completion_time_extraction, completion_time_selection_from_extraction and '
         'validate_completion_time_selection check that the two still agree. The pattern, and the nearest '
         'variation (the amount family), are in the lessons named below; this is what is particular to '
         'times.\n'
         'validate_completion_time_extraction: the fields are exactly a closed list; the version and the '
         'lexical dependency are the ones this reader writes; every saved quote and the saved number are '
         "checked as the reader's own saved form. For each operand the unit must be consistent with itself: "
         'either two or more passages at distinct places that disagree and none of the single-unit fields '
         "set, or one passage whose raw unit is exactly its quote and whose canonical unit is 'min' when the "
         "table knows the spelling and empty when it does not. Then the time's exact minutes, reason, both "
         'keys, bound, approximation and origin are derived again from the saved number and unit, by the '
         "same function the reader used, and must equal what is saved. The model's selection is rebuilt from "
         'the extraction and must pass the closed form of the request, and the roster of sources must hold '
         'each source named anywhere in that selection once and no other. It returns a detached copy, so '
         'what a caller does to it cannot change the saved one.\n'
         'completion_time_selection_from_extraction recovers the arguments the model originally filled; '
         'validate_completion_time_selection checks the saved selection equals that. So the selection, the '
         'reading and the derivation cannot drift apart, and no source is read to know it.\n'
         'Where it is used: the calculator calls validate_completion_time_extraction first, so no cell is '
         'made from an extraction that no longer agrees with itself; the store calls it and the selection '
         'check whenever a saved sheet is read back.\n'
         'Fixed numbers: none.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_completion_time_calculations.py',
              'populate_completion_time_components validates the extraction before any cell'),
             ('literature/evolutionary_history_evidence_literature_completion_time_storage.py',
              'LiteratureCompletionTimeRepository.read runs both checks on every saved sheet it reads'),
             ('literature/experimental_activity_evidence_literature_completion_time_inputs.py',
              'the same code, made for the other kind of evidence; nothing differs in what it does')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_amount_inputs/validate_amount_extraction/a_saved_extraction_is_checked_by_deriving_again_from_what_it_kept.py',
               'the nearest variation: the same check in both directions for amounts, which also rebuilds '
               "the calculator's inputs and converts a covariance again"),
              ('literature/lessons/experimental_activity_evidence_literature_kinetic_validation/validate_saved_kinetic/a_saved_sheet_is_checked_against_what_it_answers_without_rereading_or_recomputing.py',
               'the pattern of the check of a saved sheet: the selection, the reading and the cells checked '
               'to belong together, field by field, with no source read'),
              ('literature/lessons/evolutionary_history_evidence_literature_completion_time_inputs/read_completion_time_inputs/a_duration_is_read_from_the_bytes_with_its_unit_selected_apart_and_converted_only_from_a_short_table.py',
               'the reader whose derivation this check runs again, with the unit table and the two keys it '
               'derives'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_storage/LiteratureRateRepository/a_saved_sheet_is_taken_again_on_a_replay_and_on_a_read_by_checks_each_family_chose_how_deep_to_make.py',
               "how far each family's store goes when it reads a saved sheet back; the completion-time store "
               'also runs its calculator again and refuses a sheet that differs'))}
