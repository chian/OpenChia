LESSON = {'topic': 'The scale a measure is read on',
 'use_when': "a test's sheet is turned into how certain a task score is and the measure has a start and a target",
 'files': ('messages/read_from_child.py',),
 'says': 'scale_of(measure) returns the target minus the without_work of the measure, as a float, when it names '
         'both, and 1.0 otherwise. A measure that a designing Episode names has only a name and a meaning, so it '
         'reads on a scale of 1. It is the scale certainty_for hands to the test.',
 'shows': 'from function_library.reports.report_reading import scale_of\n'
          'assert scale_of({"name": "m", "without_work": 0.25, "target": 1.0}) == 0.75\n'
          'assert scale_of({"name": "m"}) == 1.0',
 'runs': 'python'}
