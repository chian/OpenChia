LESSON = {'topic': 'Holding the native measurements of one two-sequence BLAST search in a sheet, after every operand '
          'is checked',
 'use_when': "an Episode compares exactly two sequences with a BLAST program and must keep the program's own "
             'measurements, unaltered, tied to the two sequences actually supplied',
 'files': ('task.py',),
 'says': 'populate_blast_pairwise_sheet(search, *, operand_bindings) takes one already-parsed search of a '
         'pairwise report and the descriptions of the actual query and reference sequences (reference, '
         'length, molecule, native id, artifact key, selected interval), checks them against each other, and '
         "returns the sheet {'schema': 'blast_pairwise_result_sheet', 'search', 'operand_bindings'} with the "
         'native observations unchanged. It does no file access, acquisition, execution, selection or model '
         'call, and it only checks: every disagreement raises ValueError with a code. It refuses a search '
         'with more than one reported subject (a pairwise search has one), a program context that is not a '
         "pairwise sequence-against-sequence context, a molecule that does not suit the program's query or "
         'subject unit, a reported query length different from the supplied one (unless the supplied '
         'selected interval accounts for it), an identifier the report names that is not the supplied '
         "sequence's, a table of measurements that does not match the original report, and reporting counts "
         'that disagree with the report. A generated name of the form Query_N never qualifies a sequence by '
         'itself. Use it as the entry to the pairwise calculation; the sheet is the record, the calculation '
         'below it is separate.'}
