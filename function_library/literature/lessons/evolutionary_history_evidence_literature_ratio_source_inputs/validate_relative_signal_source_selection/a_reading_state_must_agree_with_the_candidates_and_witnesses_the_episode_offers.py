LESSON = {'topic': 'A request that states a reading state or a meaning is refused unless the candidates and witnesses '
          "it offers are what that state means; the Episode may always say 'unknown', 'ambiguous' or "
          "'unreadable'",
 'use_when': 'checking a form in which a model reports how well it could read something (exact, ambiguous, '
             'unreadable, conflicting) or what something means, so that each stated state carries exactly '
             "the evidence it implies and an honest 'cannot tell' is always an accepted answer",
 'files': ('task.py',),
 'says': 'validate_relative_signal_source_selection(selection) returns a copy of the selection after the '
         "form's agreement rules hold. They are the relations the closed form cannot state by itself:\n"
         '- A meaning that is known, or a relation that is supported or different, needs at least one '
         'witness; a known meaning needs a non-empty value; an unknown or conflicting meaning has a null '
         "value; a conflicting one needs two different witnesses. 'Unknown' needs nothing, so an Episode "
         'that cannot tell is never made to cite.\n'
         '- Every representation has its own identifier, and each witness is well formed: an image region is '
         'four whole numbers with left before right and top before bottom, and a text span has its end after '
         'its start and as many bytes as its quote.\n'
         "- A visual representation in state 'exact' offers exactly one candidate and no fragments; "
         "'unreadable' offers no candidate and at least one fragment of what could not be read; 'ambiguous' "
         "and 'conflicting' offer at least two different candidates, each a complete numerator (and "
         'denominator) alternative. A candidate has a denominator if and only if the representation is a '
         "pair of signals, and a pair's scale cannot be stated as 'not applicable'.\n"
         'A rule that fails raises one error naming the field; nothing is corrected.\n'
         'Why: the reading state is a statement about the picture and must be borne out by what is offered. '
         "A state 'exact' beside two numbers, or 'ambiguous' with one, would be a contradiction that a later "
         'step could only resolve by choosing a number, and nothing downstream is allowed to choose: the '
         'instruction says to preserve joint alternatives and unreadable fragments and never to invent a '
         'value, a positive reference or a threshold.\n'
         "Fixed numbers: 'two different witnesses' and 'at least two candidates' are what conflicting and "
         "ambiguous mean, not limits on an Episode's choice.",
 'seen_in': (('literature/evolutionary_history_evidence_literature_ratio_source_validation.py',
              '_validate_selection, _meaning and _walk_shape: these rules'),),
 'leads_to': [('literature/lessons/evolutionary_history_evidence_literature_ratio_source_inputs/relative_signal_source_arguments_schema/a_printed_figure_value_is_typed_by_the_episode_as_a_quote_of_a_region_of_its_own_view.py',
               'The form these rules complete: the meanings, the representations and their reading states.'),
              ('literature/lessons/experimental_activity_evidence_literature_binding_storage/binding_population_schema/what_the_request_form_cannot_say_is_refused_by_the_store_and_the_reader.py',
               'The same split in the binding family, where what a request form cannot state is refused '
               'later by the store and the reader, each with its own named error.'),
              ('literature/lessons/experimental_activity_evidence_literature_contract_error/ExperimentalContractError/a_refusal_names_its_code_and_its_field_and_goes_back_as_feedback_never_as_a_grade.py',
               'What the error a failed rule raises carries, and how a refusal that names its field goes '
               'back to the Episode as feedback.'),
              ('literature/lessons/experimental_activity_evidence_literature_ratio_source_storage/LiteratureRatioSourceRepository/a_printed_signal_goes_from_the_episodes_nomination_to_the_cell_a_grader_takes_through_five_pieces_that_each_take_only_what_the_last_saved.py',
               "The whole path whose first step these rules guard, from the Episode's form through the "
               'reader, the calculator and the saved check to the cell a grader takes.')]}
