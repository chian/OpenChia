LESSON = {'topic': "Each column's progress: distinct accepted results over its expected total",
 'use_when': 'measuring how far each kind of result has got toward the count it is expected to hold, before '
             'or after a go',
 'files': ('credit.py',),
 'says': 'column_progress(accepted, totals) gives a dict from each column named in totals, in its order, to '
         'its distinct accepted results divided by the larger of its expected total and the number accepted, '
         'so it runs from 0 to 1. A column that accepted leaves out has accepted nothing, and a column '
         'expected to hold nothing is complete from the start. A column that accepted names and totals does '
         'not, or a result accepted in two columns, raises ValueError, as does an empty totals or a negative '
         'or non-finite total. go_credit works out progress itself and returns it as progress_before and '
         'progress_after, so credit.py calls column_progress only to show or test progress apart from a go.',
 'shows': 'from function_library.credit_assignors.column_volume import column_progress\n'
          '\n'
          'progress = column_progress({"code": ["a", "a", "b"]}, {"code": 4, "settings": 2, "data": 0})\n'
          'assert progress == {"code": 0.5, "settings": 0.0, "data": 1.0}',
 'runs': 'python',
 'leads_to': (('credit_assignors/lessons/column_volume/go_credit/paying_a_go_for_progress_across_several_columns.py',
               'the function credit.py calls, which works out this progress before and after a go itself and '
               'pays the gain in volume between them'),)}
