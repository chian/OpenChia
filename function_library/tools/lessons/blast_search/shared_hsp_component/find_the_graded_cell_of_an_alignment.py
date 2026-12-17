LESSON = {'topic': 'Finding the already graded cell of one native alignment by its original hit and alignment numbers',
 'use_when': 'an Episode holds a graded sheet of a database search and a parsed report, and needs the graded cell of '
             'one particular alignment of the report without grading it a second time',
 'files': ('task.py',),
 'says': "shared_hsp_component(grading, hit_ordinal=, hsp_ordinal=, address=None) looks in grading['sheet'] (which "
         'must be a blast_database_sheet) at the hit whose hit_index is hit_ordinal and picks the alignment whose '
         "hsp_source_map entry is exactly {'hit_index': hit_ordinal, 'hsp_index': hsp_ordinal}. It returns "
         "(component, {'hit_row', 'hsp_row'}), the cell and where it sits in the sheet's compact arrays, and raises "
         'ValueError when the sheet is not that sheet, a map does not match its components, the address is found '
         'zero or several times, or a given address differs from the found one. The match is by the native ordinals, '
         'never by array position or by equal scores, so two alignments that look alike cannot be joined; the '
         'compact positions are kept only so the cell can be found again.'}
