LESSON = {'topic': 'An exact interval is handed on as floats that can only be wider than it, with its exact ends kept '
          'beside; cells that already have a value slot and one bound slot take from it only what those '
          'slots can hold and the whole interval stays in a trace beside them, while cells built new for the '
          'interval carry both forms themselves',
 'use_when': 'a quantity worked out exactly (as fractions, possibly from printed limits) must be handed to a '
             'form, a store or a parent that holds only finite floats, and the receiver must be able to rely '
             'on the numbers containing every value the exact result allows; or a richer result (an '
             'interval) is added to cells whose slots hold one value or one threshold, without changing what '
             'those slots mean',
 'files': ('task.py', 'messages/final_to_parent.py'),
 'with': ('native_domain_trace',),
 'shows': 'from fractions import Fraction\n'
          'from function_library.literature.evolutionary_history_evidence_literature_rate_domains import '
          '_point, _divide, _encode, _project, INF, apply_native_domains\n'
          '\n'
          'def trace_of(images):\n'
          "    return {'components': {name: {'image': _encode(image), 'reported_domain': _project(image, "
          "basis='reported_operand_algebra', conditioning='reported_endpoint_normalization_unit_relations', "
          "failure=None if image is not None else 'zero_reference_rate')} for name, image in "
          'images.items()}}\n'
          '\n'
          'def empty():\n'
          "    return {'value': None, 'status': 'unavailable', 'unavailable_reason': 'censored_measurement', "
          "'threshold': None, 'bound': 'none'}\n"
          '\n'
          'tenth = _point(Fraction(1, 10))\n'
          "assert _project(tenth, basis='b', conditioning='c')['kind'] == 'finite_interval'\n"
          'below = _divide((-INF, False, Fraction(2), False), _point(Fraction(10)))\n'
          "cells = {name: empty() for name in ('rate_difference', 'retained_fraction', "
          "'fractional_decrease')}\n"
          "apply_native_domains(cells, trace_of({'rate_difference': tenth, 'retained_fraction': below, "
          "'fractional_decrease': (Fraction(0), True, Fraction(1), True)}))\n"
          "assert (cells['rate_difference']['value'], cells['rate_difference']['status']) == (0.1, "
          "'populated')\n"
          "assert cells['retained_fraction']['value'] is None and cells['retained_fraction']['bound'] == "
          "'lt'\n"
          "assert cells['retained_fraction']['threshold'] >= 0.2\n"
          "assert cells['fractional_decrease'] == empty()\n"
          '\n'
          "cells = {name: empty() for name in ('rate_difference', 'retained_fraction', "
          "'fractional_decrease')}\n"
          "apply_native_domains(cells, trace_of({'rate_difference': (Fraction(10) ** 400, False, INF, "
          "False), 'retained_fraction': None, 'fractional_decrease': None}))\n"
          "assert cells['rate_difference']['unavailable_reason'] == 'numerical_model_range' and "
          "cells['rate_difference']['bound'] == 'gt'\n"
          "assert cells['retained_fraction']['unavailable_reason'] == 'zero_reference_rate'\n"
          "assert trace_of({'x': None})['components']['x']['reported_domain']['kind'] == 'undefined'",
 'runs': 'python',
 'says': 'The point. What a printed limit gives through the arithmetic (the lesson named first below) is an '
         'exact interval of fractions. It is handed on in two forms side by side: the exact ends as text '
         'numerator and denominator (_encode; a form cannot hold an exact fraction as a number, and an '
         'infinite end is null), and the same interval as floats (_project) built so that it always contains '
         'the exact one. A receiver that reads the floats can rely on every value the exact result allows '
         'lying inside them; a receiver that needs the exact ends has them.\n'
         'How the floats are made. The lower end is rounded down and the upper end up: when plain rounding '
         "went the wrong way the end is moved one float step outward, and 'projection' says 'exact' only "
         "when every finite end's float equals the exact end, 'outward' otherwise. Which ends are included "
         'is kept. The kind is read off the floats: point, finite_interval, lower_bounded, upper_bounded or '
         "unbounded, and 'undefined' (the reason zero_reference_rate: the divisor may be zero) or "
         "'unavailable' (any other reason) where there is no interval. So a point a float cannot hold, such "
         'as 1/10, is shown as a thin finite interval of two neighbouring floats, not as a point. Where the '
         'float range cannot hold an end, only that end is relaxed outward and left open, because the other '
         'end still says something: a nonzero end that would become 0.0 is kept as an open end at zero or at '
         'the smallest float of its sign, never as a point zero (that zero is an open limit and not a '
         'measured value); an end too large for a float becomes null where the interval then runs on without '
         'end (a hugely negative lower end, a hugely positive upper end), and otherwise the largest float of '
         'its sign (a hugely positive lower end, a hugely negative upper end). Either way the failure '
         'numerical_model_range is set, so the receiver is told that range was lost and is never given a '
         'narrower interval.\n'
         'The edges of the algebra that decide what reaches a cell. Zero times an infinite end is the limit '
         'zero, never NaN, a product with the point zero is exactly zero, and an end at zero is included '
         'when either factor holds zero. A division is refused (it gives nothing) when the divisor interval '
         "holds zero, inside it or as an included end: a ratio over 'below 2' has no value, a ratio of a "
         "printed point over 'above 2' is the open interval from 0 to that point over 2, and a divisor open "
         "at zero ('above 0') is allowed. One minus the ratio takes the ratio's reason, so it is undefined "
         'whenever the ratio is. A failure of the pair is never hidden by a limit on one operand: when the '
         "two arms cannot be compared (the pair check of the family's inputs, or units of different "
         'dimension, incompatible_rate_dimensions) that is the reason given for every derived quantity, and '
         "only a comparable pair falls back to an operand's own reason.\n"
         'The trace. native_domain_trace gives, for every cell of a two-arm rate sheet: input_rows, the '
         'place in the source each operand it depends on was read from (the saved location, or the source '
         'and artifact references with the arm); image, the exact interval; reported_domain, the floats with '
         'kind, inclusiveness, projection and failure; and what it rests on: a printed operand is '
         "'reported_point' or 'reported_censoring', the difference, the ratio and one minus the ratio are "
         "'reported_operand_algebra' under the recorded endpoint, normalization and unit relations, and "
         'every other cell (the standard errors, the profile log ratio, the proposed index) is carried as '
         "'stored_numerical_point' from the number the calculator filled, with no algebra.\n"
         "What a cell takes: the variation. The rate family's cells were already in use with a value slot "
         "and one threshold with a direction (lt, le, gt, ge), and the module's own words are that the full "
         'image stays in the trace and existing rows remain unchanged. So apply_native_domains touches only '
         'the three derived cells and writes into each only what its slots can hold: a failure empties the '
         'cell and makes it unavailable with that reason; a one-sided result gives the threshold and the '
         'direction (equal-or by whether the end is included); a result that is exactly one point, read from '
         'the exact image and not from the floats, gives the value and status populated (so 1/10 still fills '
         'the cell with 0.1); a two-sided or endless interval writes nothing, the cell stays empty and '
         'unavailable as censored_measurement, and the interval is read from the trace. A range failure on a '
         'one-sided result gives both: the cell is unavailable with numerical_model_range and still carries '
         'the relaxed threshold and direction. The trace is saved with the sheet, and a reader who wants the '
         'whole interval takes the separate closed view of the same rows (the lesson on the domain form). '
         'Where the cells are built new for the interval, as for times to completion and for amounts of '
         'protein, nothing has to be squeezed into old slots: each cell carries reported_domain and '
         'exact_domain itself, its status is point, bounded or unavailable, and it holds a value only when '
         'the exact interval is one point whose float is finite and not a false zero. A designer adding an '
         'interval to cells that receivers already read keeps the old slots and puts the interval in a trace '
         'beside them; a designer making new cells puts both forms in the cell.\n'
         'Kept true on every read. When a rate sheet saved with its trace is read back, the trace is made '
         'again from the saved extraction and the saved cells and must equal the saved one; each derived '
         "cell's input_rows, value, status and reason must be what the trace allows; apply_native_domains is "
         'run again on a copy with the thresholds cleared and the saved threshold and direction must equal '
         'what it gives; and every saved value and threshold must be a finite number. So a cell can never '
         'say more than its trace. A sheet saved without a trace is given a domain built only from the point '
         'or threshold it actually saved (basis stored_cell), never a contrast it did not save.\n'
         'The same rule, adjusted elsewhere. A time to completion is positive, so an upper limit on it '
         'starts at an open zero, not minus infinity; a binding constant printed as a limit keeps a '
         'relation, not an interval, and the relation turns over when the limit is on the reference; a '
         'controlled response sums ranges in which a reading off a figure is an interval too; a printed '
         'ratio literal is parsed to exact bounds with its own outward rounding, a log included. Each is '
         'taught in its own lesson, named below.\n'
         'Fixed numbers: none takes a decision of an Episode. The one-step outward move, the smallest and '
         'the largest float are properties of the float format, applied by code so that the floats contain '
         'the exact interval.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_rate_domains.py',
              '_encode and _project are the two forms; native_domain_trace builds the trace; '
              "apply_native_domains fills the slots. This copy keeps the code's comments that give the "
              'reasons: zero times an infinite end is a limit; a float zero of a nonzero end is an open '
              'limit; only the end that cannot be represented is relaxed; a limit never masks a '
              'comparability failure'),
             ('literature/experimental_activity_evidence_literature_rate_domains.py',
              'the same code for the other kind of evidence, without those comments; only its import lines '
              'differ'),
             ('literature/evolutionary_history_evidence_literature_rate_calculations.py',
              'populate_rate_contrast fills the cells first (a limit on an operand leaves the derived cells '
              'empty as censored_measurement), then, when the call names the domain version, makes the '
              'trace, applies it and keeps it as native_bound_arithmetic; under that version a comparability '
              "failure of the pair is the reason before an operand's own"),
             ('literature/experimental_activity_evidence_literature_rate_calculations.py',
              'the same calculator for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_rate_storage.py',
              '_validate_native_saved derives the trace again and checks each derived cell and its threshold '
              "against it; LiteratureRateSourceDomainProjection.project_cells returns each row's "
              'reported_domain from the trace, or from the saved point or threshold alone when the sheet has '
              'no trace'),
             ('literature/experimental_activity_evidence_literature_rate_storage.py',
              "the same read-back check and domain view; its check also requires the outcome's cells to "
              'equal the saved cells'),
             ('literature/evolutionary_history_evidence_literature_completion_time_calculations.py',
              'the variant with new cells: each time and ratio cell carries reported_domain and exact_domain '
              'from the same _project and _encode, status point, bounded or unavailable'),
             ('literature/experimental_activity_evidence_literature_completion_time_calculations.py',
              'the same variant for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_active_site_calculations.py',
              'the same variant for amounts, concentrations and fractions worked out in exact steps'),
             ('literature/experimental_activity_evidence_literature_active_site_calculations.py',
              'the same variant for the other kind of evidence')),
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_rate_domains/native_domain_trace/a_printed_limit_stays_a_limit_through_the_arithmetic.py',
               'where the exact interval comes from and what it means: every combination of the printed '
               'limits, not a confidence interval'),
              ('literature/lessons/experimental_activity_evidence_literature_rate_domains/rate_source_domain_cells_schema/a_richer_view_of_returned_cells_is_the_old_closed_form_with_one_closed_field_and_is_shown_by_the_old_display_and_one_table.py',
               'the separate closed view through which a receiver gets the whole interval of each row, and '
               'how it is shown beside the old fields'),
              ('literature/lessons/evolutionary_history_evidence_literature_completion_time_calculations/populate_completion_time_components/a_time_is_a_positive_duration_so_a_printed_limit_on_it_is_an_interval_above_zero.py',
               'the variant whose cells carry both forms themselves, and a limit on a quantity that cannot '
               'be zero'),
              ('literature/lessons/evolutionary_history_evidence_literature_binding_calculations/populate_binding_contrast/a_printed_limit_keeps_its_direction_through_the_ratio.py',
               'the same rule kept as a relation, turned over when the limit is on the reference'),
              ('literature/lessons/evolutionary_history_evidence_literature_controlled_response_owner_calculations/populate_controlled_response_owner/a_controlled_response_is_summed_over_the_physical_measurements_its_arms_are_and_one_pair_of_arms_is_the_same_sum_cut_to_two.py',
               'the same rule through a signed sum of arms, with a reading off a figure as an interval of '
               'its own kind'),
              ('literature/lessons/evolutionary_history_evidence_literature_ratio_source_validation/validate_relative_signal_saved/a_printed_literal_becomes_exact_bounds_and_a_ratio_of_bounds_widens_outward_to_floats.py',
               'the same outward rounding written again for printed ratio literals, with a log'))}
