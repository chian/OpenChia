LESSON = {'topic': 'The alignments an Episode holds that MetaCATS can analyse, with their candidates',
 'use_when': 'offering a deciding Episode the alignments it may name in a commission, with the candidates each would '
             'compare',
 'files': ('task.py',),
 'says': 'held_alignments(reader) lists each held data product of kind multiple_sequence_alignment whose plan gives '
         'at least MINIMUM_GROUPS groups of at least MINIMUM_GROUP_SIZE sequences (two of each: a comparison needs '
         'two groups, and a group of one sequence is no group). Each entry gives the alignment, its target (query), '
         'its source, the reference of the group file it would use and the candidates with their sizes. An alignment '
         'below that is not offered, and check_commission refuses a commission that names it and says to choose from '
         'the offered ones. The two minimums are what the comparison needs at all, not decisions of an Episode.'}
