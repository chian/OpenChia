LESSON = {'topic': 'A covariance is accepted only for the exact physical measurements it describes, named by keys '
          'made from those measurements, and two names never prove two independent measurements',
 'use_when': 'accepting a variance or covariance from a document or a fitted model for use in a calculation, '
             'and making sure it is about the very estimates being compared, in the order they are compared',
 'files': ('task.py',),
 'seen_in': (('literature/experimental_activity_evidence_literature_binding_model_inputs.py',
              'read_binding_model takes the two keys and refuses a source whose model names other owners, '
              'another order, another parameter kind or another log basis, and takes no value, unit, '
              'covariance or censoring mechanism from anywhere but the source'),
             ('literature/experimental_activity_evidence_literature_kinetic_calculations.py',
              'kinetic_operand_keys and _model: the same rule for the kinetic family; a covariance of known '
              'or estimated status needs both owners and a source'),
             ('literature/experimental_activity_evidence_literature_binding_models.py',
              'populate_binding_model validates the model against the keys again before any number is made '
              'from it')),
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_binding_models/populate_binding_model/a_likelihood_ratio_only_under_a_declared_model_and_a_supplied_covariance.py',
               'What the covariance is used for once it is tied to its measurements: a likelihood ratio '
               'under a declared model.'),
              ('literature/lessons/experimental_activity_evidence_literature_binding_calculations/populate_binding_contrast/a_saved_sheet_can_be_rebuilt_from_its_own_extraction_so_the_layer_above_recalculates_it.py',
               'How the binding sheet the keys are made from is rebuilt from its own extraction and refused '
               'unless identical.'),
              ('literature/lessons/evolutionary_history_evidence_literature_kinetic_calculations/kinetic_operand_keys/a_key_made_from_the_whole_estimate_names_it_and_a_model_made_for_one_reading_is_refused_for_another.py',
               'The same rule in the kinetic family, where a key is hashed from the whole estimate as it was '
               'read.'),
              ('literature/lessons/experimental_activity_evidence_literature_compiled_assay_inputs/read_compiled_assay_inputs/a_covariance_document_is_checked_on_floats_with_an_allowance_or_on_fractions_with_none.py',
               'How a covariance document that names its operands by keys is checked as a matrix, on floats '
               'with an allowance or on exact fractions.')),
 'says': 'binding_model_operand_keys(binding_sheet) checks the saved binding sheet by rebuilding it, then '
         'gives for each arm (reference, test) a key hashed from the parameter kind and the physical '
         'identity of the measurement the sheet selected, or null where the arm is unresolved or unreported. '
         'A model source (read by read_binding_model) must list exactly these two keys in that order, with '
         'the same parameter kind and the natural-log basis; an arm with no key cannot carry a covariance, '
         'and populate_binding_model checks the same keys again. populate_binding_model also refuses a model '
         'whose two keys are equal (binding_covariance_owner_conflict), while read_binding_model alone '
         'accepts equal keys when all four covariance entries are equal.\n'
         'Why: a supplied covariance belongs to those exact physical measurements and to the natural-log '
         'scale; one on the concentration scale is not a log covariance, and a reported fit spread or a '
         'count of experiments never stands in for it. Naming the owners in the model and checking them '
         'against the sheet is how the covariance stays tied to the estimates it is about.\n'
         'What a key does not do: distinct keys never establish that the measurements are independent. '
         'Whether two measurements share a preparation, a standard or an upstream correction is a statement '
         'of the source, kept as such; different identifiers or different rows are not evidence of '
         'independence.\n'
         'Fixed numbers: none.'}
