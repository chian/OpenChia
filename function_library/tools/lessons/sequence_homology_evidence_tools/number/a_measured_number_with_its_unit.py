LESSON = {'topic': 'number: a measured value as the typed number a record of measurements holds',
 'use_when': 'a tool you build publishes what it measured (a score, a count, a length, a fraction) as a record that other '
             'steps and graders read, and each value must be a typed number and not a bare float',
 'files': ('task.py',),
 'says': "number(value, unit_ref=None) gives {'type': 'number', 'value': value, 'unit_ref': unit_ref}, the form every "
         'numeric measurement takes in an observation. unit_ref is None for a plain quantity, or the reference of a '
         'unit record when the number has one. It checks nothing itself: the observation is validated against the '
         'record schema when it is saved. Use it inside measurements(...) so each named value is wrapped the same way.'}
