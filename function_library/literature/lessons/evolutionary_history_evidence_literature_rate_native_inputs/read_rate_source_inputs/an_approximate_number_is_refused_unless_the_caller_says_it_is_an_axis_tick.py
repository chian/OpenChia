LESSON = {'topic': 'A variation of the number reader: this copy refuses an approximate number everywhere but a rate, '
          'and the copy for the other kind of evidence lets a figure reader keep an approximate axis tick at '
          'its printed value',
 'use_when': 'choosing whether a number printed as approximate ("about 9", "~9") may be used at its printed '
             'value: right for a tick that only calibrates an axis, wrong for an error, a count or a '
             'condition that goes into arithmetic',
 'files': ('task.py',),
 'seen_in': (('literature/experimental_activity_evidence_literature_rate_native_inputs.py',
              'the same reader with one more argument: approximate_point. When it is true and the number has '
              'only an approximation in front of it (no comparator), the number stays a point. The figure '
              'reader sets it, for axis ticks'),
             ('literature/experimental_activity_evidence_literature_controlled_response_figure_inputs.py',
              'the caller that sets approximate_point for an axis tick of a figure and uses it at its '
              'printed value'),
             ('literature/evolutionary_history_evidence_literature_controlled_response_figure_inputs.py',
              'this kind of evidence: no such argument, so a tick read as a condition number that is '
              'approximate is refused, and the figure reader sets the tick aside as not supported')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_rate_native_inputs/read_rate_source_inputs/only_a_rate_may_be_a_limit_or_approximate_its_spread_and_count_must_be_plain_points.py',
               'the reader both copies share, and why a spread, a count or a condition must be a plain '
               'point'),),
 'says': 'The number reader (see the lesson on rate, spread, count and condition) refuses a number printed '
         'with an approximation sign or word unless its role is the rate, because the arithmetic that uses '
         'an error, a count or a condition takes only exact points. That is what this copy does in every '
         'case.\n'
         'The copy for the other kind of evidence adds one argument, approximate_point, false unless a '
         'caller sets it. When it is true and the only thing in front of the number is an approximation (no '
         'comparator, so not "about >"), the number is read as a point. The caller that sets it reads the '
         "ticks of a figure's axis, and its code comment says an approximate tick is used at its exact "
         'value.\n'
         'When to adjust: set the argument for a caller whose number is an axis tick of a figure; keep the '
         'refusal for every other number, where an approximately printed error, count or condition is a '
         'separate operand that the arithmetic taking it cannot use as a point. This copy has no such '
         'argument: its figure reader sets an approximate tick aside as unsupported.\n'
         'Fixed numbers: none.'}
