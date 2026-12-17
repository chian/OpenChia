LESSON = {'topic': 'A time to reach an endpoint is a strictly positive duration, so a printed limit on it becomes an '
          'interval whose lower edge is an open zero and not minus infinity, and two such times give a ratio '
          'and its inverse',
 'use_when': 'working out a ratio of two durations (a time to completion, to equilibrium, to a stated state) '
             "from times a document reports, some of them only as limits ('less than 10 min', 'more than 18 "
             "h'), where the quantity can never be zero or negative and a limit on it must still be worth "
             'something in the arithmetic',
 'files': ('task.py',),
 'says': 'Point: populate_completion_time_components takes what the reader of this family read (the pattern '
         'of a calculator of a family, and of a printed limit kept as a limit through the arithmetic, is in '
         'the two lessons named below) and fills four cells: the numerator time and the denominator time, '
         'each in minutes, their ratio (numerator over denominator) and the inverse ratio (denominator over '
         'numerator), both dimensionless. What is particular to this family is the interval each time '
         'becomes, because a duration is positive.\n'
         'Each reported time, already converted to exact minutes, is an interval of exact fractions: a '
         "printed point is [q, q]; 'less than q' is (0, q); 'at most q' is (0, q]; 'more than q' is (q, "
         "infinity); 'at least q' is [q, infinity), closed at q only when q is above zero. The family that "
         'measures rates puts minus infinity at the lower edge of an upper limit, because a rate difference '
         "may be negative; here the lower edge of an upper limit is an open zero, so 'more than 18 h' over "
         "'less than 10 min' gives a ratio above 108 (a lower-bounded cell), where an interval that holds "
         'zero could not be a divisor and the ratio would have no value at all. The positivity is stated as '
         "a condition of the cell (conditional_on holds 'strictly_positive_physical_completion_time') and "
         'not as something the source reported, and an inverse of an interval whose edge is the open zero is '
         'an interval that reaches infinity. A time that is not above zero is never an interval at all: the '
         'reader marks it nonpositive_physical_time and the cell is empty; a lower limit that starts at zero '
         "('more than 0 min') is kept, since it says only that the time is positive.\n"
         'What a cell gives back. When the exact interval is one point, the cell holds a float value and '
         "status 'point'; when it is an interval, status 'bounded' and no value, with reported_domain (the "
         'interval as floats rounded outward so the float interval always contains the exact one, with its '
         'kind: point, finite interval, lower bounded, upper bounded) and exact_domain (the fractions as '
         'text). An edge that cannot be shown as a finite float empties the cell with numerical_model_range. '
         'The cell is marked approximate when the source qualified the number as approximate; no tolerance '
         'or noise is invented for it. The two limits of a ratio are marginal, so the interval is the box of '
         "every combination (reported_operand_cartesian_enclosure in the cell's conditions), not which "
         'combinations can happen together and not a confidence interval.\n'
         "Each time stands alone: the numerator's cell is filled whenever the numerator was read, whatever "
         'is known or unknown of the pair, and takes its reason from its own operand alone. The two pair '
         "cells are two forms of one comparison and are marked so (the limit 'ratio and inverse are "
         "dependent representations'): a designer who counts them counts one contribution.\n"
         'Fixed numbers: none takes a decision of an Episode. The zero edge and which edges are open are the '
         'definition of a positive duration; minutes are the one unit the arithmetic is done in (seconds are '
         "1/60, hours 60, from the reader's table); the outward rounding only shows an exact fraction as a "
         'float.\n'
         'When the other design is right: a quantity that may be zero or negative (a difference of rates, a '
         'change) keeps minus infinity at the lower edge of an upper limit, as the rate family does.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_rate_domains.py',
              '_divide and _project, the interval algebra and the outward float projection this calculator '
              'borrows; its own _operand there puts minus infinity where this family puts an open zero'),
             ('literature/evolutionary_history_evidence_literature_completion_time_inputs.py',
              "_derived_quantity makes each time's exact minutes, its bound and its reason "
              '(nonpositive_physical_time, unsupported_source_time_unit and the others) before this '
              'calculator turns it into an interval'),
             ('literature/experimental_activity_evidence_literature_completion_time_calculations.py',
              'the same code, made for the other kind of evidence; nothing differs in what it does')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_completion_time_inputs/read_completion_time_inputs/a_duration_is_read_from_the_bytes_with_its_unit_selected_apart_and_converted_only_from_a_short_table.py',
               "how the reader makes each time's exact minutes, its bound and the reason a time is left "
               'empty (nonpositive_physical_time, a unit outside the table), which this calculator only '
               'turns into intervals'),
              ('literature/lessons/experimental_activity_evidence_literature_rate_domains/native_domain_trace/a_printed_limit_stays_a_limit_through_the_arithmetic.py',
               'the plain form of a printed limit kept as an interval through the arithmetic, with minus '
               'infinity at the open edge, which this lesson changes to an open zero for a time'),
              ('literature/lessons/literature_perturbation_calculations/populate_source_restoration/the_calculator_of_a_family_fills_cells_and_judges_nothing.py',
               'what every calculator of a family does alike: one cell per component with its formula, '
               'origin, conditions and reason, and no threshold, grade or credit'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_native_inputs/native_pair_reason/two_values_of_one_quantity_are_compared_only_when_the_source_states_what_makes_them_comparable.py',
               'the ordered checks that decide when the two pair cells are filled, with completion times '
               'beside the other kinds of quantity'))}
