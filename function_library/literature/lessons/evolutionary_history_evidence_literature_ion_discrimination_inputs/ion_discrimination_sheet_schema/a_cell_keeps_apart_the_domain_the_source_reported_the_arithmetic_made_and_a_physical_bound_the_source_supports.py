LESSON = {'topic': 'A cell of the sheet keeps apart four kinds of range, each under its own name: what the source '
          "reported, what the estimator's arithmetic gave, what nominal arithmetic on printed thresholds "
          'gave, and a physical bound the source itself supports',
 'use_when': 'designing the cells of a sheet that holds numbers read from a paper, some printed as points, '
             'some as limits, some derived by arithmetic, where a later reader must not take a printed '
             "limit, a division of limits or an estimator's value for a bound on the true quantity",
 'files': ('task.py',),
 'says': 'Point: ion_discrimination_sheet_schema() is the closed form of the sheet '
         'populate_ion_discrimination returns. Its cell has one field for each kind of range, and a range is '
         'never moved from one field to another:\n'
         "reported_domain (meaning reported_estimate_domain): the values the source's own printed number "
         'allows: a point, or unbounded on one side for a printed limit.\n'
         'estimator_domain (derived_estimator_domain): the point an estimator or its arithmetic gave (a '
         'saved activity, the ratio, its log, a variance).\n'
         'nominal_domain (nominal_threshold_arithmetic_domain): what dividing two printed thresholds gives '
         'on the stated branch.\n'
         'physical_domain (conditional_physical_parameter_domain): a non-negative bound on the physical '
         'quantity itself, offered only when the source supports it.\n'
         'Each domain holds lower and upper as floats, whether each end is included (true, false, or null '
         "where the source does not say, as for 'lower limit of'), whether it is unbounded, and the ends as "
         'exact fractions in text, so that no end is rounded.\n'
         'When the physical domain is filled (on the two reported routes). Only when everything that makes a '
         'printed number a bound on a physical parameter is stated: the quantity is for a specific '
         'construct, not a paper-level summary; its domain is borne by a physical parameter and the source '
         "supports an explicit non-negative limit; the derivation is the source's own derivation of a "
         'parameter bound; the number is not approximate and no uncertainty written beside it is left '
         'unread; its meaning is a per-unit ion efflux rate or a transport selectivity ratio; the number is '
         'not negative; and every comparison statement (see the lesson on when the ratio is made) is in '
         'order. Otherwise the cell keeps its reported domain, and its unavailable_reasons says why no '
         'physical bound is offered (physical_domain_support_missing, '
         'physical_parameter_model_unimplemented, approximation_model_missing, '
         'reported_estimate_not_physical_bound, signed_estimator_not_physical_rate and the others) even '
         'though the cell itself is populated or bounded.\n'
         'The rest of the cell. status (populated, bounded, conditional_arithmetic, unavailable, '
         'conflicting); origin (reported, author_inferred, derived, synthetic, graph_derived); relation '
         '(point, lt, le, gt, ge, lower_limit, upper_limit, none); the closed meaning, quantity kind and '
         'scientific applicability (supported for the selected comparison, conditional source report, '
         'unresolved, incompatible, estimator comparison only); a closed list of unavailable reasons and one '
         'of limitations (no ion flux from charge, no inversion of the Goldman-Hodgkin-Katz equation, no '
         'independence from distinct references, reported and calculated not separate experiments, and the '
         'like); the dependencies, each with the keys it rests on and whether its identity is known; the '
         'variance status; the zero-denominator case (whether zero is excluded, possible or selected in the '
         "denominator's source domain); how the value was derived; and the formula of the component, fixed "
         "for each component. The sheet's overall grade and annotation credit are null: the sheet states "
         'facts and judges nothing.\n'
         'Why: the instruction for this family says a reported threshold is not an observed rate or a '
         'confidence bound and that nominal arithmetic on approximate thresholds must stay distinct from a '
         'supported physical bound; with four named fields a later grader or reader sees which kind it was '
         'handed and cannot mistake one for another.\n'
         'Circumstance: use separate named ranges when numbers of different standing are held in one sheet.\n'
         'Fixed numbers: none.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_ion_discrimination_calculations.py',
              '_native_reported, _physical_reasons, _thresholds, _positive_ratio_domain: where each domain '
              'is filled'),
             ('literature/evolutionary_history_evidence_literature_ion_discrimination_storage.py',
              "ion_discrimination_cells_schema: the cell as it is handed up, with the sheet's fields "
              'inlined'),
             ('literature/experimental_activity_evidence_literature_ion_discrimination_inputs.py',
              'the same code for the other kind of evidence')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_ion_discrimination_calculations/populate_ion_discrimination/a_discrimination_between_two_ions_has_three_routes_and_each_gives_a_number_of_its_own_kind.py',
               'which route fills which domain'),
              ('literature/lessons/literature_perturbation_calculations/populate_source_restoration/the_calculator_of_a_family_fills_cells_and_judges_nothing.py',
               'the pattern of a cell with a formula, an origin and a reason, and no judging'),
              ('literature/lessons/evolutionary_history_evidence_literature_ion_discrimination_storage/ion_discrimination_cells_schema/the_context_handed_up_has_the_numbers_of_the_ion_rates_masked_and_the_conditions_left.py',
               "the cell as a parent receives it, with the sheet's context beside it and the numbers of the "
               'ion rates masked'))}
