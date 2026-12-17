LESSON = {'topic': 'A form whose lists name one another is checked, before anything is read, for names that resolve, '
          'keys that are unique, and a decision wherever alternatives exist',
 'use_when': 'validating a closed form in which one list refers to entries of another by names the Episode '
             'invented (reading keys, pair keys, positions), so that a misspelt or duplicated name would '
             'otherwise surface later as a wrong calculation or a failure deep inside a reader',
 'files': ('task.py', 'episode.py'),
 'says': 'validate_controlled_response_selection(arguments) first checks the arguments against the closed '
         'form and for plain JSON with no non-finite number, then the checks every form of this family has: '
         'images declared once and every image id used declared, image regions and text spans that are not '
         "empty, a number's span inside its quotation, colour bounds in order, a stated disagreement backed "
         'by two distinct passages and any other stated value by one (a value of unknown, none, unspecified '
         'or unreported needs none; a meaning that is known needs one and one that is conflicting two), an '
         'exact literal with exactly one candidate and no fragments, an unreadable one with fragments and no '
         'candidate, an ambiguous or conflicting one with at least two distinct candidates. It then checks '
         'what is particular to this form, the references between its lists: a reading key is used once; '
         'every reading named by a joint assignment, an authority or a local pair exists (a role with key '
         'null is the primary reading, even where that arm is null); a joint assignment is not repeated; '
         'joint_scopes has one entry for each assignment, numbered in order; a role has at most one '
         'reconciliation; a designated reading belongs to the role it reconciles, and a reading is '
         'designated only where the authority is source_explicit; every role that has a companion reading '
         "has a reconciliation; a pair's keys are unique and its protein and control readings are of its "
         'condition; and every bar nominated is itself a valid request to the figure reader. It returns a '
         'copy, and raises ExperimentalContractError with a code and the field.\n'
         'Why it stands first and alone. The reader runs it before it opens a source, so a form that cannot '
         'be read is refused at once with the field named, and no bytes are fetched for it. Nothing about a '
         "value is judged here: whether a passage says what the Episode says it does is the reader's work, "
         'and what a reading means is a decision of the Episode; this check says only that the form hangs '
         'together. It refuses, it does not repair: a name that does not resolve is not replaced by a '
         'nearest one.\n'
         'The circumstance for the same design elsewhere: any form with several lists that refer to each '
         'other, for instance a list of alternatives and a list of decisions about them, wants this check '
         'written as one function that runs before any work, with a code and a field for each refusal.\n'
         'Fixed numbers: none takes a decision. Two distinct passages for a disagreement, one for any other '
         "stated value and none for an unknown one; four roles are the contrast's arms.",
 'shows': 'from '
          'function_library.literature.evolutionary_history_evidence_literature_controlled_response_source_inputs '
          'import validate_controlled_response_selection\n'
          "unknown = {'value': 'unknown', 'witnesses': []}\n"
          "meaning = {'status': 'unknown', 'label': None, 'witnesses': [], 'canonical_witness': None, "
          "'canonical_correspondence': unknown}\n"
          'selection = {\n'
          "    'version': 'controlled_response_source_selection', 'source_ref': '@paper', 'images': [],\n"
          "    'arms': {'protein_condition1': None, 'empty_condition1': None, 'protein_condition0': None, "
          "'empty_condition0': None},\n"
          "    'relationships': {'condition1_target': meaning, 'condition0_target': meaning, "
          "'condition_levels_relation': unknown,\n"
          "        'subject_construct_across_conditions': unknown, 'condition1_control_application': "
          'unknown,\n'
          "        'condition0_control_application': unknown, 'control_reference_reuse': unknown, "
          "'nonintended_conditions': unknown,\n"
          "        'intended_factor': None},\n"
          "    'covariance': None, 'variance_status': unknown, 'model_kind': {'value': 'none', 'witnesses': "
          '[]},\n'
          "    'companion_readings': [], 'joint_reading_assignments': [], 'joint_scopes': [], "
          "'reading_reconciliations': [], 'local_pair_assignments': []}\n"
          "print(validate_controlled_response_selection(selection)['version'])\n"
          "selection['local_pair_assignments'] = [{'pair_key': 'p', 'condition': 'condition1',\n"
          "    'protein': {'role': 'protein_condition1', 'reading_key': 'b'}, 'control': {'role': "
          "'empty_condition1', 'reading_key': None},\n"
          "    'admissibility': unknown, 'scope': unknown, 'covariance_selection': None, 'variance_status': "
          'unknown}]\n'
          'try:\n'
          '    validate_controlled_response_selection(selection)\n'
          'except Exception as error:\n'
          '    print(type(error).__name__, error)',
 'runs': 'python',
 'seen_in': (('literature/evolutionary_history_evidence_literature_controlled_response_source_inputs.py',
              'validate_controlled_response_selection: the roster of readings, and the loops over joint '
              'assignments, reconciliations and local pairs'),
             ('literature/evolutionary_history_evidence_literature_controlled_response_inputs.py',
              '_validate_selection: the checks every form of the family has (spans, counts of passages, the '
              'statuses of a literal); _initialize_registries checks the rosters again when a source context '
              'is opened'),
             ('literature/evolutionary_history_evidence_literature_controlled_response_figure_inputs.py',
              '_validate: the check of each bar the form nominates'),
             ('literature/evolutionary_history_evidence_literature_controlled_response_storage.py',
              'populate runs this check on the arguments before anything else; read runs it again through '
              'the check of the saved extraction')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_controlled_response_population/populate_controlled_response/every_reading_and_every_nominated_way_of_reading_the_experiment_is_worked_out_apart_and_a_cell_is_unaffected_only_when_all_agree.py',
               'the path this check opens: step (1), the form with its five lists, and what each later step '
               'does with the names checked here'),
              ('literature/lessons/evolutionary_history_evidence_literature_controlled_response_inputs/interpretation/a_meaning_becomes_an_identity_only_through_one_canonical_passage_that_is_stated_to_be_the_same.py',
               'the closed piece each stated value of this form is built from, and why none, one or two '
               'passages are what unknown, known and conflicting need'),
              ('literature/lessons/evolutionary_history_evidence_literature_figure_measurements/read_bar_ordinate/a_value_that_is_only_ink_in_a_picture_is_read_by_code_from_its_bytes_on_the_episodes_nominations_as_an_interval_conditional_on_them.py',
               'what a bar request must hold to be a valid request to the figure reader, which this check '
               'requires of every bar nominated'))}
