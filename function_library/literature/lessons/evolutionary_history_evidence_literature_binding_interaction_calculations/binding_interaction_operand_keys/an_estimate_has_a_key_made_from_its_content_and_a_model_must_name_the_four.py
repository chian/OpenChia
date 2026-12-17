LESSON = {'topic': 'Each of the four estimates has a key hashed from its whole content, apart from the identity of '
          'the fit it came from, and a model of their covariance is accepted only if it names exactly these '
          'four in order',
 'use_when': 'attaching a covariance or other joint model to several reported estimates, so that the model '
             'is tied to the very estimates being combined, in the order they are combined, and a shared fit '
             'is seen as shared',
 'files': ('task.py',),
 'says': 'binding_interaction_operand_keys(inputs) validates the inputs and gives, for each of the four '
         'roles in order, a key: the hash of the parameter kind, the unit and the whole operand (value, '
         'relation, expression, source passage, identities, uncertainty), or null where the role has no '
         'operand. The key names the exact estimate as it was read. It is not the physical fit identity, '
         'which names the fit the number came from; two roles can have different keys and the same fit, and '
         'the sheet keeps both lists (operand_keys and physical_fit_ids).\n'
         'A model of the four log estimates (the optional second argument of populate_binding_interaction) '
         "must list the four keys in the roles' order, the same four physical fit identities, the "
         'natural-log nM scale, a distribution (normal or unspecified), a variance status (known, estimated '
         'or unknown) and, when the status is known or estimated, a 4 by 4 covariance that is symmetric and '
         'positive semidefinite, with all four physical owners present. Where two roles have the same '
         'physical fit their covariance rows must be equal. Positive semidefiniteness is tested with exact '
         'rational arithmetic, so a valid singular matrix is accepted and rounding cannot reject or admit a '
         'matrix. An unknown status can keep a matrix but does not use it. A model that names other keys, '
         'another order, another parameter kind or another scale is refused.\n'
         'What the keys do and do not say: the covariance is a separate input that none of the uncertainty '
         'pieces supplies, and the model names its owners so that it can be checked against the sheet. '
         'Distinct keys only say that four numbers were read from four places; they never establish that the '
         'measurements are independent, and a shared fit stays shared.\n'
         'Fixed numbers: the four and the 4 by 4 follow from the four-cell contrast; no decision of an '
         'Episode turns on them.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_binding_interaction_calculations.py',
              '_validate_model and _psd: the checks a supplied model must pass'),
             ('literature/evolutionary_history_evidence_literature_binding_interaction_model_inputs.py',
              'read_binding_interaction_model builds a model from retained bytes and calls these checks'),
             ('literature/experimental_activity_evidence_literature_binding_interaction_calculations.py',
              'the same code for the other kind of evidence; only an import line differs')),
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_binding_models/binding_model_operand_keys/a_covariance_belongs_to_named_physical_measurements.py',
               'the same rule for the two-estimate binding comparison'),
              ('literature/lessons/evolutionary_history_evidence_literature_binding_model_inputs/read_binding_model/a_supplied_noise_model_is_read_from_retained_bytes_exactly_and_only_for_the_estimates_it_names.py',
               'the reader that takes the model of the four estimates from a retained document and checks '
               'its keys and shared fits against the sheet'),
              ('literature/lessons/evolutionary_history_evidence_literature_kinetic_model_storage/LiteratureKineticModelRepository/a_model_layer_adds_the_cells_that_need_a_supplied_noise_model_as_a_second_sheet_over_a_saved_one.py',
               'the layer that adds the four model cells as a second sheet over the saved interaction sheet, '
               'and what a parent receives of them'))}
