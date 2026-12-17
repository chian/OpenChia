LESSON = {'topic': 'A reported control-separation statistic (Z-prime) is kept as printed and is re-expressed as a '
          'band ratio only by its own conventional formula and only where its value can arise from that '
          'formula; the ratio is the same statistic and not a second support',
 'use_when': "a source reports how well an assay's positive and negative controls separate as one statistic "
             "(a Z-prime) without the controls' means and spreads, and a larger sheet needs it as a number "
             'without anyone inventing the controls or borrowing a spread from another statistic',
 'files': ('task.py',),
 'says': 'For each Z-prime the Episode selected, populate_measurement_validation fills two cells. '
         'reported_zprime is the number as printed, as a fraction, with its relation (a point, or a bound). '
         "control_band_ratio is (1 - Z-prime) / 3, which is the sum of the two controls' spreads over the "
         'absolute separation of their means, read from the conventional formula Z-prime = 1 - 3 (SD '
         'positive + SD negative) / |mean positive - mean negative|. The relation turns over with the '
         "formula: a printed 'more than 0.5' becomes a ratio of 'less than one sixth'. The ratio is made "
         "only when the Episode read the source's formula as the conventional one; 'different', 'unknown' or "
         "'conflicting' leaves it empty with source_formula_different, source_formula_unknown or "
         'source_formula_conflicting.\n'
         "What the formula cannot give. A printed value above one, or 'more than one', cannot come from the "
         'formula (its right side is at most one), so the ratio is empty with '
         'zprime_above_one_incompatible_with_formula, and an upper bound that reaches beyond one is empty '
         'with zprime_bound_crosses_formula_domain. The printed value stays in the reported cell, with the '
         "reason written beside it, so the source's number is never lost or corrected. A negative Z-prime is "
         'allowed (its ratio is above one third). A Z-prime that the reader kept as an approximation, a '
         "range or a value that is not finite is empty in both cells with the reader's reason.\n"
         "What is not made. The raw route, which would work the statistic from the controls' own means and "
         'spreads, is not built: raw_control_zprime is a cell on every sheet and is always empty with '
         'raw_control_inputs_and_route_unimplemented, its formula recorded. The sheet says that no control '
         'spread is borrowed from a CV and no residual variance from an R squared. The ratio and the '
         'statistic share one contribution key and the sheet says they are the same statistic and not '
         'independent support.\n'
         'Circumstance: use it where the source gives the separation statistic and not the controls, so that '
         "what is known is one number and its formula. Where a source prints the controls' means and "
         'spreads, the statistic can be worked from them; this piece records that formula and has no route '
         'for it. The instruction for the Episode says the same: keep the native statistic when raw control '
         'means or spreads are absent, and do not substitute a CV for a control spread.\n'
         'Fixed numbers: the 1 and the 3 are the constants of the conventional formula and the limit at one '
         'is its domain; no decision of an Episode turns on them.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_measurement_validation_inputs.py',
              "FORMULA_RELATIONS: the reading of the source's formula that decides whether the ratio is "
              'made; _label for a Z-prime; _explicit_unit with a fraction, which refuses a Z-prime printed '
              'with a percent'),
             ('literature/experimental_activity_evidence_literature_measurement_validation_calculations.py',
              'the same code for the other kind of evidence'),
             ('literature/literature_measurement_validation_prompt.py',
              'MEASUREMENT_VALIDATION_TASK: keep the native statistic, allow a negative value, keep a value '
              'above one with its incompatibility, and substitute no CV for a control spread')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_measurement_validation_calculations/populate_measurement_validation/a_squared_deviation_from_a_cv_and_a_recovery_pair_is_a_supported_estimate_only_when_three_stated_links_hold.py',
               'the other cells of the same sheet: the coefficient of variation and the recovery pair, and '
               'the three stated links that decide when they count as supported'),
              ('literature/lessons/evolutionary_history_evidence_literature_measurement_validation_inputs/measurement_validation_population_schema/a_link_between_two_reported_numbers_is_a_stated_reading_with_a_quote_from_a_closed_list_and_unknown_is_allowed.py',
               'how the Episode states whether the source uses the conventional formula, as a value of a '
               'closed list with its quote, which decides whether the ratio is made'),
              ('literature/lessons/evolutionary_history_evidence_literature_measurement_validation_inputs/read_measurement_validation_inputs/a_printed_statistic_is_read_only_when_its_label_unit_and_column_agree_and_what_cannot_yet_be_computed_is_kept_with_its_reason.py',
               'how the reader reads a printed Z-prime and keeps an approximation, a range or a value that '
               'is not finite with the reason these cells copy'))}
