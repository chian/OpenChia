LESSON = {'topic': 'A request form states shapes and closed lists; what needs the document or a count of quotations '
          'is refused later, by the store and the reader, each with its own named error',
 'use_when': 'designing the form an Episode fills to have a table calculated, when some requirements cannot '
             'be written as a shape (a label must appear in the table; an interpretation needs one '
             'quotation, or two different ones when the document says two things) and a designer must decide '
             'where each is checked and what happens when it fails',
 'files': ('task.py',),
 'says': 'binding_population_schema closes the request: a source reference, the representation (retained '
         'transcription of an image, primary table, synthetic fixture), five labels (subject, state, '
         'experiment, reference ligand, test ligand), the parameter kind, the design, the protein '
         'arrangement and a list of witnesses. Each label is a non-blank string; the others are closed '
         'lists; there is no field for a number. What the request means is taught in the lesson on this form '
         'in the other evidence copy (under leads_to). This lesson says where each requirement that the form '
         'cannot state is checked in this code.\n'
         'The form cannot say that a label is in the table. The reader matches each label literally against '
         "the table's labels, with no aliasing; a label that is not there is not an error: the arm is empty "
         "and the sheet's cell says missing_reference_arm or missing_test_arm. A table whose parameter kind "
         'is not the requested one is an error (binding_parameter_kind_mismatch).\n'
         'The form cannot count quotations. populate counts them after the witnesses are checked against the '
         "bytes: a design or arrangement other than 'unknown' with no witness is refused "
         "(binding_interpretation_witness_required), and 'conflicting' needs two different spans, different "
         'in source, artifact, representation, start or end, so two quotations of one span do not make a '
         "conflict (binding_conflict_witnesses_required). 'unknown' needs nothing. These counts only say "
         'that support is present; they take no value from the Episode, which still chooses the design and '
         'the arrangement.\n'
         'Fixed numbers: none beyond those two counts.',
 'seen_in': (('literature/experimental_activity_evidence_literature_binding_storage.py',
              'populate counts the witnesses after the schema check and before the sheet is calculated'),
             ('literature/experimental_activity_evidence_literature_binding_reader.py',
              'read_binding_parameter_table matches the five labels literally and raises on a table of '
              'another parameter kind'),
             ('literature/literature_binding_prompt.py',
              'BINDING_TASK tells the Episode that it selects the table, the labels and the witnesses and '
              'that code parses and calculates')),
 'leads_to': [('literature/lessons/evolutionary_history_evidence_literature_binding_storage/binding_population_schema/the_request_carries_a_source_and_a_witnessed_reading_of_the_design_never_a_number.py',
               'What the request carries and why it has no field for a number, taught on the same form in '
               'the other copy.'),
              ('literature/lessons/experimental_activity_evidence_literature_binding_reader/read_binding_parameter_table/a_table_of_fitted_binding_parameters_is_read_whole_and_rows_go_to_two_arms_by_exact_labels.py',
               'How the reader matches the five labels literally, leaves an arm empty when a label is '
               'missing, and refuses a table of another parameter kind.'),
              ('literature/lessons/evolutionary_history_evidence_literature_ratio_source_inputs/validate_relative_signal_source_selection/a_reading_state_must_agree_with_the_candidates_and_witnesses_the_episode_offers.py',
               'The same split in the printed-signal family, where whether a stated reading state agrees '
               'with its candidates is checked by a validator after the form.')]}
