LESSON = {'topic': 'A link between two reported numbers is a reading the Episode states, with a quote, from a closed '
          'list that always includes unknown and conflicting; the form has no field where a link could be '
          'assumed or a number typed',
 'use_when': 'designing the closed form an Episode fills to have a precision statistic and a '
             'control-separation statistic read from a paper, where whether the precision belongs to the '
             'same population as a mean, or to the same standard as a recovery, decides what a later '
             'calculation may state, and the paper often does not say',
 'files': ('task.py', 'episode.py'),
 'says': "measurement_validation_population_schema() is the closed form of one call of this family's reader "
         '(the pattern lesson of the request form says what every such form is: places, quotes and meanings, '
         'no number). Its parts are the source and the kind of source; eight quoted literals of the '
         'experiment (experiment, analyte, matrix, method, endpoint, repetition, mean definition and nominal '
         'uncertainty), each a quote or null; the two operands as selections of cells of an earlier sheet or '
         'null; and two lists, one of precision statistics and one of control-separation statistics, so one '
         'call may take several of each from the one source.\n'
         'What is particular is how the links are stated. For each precision statistic the form has its '
         'number (a selector), the label that names it, its unit, and five readings, each a value from a '
         'closed list and the quotes that support it: the basis (within run, between run, between '
         'preparation, unspecified, unknown, conflicting); whether the mean and the precision describe the '
         "same population; whether the CV's denominator is the displayed measured mean or another reported "
         'mean; whether the recovery describes the same standard context; and how the validation relates to '
         'the fit or the stock (held-out observations and stock supported, a shared fit or stock). Each '
         "closed list has 'unknown' and 'conflicting' beside the answers. A control-separation statistic has "
         "one reading, whether the source's formula is the conventional one. 'Unknown' needs no quote and "
         "'conflicting' needs two different passages. Three of the links (the population, the denominator "
         'and the recovery context) and the formula reading decide what the calculator may call supported, '
         "so the form is where the Episode's part ends: it says what the paper states, and any value but "
         "'unknown' must carry the quote that states it. The basis is carried with each CV and the "
         'validation reading is kept with its quotes; no cell uses the latter.\n'
         'Why: the instruction for the Episode says not to infer these links from adjacent rows, matching '
         'values or one publication, to preserve unknown or conflicting relationships, and not to treat '
         'technical repetitions or repeated representations as independent biological preparations. A value '
         'that is the same as another number, or a row that sits next to another, is not a statement that '
         "they describe one population; an 'unknown' kept as unknown leaves the later arithmetic conditional "
         "and visible as such, where a guessed 'same' would have made it look supported.\n"
         'Fixed numbers: none.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_measurement_validation_inputs.py',
              'RELATIONSHIPS and FORMULA_RELATIONS: the closed lists of the readings; CONTEXT_FIELDS: the '
              'eight literals'),
             ('literature/evolutionary_history_evidence_literature_measurement_validation_calculations.py',
              'populate_measurement_validation: which readings decide what is shown as supported and which '
              'are only carried'),
             ('literature/evolutionary_history_evidence_literature_measurement_validation_storage.py',
              '_validate_bindings: re-derives, from this form, the roster of numbers and each reading the '
              'saved extraction must hold'),
             ('literature/experimental_activity_evidence_literature_measurement_validation_inputs.py',
              'the same code for the other kind of evidence'),
             ('literature/literature_measurement_validation_prompt.py',
              'MEASUREMENT_VALIDATION_TASK: the instruction that tells the Episode what each reading is '
              'asked and not to infer a link')),
 'leads_to': (('literature/lessons/literature_perturbation_inputs/perturbation_population_schema/the_request_form_of_a_reader_has_no_field_for_a_number.py',
               'the general design of the form of a reader request, of which this form is one'),
              ('literature/lessons/evolutionary_history_evidence_literature_measurement_validation_calculations/populate_measurement_validation/a_squared_deviation_from_a_cv_and_a_recovery_pair_is_a_supported_estimate_only_when_three_stated_links_hold.py',
               'what the population, denominator and recovery-context links decide in the calculation: a '
               'supported estimate, or the same number kept apart as conditional'),
              ('literature/lessons/evolutionary_history_evidence_literature_measurement_validation_calculations/populate_measurement_validation/a_reported_control_separation_statistic_is_kept_as_printed_and_re_expressed_only_by_its_own_formula.py',
               'what the formula reading decides for a control-separation statistic'),
              ('literature/lessons/evolutionary_history_evidence_literature_measurement_validation_inputs/read_measurement_validation_inputs/a_printed_statistic_is_read_only_when_its_label_unit_and_column_agree_and_what_cannot_yet_be_computed_is_kept_with_its_reason.py',
               'how the numbers, labels and units this form selects are read from the source and when one is '
               'refused'))}
