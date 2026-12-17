LESSON = {'topic': 'Length covered by a set of intervals, each position counted once',
 'use_when': 'several half-open intervals on one sequence may overlap, touch or repeat, and what is wanted is how '
             'many positions they cover together (coverage of a query by several hits)',
 'files': ('task.py',),
 'says': 'interval_union_length(intervals) takes pairs (start, end) in any order, as lists or tuples, and gives back '
         'the number of positions covered by at least one, so overlap, adjacency and repeats are not counted twice. '
         'The intervals are half-open (end is not covered) and must already be checked as nonnegative with start '
         'below end; the function does not check them. Use it for coverage on one sequence in one unit; summing the '
         'widths instead would count an overlap twice and could exceed the sequence length.',
 'shows': 'from function_library.tools.alignment_correspondence import interval_union_length\n'
          'assert interval_union_length([(0, 5), (3, 8), (8, 10), (20, 22)]) == 12\n'
          'assert interval_union_length([[2, 4], [2, 4]]) == 2',
 'runs': 'python'}
