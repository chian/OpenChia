LESSON = {'files': ('task.py',),
 'says': 'blast_grading(store, observation, source, reference, native, offset, limit, scope=, grade_result=) does '
         'for one BLAST pair what reference_grading does for the others. It refuses a pair against a BLAST database, '
         "whose subject has no biological reference here. For a pair from an Episode's own pairwise execution it "
         "takes the program, query length and descriptor from the store's view and requires the given source, "
         'reference and native pair to equal that view; otherwise it reads the program and query length from the '
         'saved request. It then builds operands for the query and the reference, requires their units to match the '
         "program's units (a symbol unit is accepted for either) and passes the window of columns given by offset "
         'and limit to the column reader. When the pair has a shared projection it re-reads the original pair and '
         "requires it to equal everything given, then adds the whole pair's retained component. Any mismatch raises "
         'a ContractError before anything is published. The offset and limit only choose which columns are read; '
         'they take no decision from an Episode that knows what it wants to see. Use it for the columns of a BLAST '
         'pair whose reference sequence is stored.',
 'topic': 'Bind retained blast pair to column grading',
 'use_when': 'grading the columns of one retained BLAST high-scoring pair against the stored query and the reference '
             'it hit'}
