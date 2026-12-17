LESSON = {'topic': "The volume as the product of the columns' progress, which is zero while any column is empty",
 'use_when': 'choosing which volume credit uses, and whether work on one column should earn nothing until '
             'the other columns have something',
 'files': ('credit.py',),
 'says': "dominated_volume(progress) is the product of the columns' progress, each from 0 to 1 (else "
         'ValueError, as for an empty list). It is zero while any column is empty, so a go earns nothing on '
         'one column until every other has something, and it is one only when every column is complete. Pass '
         'it as the volume argument of go_credit or marginal_volume when that is the credit wanted; '
         'balanced_volume is the default and has no such cliff.',
 'shows': 'from function_library.credit_assignors.column_volume import balanced_volume, dominated_volume\n'
          '\n'
          'assert dominated_volume([1.0, 0.0, 0.5]) == 0.0\n'
          'assert dominated_volume([0.5, 0.5]) == 0.25\n'
          'assert balanced_volume([1.0, 0.0, 0.5]) > 0.0',
 'runs': 'python',
 'leads_to': (('credit_assignors/lessons/column_volume/balanced_volume/when_an_offset_volume_and_when_a_pure_product.py',
               'how to choose between this product and the offset volume, and how to make only one column '
               'pure while the others keep the offset'),
              ('episodes/lessons/gene_annotation/credit_a_product_that_puts_the_work_in_order.py',
               "a working Episode's credit that uses a pure multiple so that what must come first is worth "
               'something before what depends on it, with the forecast of each step following the same '
               'arithmetic'))}
