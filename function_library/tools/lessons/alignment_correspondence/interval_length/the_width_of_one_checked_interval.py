LESSON = {'topic': 'Width of one interval, absent when no interval was given',
 'use_when': 'a native result gave an endpoint span (start, end) and the number of positions it spans is needed, '
             'where a missing span must stay missing',
 'files': ('task.py',),
 'says': 'interval_length(interval) gives end minus start of a half-open [start, end] pair of integers with 0 <= '
         'start < end, and None when the interval is None. It checks the pair and raises ValueError '
         '(interval_invalid) for anything else, so a malformed span is refused rather than read as a width. Use it '
         'for one reported span; for several that may overlap use interval_union_length.',
 'shows': 'from function_library.tools.alignment_correspondence import interval_length\n'
          'assert interval_length([2, 9]) == 7\n'
          'assert interval_length(None) is None',
 'runs': 'python'}
