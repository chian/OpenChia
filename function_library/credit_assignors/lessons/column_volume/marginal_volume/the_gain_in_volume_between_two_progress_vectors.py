LESSON = {'topic': 'The gain in volume from one progress vector to the next',
 'use_when': "paying for a change in the columns' progress when the progress before and after are already "
             'known',
 'files': ('credit.py',),
 'says': 'marginal_volume(before, after, volume=) is the volume of after less the volume of before, never '
         "below zero. Both are lists of one progress per column in the same order, and no column's progress "
         'may fall, else ValueError; lists of different lengths also raise ValueError. volume is '
         'balanced_volume unless another is given. go_credit calls it on the progress it works out from the '
         'accepted results, so credit.py calls go_credit and this only when it holds the progress itself.',
 'shows': 'from function_library.credit_assignors.column_volume import dominated_volume, marginal_volume\n'
          '\n'
          'assert marginal_volume([0.5, 1.0], [1.0, 1.0], dominated_volume) == 0.5\n'
          'assert marginal_volume([0.5, 0.5], [0.5, 0.5]) == 0.0',
 'runs': 'python',
 'leads_to': (('credit_assignors/lessons/column_volume/go_credit/paying_a_go_for_progress_across_several_columns.py',
               'the call that works out the progress from accepted results and expected totals and then pays '
               'this gain, which credit.py uses in place of this one'),
              ('credit_assignors/lessons/column_volume/balanced_volume/when_an_offset_volume_and_when_a_pure_product.py',
               'which volume to pass as the volume argument, and what each does to a go that adds to only '
               'one column'))}
