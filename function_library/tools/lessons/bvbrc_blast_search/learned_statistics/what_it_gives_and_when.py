LESSON = {'topic': 'What the estimate table has learned of each offered kind of search',
 'use_when': 'an Episode whose model must commit an estimate of how long a long external job will take, and should '
             'be handed the figure the record of earlier jobs gives rather than invent one',
 'files': ('task.py',),
 'says': 'learned_statistics(table, query_length, now, databases=) gives, for each "program:database" pair, the '
         'trend of its measured durations (how many, their band, the latest ones), the duration curve of seconds '
         'against query length fitted from them and its figure for this query, and the ledger_estimate (basis and '
         'seconds) an estimate of that kind must state. The curve is declared in DURATION_CURVE as seconds = '
         'constant (10) + scale times the query length to the power 1, with the scale fitted from the measured '
         'searches of that kind; it is the form of the fit, not a figure an Episode chooses. The table is read for '
         'at most 500 rows of a kind (LEDGER_ROWS), a read size that takes no decision. Show its result in the '
         'decision that asks for the estimate; check_estimate then requires the figure it gives.'}
