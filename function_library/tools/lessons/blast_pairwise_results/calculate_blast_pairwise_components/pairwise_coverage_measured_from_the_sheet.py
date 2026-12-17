LESSON = {'topic': 'Computing how much of each of two sequences the BLAST alignments cover, with absence of an '
          'alignment kept distinct from an unproven one',
 'use_when': 'an Episode must say what fraction of a query and of a reference sequence a pairwise BLAST '
             'search paired, and whether a search that reported no alignment really established none',
 'files': ('task.py',),
 'says': 'calculate_blast_pairwise_components(sheet) takes a sheet from populate_blast_pairwise_sheet, '
         "checks it again, and returns {'schema': 'blast_pairwise_result_components', 'components'}: the "
         'pairwise artifacts from the shared correspondence calculation, the coordinate context (reported '
         'length, full length, selected interval and unit for each side), and the selected operand coverage '
         'as a numerator, a denominator and a fraction for the query and the reference. Coverage is measured '
         'against the actual full length of each supplied sequence, not the length the report states, while '
         'the original rows, ends and frames stay as measured. An alignment that falls outside a supplied '
         'selected interval raises ValueError. A search that reports no alignment is recorded as an '
         'established zero result only when the report shows an empty hit array with a count of 0, a native '
         'return code of 0, a complete producer and no issues; otherwise the population state stays unknown '
         'or incomplete, and a nonzero return code or an incomplete producer is added to the issues. The '
         'private flag _retain_correspondence adds the companion correspondence record, used by the job that '
         'stores the result; call without it for the components alone.'}
