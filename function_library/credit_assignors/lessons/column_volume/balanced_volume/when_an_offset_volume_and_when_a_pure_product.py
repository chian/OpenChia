LESSON = {'topic': 'Choosing between the offset volume and the pure product: whether a column must earn nothing until '
          'the others have something',
 'use_when': 'combining several kinds of result or evidence into one credit, and deciding whether one kind '
             'on its own should earn, or whether spread over several kinds should earn more than the same '
             'piled on one',
 'files': ('credit.py',),
 'with': ('dominated_volume', 'volume_relaxation'),
 'says': 'Which volume a credit.py passes to go_credit is a choice about its columns. balanced_volume, the '
         'default, is for columns each worth something on its own, where results spread over several kinds '
         'should earn more than the same amount piled on one kind: its relaxation keeps one empty column '
         'from zeroing the whole, so a first result in any column earns at once. That is what an offset is '
         'for: it keeps one empty column from zeroing the whole product, while the same progress still earns '
         'more spread over the columns than piled on one. Within one column its gain is not linear: it '
         'shrinks as that column fills, which is how it gives larger value to progress on a lagging column '
         'and pulls the Episode toward the column it has left behind. dominated_volume, the plain product, '
         'is for a credit in which no column is worth anything until every column holds something. Where '
         'results of one kind must not earn by themselves (no points for that kind alone) but the other '
         'kinds should, make that one factor pure and keep the offset for the others; it is a choice for '
         'that one column, not for all. Neither volume of this file is that mixed form, since '
         'dominated_volume makes every column pure; a credit.py that wants it passes its own function of the '
         "progress list to go_credit, which takes any. The default relaxation, volume_relaxation's 1 / (2 "
         "C), half of one column's share, is a setting inside the scoring: no choice of an Episode turns on "
         'it; a smaller one brings the volume nearer the product and a larger one nearer a plain average. '
         'The clamp of the result to 0 to 1 only keeps rounding inside the scale.',
 'shows': 'from function_library.credit_assignors.column_volume import balanced_volume, dominated_volume\n'
          '\n'
          '# Spread earns more than the same progress piled on one column.\n'
          'assert balanced_volume([0.5, 0.5]) > balanced_volume([1.0, 0.0]) > 0.0\n'
          'assert dominated_volume([1.0, 0.0]) == 0.0\n'
          '# Within one column the gain shrinks as the column fills.\n'
          'first_half = balanced_volume([0.5, 0.5]) - balanced_volume([0.0, 0.5])\n'
          'second_half = balanced_volume([1.0, 0.5]) - balanced_volume([0.5, 0.5])\n'
          'assert first_half > second_half > 0.0',
 'runs': 'python',
 'leads_to': (('episodes/lessons/gene_annotation/spread_over_several_kinds_of_evidence_earns_more.py',
               "a working Episode's credit that merges independent kinds of evidence by the offset product, "
               'so a kind with nothing yet erases nothing'),
              ('episodes/lessons/gene_annotation/credit_a_product_that_puts_the_work_in_order.py',
               'the other circumstance in a working Episode: a pure multiple where one part is worth nothing '
               'until another is settled, so the order of the work comes out of the credit while every step '
               'stays offered'),
              ('episodes/lessons/gene_annotation/coherence_is_how_the_whole_picture_scores.py',
               'the wider choice of the form of a factor by what a missing or disagreeing part should do: a '
               'floor, a pure multiple, a share or an offset product, side by side in one tree'),
              ('credit_assignors/lessons/column_volume/go_credit/paying_a_go_for_progress_across_several_columns.py',
               'the function that takes the chosen volume, or any function of the progress list, and pays '
               'each go with it'))}
