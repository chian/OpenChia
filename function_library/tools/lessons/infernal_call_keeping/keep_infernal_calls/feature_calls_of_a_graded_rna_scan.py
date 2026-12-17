LESSON = {'topic': 'The step that turns the graded hits of an RNA family scan into feature calls',
 'use_when': 'a covariance-model scan of a sequence has completed and its graded hits are to become '
             'statements about the sequence, read by the sheet of feature calls',
 'files': ('task.py',),
 'says': 'keep_infernal_calls(ctx, scan_source_ref=, searched_ref=) reads the kept sheet of the scan through '
         'custody, turns its hits into statements, and keeps the call sheet as a retained grading labelled a '
         'data product, plus a source whose operand is the sequence the statements are about, then settles '
         'the feature records of the candidates. It returns the number of statements and the references '
         'kept. The statements are about the searched sequence, or, when that is a derived product with a '
         'mapping (an extracted stretch), the sequence its mapping leads back to; positions are carried back '
         'by that mapping. The type of each family comes from the family-type table named by the manifest of '
         'the database the scan was made against, read from the setting covariance_databases. It decides '
         "nothing and checks nothing: whether and what to scan is the caller's. It runs only after a "
         'completed scan, in the same unit; the sheet of feature calls takes the scan as a test through this '
         'source, whose call sheet has a reader there.'}
