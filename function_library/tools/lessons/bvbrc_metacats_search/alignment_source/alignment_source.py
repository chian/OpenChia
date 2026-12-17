LESSON = {'topic': 'Finding the held alignment source and its graded sheet for a held alignment product',
 'use_when': 'reading, from the records, the sheet of an alignment that a previous Episode produced and graded, '
             'given the data product row that labels the alignment',
 'files': ('task.py',),
 'says': 'alignment_source(reader, row) returns the one source of provider bvbrc_msa whose alignment artifact is the '
         'one the product row labels, together with the sheet of its grading. It expects exactly one such source and '
         'one grading entry; if there are none or several it raises, which is the loud refusal of records that do '
         'not hold the alignment as it should. It is what lets the groups be built from what was graded (the '
         'reference sequences and their candidates) and not from anything the model says.'}
