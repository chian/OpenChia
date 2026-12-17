LESSON = {'topic': 'Counting the positions covered by inclusive intervals, each counted once',
 'use_when': 'masked intervals may overlap and the number of masked residues must not count an overlap twice',
 'files': ('task.py',),
 'says': 'union_length(intervals) takes inclusive (first, last) pairs and returns how many positions they '
         'cover together, with overlapping or nested pairs counted once; the driver uses it per sequence for '
         'the interval form of a mask.',
 'shows': 'from function_library.tools.blast_preparation_driver import union_length\n'
          'print(union_length([(1, 5), (3, 8), (20, 21)]))',
 'runs': 'python'}
