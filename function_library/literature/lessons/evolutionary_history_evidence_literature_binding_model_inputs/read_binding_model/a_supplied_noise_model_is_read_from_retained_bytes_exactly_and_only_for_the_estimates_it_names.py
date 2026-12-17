LESSON = {'topic': 'A supplied noise model (a covariance with its status and meaning) is read by code from the '
          'retained bytes of a document, in a closed form, with every number kept exactly as printed, and '
          'only for the estimates it names; the readers for two binding estimates, two kinetic estimates and '
          'four interaction estimates vary in where the checks live, what the document must name and what '
          'matrix they accept',
 'use_when': 'a calculation needs a covariance or another statement of measurement noise that only a '
             'document can supply, and the statement must reach the calculation exactly as printed and tied '
             'to the very estimates being combined, so that a misread, borrowed or half-read model cannot '
             'make a result look firmer than the evidence; building a reader of such a model for a new kind '
             'of paired or grouped estimate',
 'files': ('task.py',),
 'says': 'Point. The model of how noisy some estimates are is a document, and code reads it: the Episode '
         'only points to the source that holds it (and quotes where it is interpreted), and never types a '
         'variance, a covariance or an owner. The reader takes bytes already received ({source_ref, '
         'artifact_ref, content}) and what the saved sheet says the estimates are, and gives back a detached '
         'copy of the model with where it was read. It decides representation and relationship, never '
         'scientific applicability: whether the covariance is the right one for the experiment stays the '
         "Episode's judgment, kept with the quotations the store asks for. A model that is wrong refuses the "
         "whole call and nothing of it is used; a model that is absent is the caller's case (it passes none, "
         'and the cells that need one are left empty with their reason).\n'
         'What all three readers share.\n'
         '- The parse guards. Three functions beside read_binding_model (_json_object, _json_constant, '
         '_json_float), imported unchanged by the kinetic and interaction readers: a duplicate key, the '
         'constants NaN and Infinity, a number that is not finite, and a number whose printed digits are not '
         "all zero but which becomes exactly 0.0 as a float (numerical_model_range) are refused. The code's "
         'comment gives the reason for the last: keeping a nonzero covariance as exact zero would change the '
         'declared model before anything is calculated. Bytes that are not UTF-8 or not JSON are one named '
         'failure (malformed_<kind>_model_source).\n'
         '- A closed wire form with a version: exactly the listed fields, no more and no fewer; a fixed '
         'order of the estimates; a fixed log basis; the variance status from known, estimated, unknown.\n'
         '- Owners checked against the sheet. The model lists one key per estimate, in the declared order, '
         'and each must equal the key code derives from that estimate as the saved sheet holds it (a hash of '
         "the estimate's identity). Distinct keys never establish that the estimates are independent; a "
         'spread printed beside a value, a count of experiments or distinct labels never stand in for the '
         'covariance.\n'
         '- The matrix square, of plain finite numbers (a boolean, a number in a string, an integer too '
         'large for a float are refused), and exactly symmetric, compared for equality with no tolerance.\n'
         'Variation 1, two binding estimates (read_binding_model, the plainest). The reader checks every '
         "field itself: nine fields; parameter kind ic50 or reported_hill_kd and equal to the sheet's; order "
         'reference then test; log basis natural_log_nM; censoring_model none, threshold_of_log_estimate or '
         'unknown (the calculator uses it to decide whether a printed limit can enter a likelihood); origin '
         'reported, derived or synthetic. The two keys are passed in as arguments '
         '(binding_model_operand_keys of the saved sheet: a hash of parameter kind and the physical identity '
         'of the selected row), and a key missing on either arm refuses before the bytes are parsed '
         '(complete_covariance_owners_required), whatever the variance status; a matrix is required even '
         'when the status is unknown. It gives back only source_ref and artifact_ref as where the model came '
         'from; the model holds no locator. Positive definiteness is left to the calculator (its docstring), '
         'which tests it strictly in exact 2200-digit decimals, so a singular matrix is refused there; if '
         'both arms carry one key the reader accepts only a matrix whose four entries are equal, and the '
         'calculator then refuses equal owners (binding_covariance_owner_conflict).\n'
         "Variation 2, two kinetic estimates (read_kinetic_model). The reader takes the comparison's whole "
         'inputs and derives the keys itself (kinetic_operand_keys: a hash of each whole estimate, null when '
         'the estimate has no physical measurement identity), so the parameter (Km, kcat or catalytic '
         'efficiency, with their different units) is carried by the keys and the log basis is '
         'natural_log_canonical_parameter. Its eight wire fields have an observation_model '
         '(known_normal_log_parameters or unspecified) in place of a censoring model. A field source inside '
         'the bytes is one field too many: the locator is built by code as the whole retained artifact '
         "(representation original, start 0, end the byte length), never from ids in the JSON (the module's "
         "docstring). Then the model goes to the calculator's own closed validator (_model), so the reader "
         'and the calculator cannot disagree about what a model is and the same validator checks a saved '
         'sheet later: a null owner and a null matrix are accepted only when the status is unknown, and the '
         'matrix must be positive semidefinite, tested in exact fractions, so a singular matrix passes; '
         "where it makes the contrast's variance zero, the calculator says so per cell "
         '(positive_log_contrast_variance_required) and gives no likelihood.\n'
         'Variation 3, four interaction estimates (read_binding_interaction_model). The same shape as the '
         'kinetic reader, for one number built from four estimates of a two-by-two design (two molecular '
         "forms against two ligands) in the fixed order of the calculator's ROLES: eleven wire fields; a 4 "
         'by 4 matrix tested positive semidefinite by exact rational Schur complements (a singular matrix '
         'passes); a distribution (normal or unspecified); and two additions. physical_fit_ids name the fit '
         'each estimate came from, apart from the estimate keys, and where two estimates share a fit their '
         'rows of the matrix must be equal (shared_physical_covariance_mismatch). As in the kinetic reader, '
         'a null matrix and a missing physical fit are accepted only when the status is unknown, and a '
         "matrix given under an unknown status is kept but not used (the calculator's docstring). A "
         'reporting_event of source_defined must carry a reporting_event_source, a locator of the passage '
         'that defines it, and an unknown one none; the store then requires that locator to be among the '
         'quotations it was given. Its locator is a utf8_span over the whole retained bytes.\n'
         'When a designer wants which adjustment. Build the locator from the received bytes, and hand the '
         "model to the calculator's own validator, when the saved model must say exactly what it was read "
         'from and a later read of the saved sheet must check it without opening the source again (the '
         'kinetic and interaction stores compare the saved locator with the whole original artifact). Demand '
         'positive definiteness when every admitted model must give a positive variance to the likelihood '
         'that follows (the binding calculator); accept a semidefinite matrix when a singular covariance is '
         'a legitimate statement, as for estimates that share a fit, and let the calculator say per cell '
         'that a variance of zero gives no likelihood. Name the physical fits beside the estimate keys when '
         'several estimates combined into one number may come from one fit. Accept a null owner under an '
         'unknown status when a document may state that the covariance is unknown for an estimate with no '
         'physical identity, so that the statement is kept rather than refused; the binding reader refuses '
         'it.\n'
         'Fixed numbers: the shapes 2 and 4, the orders of the estimates and the bases are what each '
         'contrast is defined on; the closed lists are vocabularies; there is no tolerance anywhere in a '
         'read. None takes a decision from an Episode.',
 'shows': 'from function_library.literature.evolutionary_history_evidence_literature_binding_model_inputs '
          'import read_binding_model\n'
          'from function_library.literature.evolutionary_history_evidence_literature_experimental_contracts '
          'import ExperimentalContractError\n'
          '\n'
          'def model(covariance_text):\n'
          '    return (\'{"version": "known_normal_log_binding", "parameter_kind": "ic50", '
          '"measurement_order": ["reference", "test"], \'\n'
          '            \'"measurement_keys": ["key-ref", "key-test"], "log_covariance": \' + covariance_text '
          "+ ', '\n"
          '            \'"variance_status": "known", "censoring_model": "none", "log_basis": '
          '"natural_log_nM", "origin": "reported"}\').encode()\n'
          '\n'
          'def read(covariance_text):\n'
          "    source = {'source_ref': 's', 'artifact_ref': 'a', 'content': model(covariance_text)}\n"
          "    return read_binding_model(source, parameter_kind='ic50', measurement_keys={'reference': "
          "'key-ref', 'test': 'key-test'})\n"
          '\n'
          "assert read('[[0.04, 0.01], [0.01, 0.09]]')['model']['log_covariance'][1][1] == 0.09\n"
          "for refused in ('[[1e-400, 0.0], [0.0, 0.09]]', '[[true, 0], [0, 1]]', '[[0.04, 0.01], [0.02, "
          "0.09]]', '[[NaN, 0], [0, 1]]'):\n"
          '    try:\n'
          '        read(refused)\n'
          '    except ExperimentalContractError:\n'
          '        pass\n'
          '    else:\n'
          '        raise AssertionError(refused)',
 'runs': 'python',
 'seen_in': (('literature/evolutionary_history_evidence_literature_binding_model_inputs.py',
              'read_binding_model checks every field itself and returns only the source references; the '
              'three parse guards _json_object, _json_constant and _json_float live here and their comment '
              'says why a nonzero number may not become zero'),
             ('literature/experimental_activity_evidence_literature_binding_model_inputs.py',
              'the same reader for the other kind of evidence: the same code, only the import of the '
              'contract error differs'),
             ('literature/evolutionary_history_evidence_literature_kinetic_model_inputs.py',
              'read_kinetic_model: imports the guards, closes its eight wire fields (no source field), '
              "builds the locator from the whole received bytes and hands the model to the calculator's "
              '_model'),
             ('literature/experimental_activity_evidence_literature_kinetic_model_inputs.py',
              'the same kinetic reader for the other kind of evidence, with its own import lines'),
             ('literature/evolutionary_history_evidence_literature_binding_interaction_model_inputs.py',
              'read_binding_interaction_model: eleven wire fields with physical_fit_ids and the reporting '
              "event, a utf8_span locator over the whole bytes, and the calculator's _validate_model"),
             ('literature/experimental_activity_evidence_literature_binding_interaction_model_inputs.py',
              'the same interaction reader for the other kind of evidence, with its own import lines'),
             ('literature/evolutionary_history_evidence_literature_binding_models.py',
              'binding_model_operand_keys makes the two keys passed to the binding reader; _validate_model '
              'checks the model again and tests positive definiteness in 2200-digit decimals'),
             ('literature/evolutionary_history_evidence_literature_kinetic_calculations.py',
              'kinetic_operand_keys and _model: the keys, the null owner and null matrix allowed only under '
              'an unknown status, and the semidefinite test in fractions'),
             ('literature/evolutionary_history_evidence_literature_binding_interaction_calculations.py',
              'binding_interaction_operand_keys, _psd (Schur complements, singular matrices pass) and '
              '_validate_model (physical fit owners, shared-fit rows equal, the reporting event and its '
              'locator)')),
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_binding_models/binding_model_operand_keys/a_covariance_belongs_to_named_physical_measurements.py',
               'how the two keys the binding reader is handed are made from the saved sheet, and where the '
               'calculator checks them again'),
              ('literature/lessons/evolutionary_history_evidence_literature_kinetic_model_storage/LiteratureKineticModelRepository/a_model_layer_adds_the_cells_that_need_a_supplied_noise_model_as_a_second_sheet_over_a_saved_one.py',
               'the path this reader is one step of: the request that names the model source, the store that '
               'calls the reader, the cells, and what a parent receives'),
              ('literature/lessons/experimental_activity_evidence_literature_binding_models/populate_binding_model/a_likelihood_ratio_only_under_a_declared_model_and_a_supplied_covariance.py',
               'what the calculator does with the model once it is read'),
              ('literature/lessons/literature_perturbation_inputs/read_perturbation_inputs/the_reader_of_a_family_reads_every_number_from_the_bytes.py',
               'the reader of a family of measurement in general: this one reads a model, not a measured '
               'number'))}
