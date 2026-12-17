LESSON = {'topic': 'Not supplied, reported as absent and partly supplied are three different states of an '
          'uncertainty: each piece of it is separately nullable, and what is missing is said by a finite '
          'code that changes no number',
 'use_when': 'building a form that carries the spread, interval, confidence level and counts of a reported '
             'number, where a missing endpoint must not be read as an unbounded interval, a partial interval '
             'must not be read as an unreported one, and a printed spread must agree with what the model '
             'says it is',
 'files': ('task.py',),
 'says': "In binding_interaction_arguments_schema() each role's uncertainty is one nullable object whose "
         'parts are each separately nullable: the statistic (sd, sem, confidence_interval, unspecified, '
         'unreported, unknown or conflicting), what the estimate summarizes (a fit to an averaged curve, a '
         'spread between independent fitted parameters, unknown or conflicting), what was repeated '
         '(biological preparations, technical measurements, assay occasions, unspecified, unknown or '
         'conflicting), the interval as two literals (lower and upper) with how its unit relates to the '
         "parameter's, the confidence level, and the exact and minimum counts, each a literal or null. A "
         'whole uncertainty that is null means unresolved or not supplied; it does not mean the source '
         'reported none. The statistic unreported means the source reports none. An interval with one '
         'endpoint present and the other null is partly supplied and stays so; a missing endpoint is never '
         'infinity.\n'
         'The reader resolves each piece to a status and keeps every raw literal and its witnesses. A piece '
         'that cannot be used is named in a list of finite reasons, and the canonical uncertainty (the '
         'closed object the calculator accepts) is made only when no reason blocks it: the statistic unknown '
         'or conflicting, the basis or the repetition conflicting, a meaning whose passage was unavailable, '
         'an interval that is out of order or a minimum count above the exact count, a statistic that '
         'disagrees with what is printed (a plus or minus spread beside the statistic unreported or '
         'confidence_interval, or an interval or level beside any other statistic), or an uncertainty given '
         'for a parameter that is not reported. Missing pieces do not block: an interval whose unit is '
         'unavailable or a confidence level that is not a probability leaves the endpoints or the level null '
         'in the canonical object. The spread printed in the expression has its own status (reported, '
         'native_reported_unit_unavailable, not_in_selected_expression, unresolved).\n'
         'The calculator then adds a qualification for each missing meaning '
         '(uncertainty_metadata_unresolved, reported_uncertainty_magnitude_unknown, '
         'confidence_interval_endpoints_incomplete, confidence_level_unknown), each tied to its role. A '
         "qualification changes no number and no cell's availability; it says the uncertainty is incomplete, "
         'so that whoever scores the sheet can weigh it.\n'
         'None of these pieces supplies the covariance or model that the statistical cells need; the '
         'supplied pieces stay unaltered and each gap is named, so an incomplete uncertainty is still '
         'carried with the number.\n'
         'Fixed numbers: none takes a decision; a confidence level is a probability, so it lies strictly '
         'between 0 and 1 (a percent sign divides by 100).',
 'seen_in': (('literature/evolutionary_history_evidence_literature_binding_interaction_inputs.py',
              '_uncertainty_result and _scalar: how each piece is resolved, its reasons, and the canonical '
              'object'),
             ('literature/evolutionary_history_evidence_literature_binding_interaction_calculations.py',
              '_uncertainty and _uncertainty_qualifications: the closed object and the four qualification '
              'codes'),
             ('literature/evolutionary_history_evidence_literature_binding_interaction_validation.py',
              '_uncertainty: the saved canonical object is checked again, field by field'),
             ('literature/experimental_activity_evidence_literature_binding_interaction_inputs.py',
              'the same code for the other kind of evidence; only import lines differ')),
 'leads_to': (('literature/lessons/literature_perturbation_inputs/perturbation_population_schema/the_request_form_of_a_reader_has_no_field_for_a_number.py',
               'the pattern of the request form: the spread keeps statistic, unit, level, count and basis '
               'apart'),
              ('literature/lessons/experimental_activity_evidence_literature_binding_models/binding_model_operand_keys/a_covariance_belongs_to_named_physical_measurements.py',
               'why a spread never stands in for a covariance'),
              ('literature/lessons/evolutionary_history_evidence_literature_binding_visual_inputs/read_binding_visual_inputs/a_number_printed_in_an_image_is_nominated_by_the_episode_authenticated_by_code_and_read_only_when_exact.py',
               'the reader that fills the four roles from an image or text: how each number, unit and '
               'meaning is read, and when two roles naming one cell conflict'))}
