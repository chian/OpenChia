LESSON = {'topic': "A printed limit ('< 0.1', '>= 50') stays a limit through the arithmetic: exact interval algebra "
          'gives the values a derived quantity can take, which is neither a point nor a confidence interval',
 'use_when': 'a document reports some values only as bounds (below detection, above the highest amount '
             'tested) and a difference, a ratio or a fraction of them is still wanted, without treating a '
             'bound as a measured point and without inventing an uncertainty',
 'files': ('task.py',),
 'shows': 'from fractions import Fraction\n'
          'from function_library.literature.experimental_activity_evidence_literature_rate_domains import '
          '_point, _subtract, _divide, _project, INF\n'
          '\n'
          'reference = _point(Fraction(10))\n'
          'test = (-INF, False, Fraction(2), False)\n'
          'ratio = _divide(test, reference)\n'
          'assert ratio == (-INF, False, Fraction(1, 5), False)\n'
          "shown = _project(ratio, basis='reported_operand_algebra', "
          "conditioning='reported_endpoint_normalization_unit_relations')\n"
          "assert shown['kind'] == 'upper_bounded' and shown['lower'] is None and shown['upper'] >= 0.2\n"
          "decrease = _project(_subtract(_point(Fraction(1)), ratio), basis='reported_operand_algebra', "
          "conditioning='reported_endpoint_normalization_unit_relations')\n"
          "assert decrease['kind'] == 'lower_bounded' and decrease['lower'] <= 0.8 and "
          "decrease['lower_inclusive'] is False\n"
          'assert _divide(test, (Fraction(0), True, Fraction(3), False)) is None',
 'runs': 'python',
 'seen_in': (('literature/experimental_activity_evidence_literature_rate_calculations.py',
              'populate_rate_contrast calls native_domain_trace and apply_native_domains when it is asked '
              'for the bound arithmetic, and keeps the trace in the sheet as native_bound_arithmetic'),
             ('literature/experimental_activity_evidence_literature_rate_storage.py',
              '_validate_native_saved derives the trace again from the saved extraction on every read and '
              'refuses a sheet whose trace or cells differ; LiteratureRateSourceDomainProjection returns '
              "each row's domain from the trace"),
             ('literature/experimental_activity_evidence_literature_completion_time_calculations.py',
              'the same algebra (_divide, _encode, _project) on times, whose operand intervals start at zero '
              '(a time is positive) and not at minus infinity'),
             ('literature/experimental_activity_evidence_literature_active_site_calculations.py',
              'the same algebra (_subtract, _multiply, _divide, _contains_zero, _point, _encode, _project) '
              'on amounts, where a quantity limited from above starts at zero'),
             ('literature/experimental_activity_evidence_literature_rate_native_inputs.py',
              'native_pair_reason says whether the two arms may be compared at all; the operands here are '
              'the numbers this reader kept, with their relation (point, lt, le, gt, ge) and exact unit '
              'scale')),
 'leads_to': [('literature/lessons/evolutionary_history_evidence_literature_rate_domains/apply_native_domains/an_exact_interval_is_handed_on_as_floats_that_can_only_be_wider_and_a_cell_takes_only_what_its_slots_can_hold.py',
               'how the exact interval is handed on as floats that can only be wider, and what a cell with '
               'one value slot and one bound slot takes from it'),
              ('literature/lessons/experimental_activity_evidence_literature_rate_domains/rate_source_domain_cells_schema/a_richer_view_of_returned_cells_is_the_old_closed_form_with_one_closed_field_and_is_shown_by_the_old_display_and_one_table.py',
               'how the interval reaches the cells another Episode receives: a richer view of the returned '
               'rows with one closed field for it'),
              ('literature/lessons/experimental_activity_evidence_literature_rate_calculations/populate_rate_contrast/the_same_contrast_from_a_table_or_from_quoted_operands_differs_in_who_declares_the_model_and_in_how_limits_travel.py',
               'the rate contrast that calls this arithmetic on its quoted route, and how a printed limit '
               'travels on every one of its cells')],
 'says': 'The point. native_domain_trace turns each operand of a two-arm rate comparison into an interval of '
         'exact fractions and computes the derived quantities on intervals: the printed token times the '
         "exact unit scale; a point is [q, q], '< q' is (minus infinity, q), '<= q' is (minus infinity, q], "
         "'> q' is (q, plus infinity) and '>= q' is [q, plus infinity). The difference reference minus test, "
         'the ratio test over reference and one minus that ratio are computed by interval subtraction, '
         'multiplication and division with open and closed ends kept. A ratio whose reference interval '
         'contains zero is undefined (reason zero_reference_rate), and the derived quantities exist at all '
         'only if the two arms are comparable (same endpoint and normalization, same dimension, no '
         'observation counted twice); otherwise each carries the reason. The other components (the standard '
         'errors and the like) are kept as the stored point.\n'
         "What the result means, in the module's own words. Marginal source limits define a Cartesian "
         'enclosure, not co-attainability and not a confidence interval: it is the box of every combination '
         'of the two limits, and does not say which combinations can occur together. Every component of the '
         'trace records the rows it rests on, its exact interval, its basis (a reported point, a reported '
         'limit, operand algebra, a stored number) and the conditioning (the recorded endpoint, '
         'normalization and unit relations, or the stored source cell). The module neither reads a source '
         'nor fits a model.\n'
         "When to use it: where the document's own limits are the only information about the operands, and "
         'the question is what a derived quantity can be given only that. The calculators of times and '
         'amounts reuse the same algebra with operand intervals that fit their quantity.\n'
         'Fixed numbers: none takes a decision of an Episode; the intervals are exact, and the zero test and '
         'the open and closed ends are the arithmetic of the intervals.'}
