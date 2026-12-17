LESSON = {'topic': 'The default volume: the geometric mean of progress shifted by a relaxation, less the relaxation',
 'use_when': 'choosing or tuning the volume credit uses so that a first result in an empty column earns '
             'something and a lagging column earns more than one far ahead',
 'files': ('credit.py',),
 'says': 'balanced_volume(progress, relaxation=None) is the geometric mean of (relaxation + progress) less '
         'the relaxation: 0 when every column is empty, 1 when every column is complete. Unlike '
         'dominated_volume it pays a first result in an empty column even while the others are empty, and '
         'the same result in a lagging column earns more than in a column far ahead, so the credit pulls the '
         'Episode toward the columns it has left behind. The relaxation is a number to tune: a smaller one '
         'makes the credit more like the product, a larger one makes it more like a plain average. It is '
         'positive and finite or ValueError; when none is given it is volume_relaxation of the number of '
         'columns. Progress outside 0 to 1, or none, raises ValueError. go_credit uses it unless another '
         'volume is passed.',
 'shows': 'from function_library.credit_assignors.column_volume import balanced_volume\n'
          '\n'
          'assert balanced_volume([0.0, 0.0, 0.0]) == 0.0\n'
          'assert abs(balanced_volume([1.0, 1.0, 1.0]) - 1.0) < 1e-9\n'
          'assert balanced_volume([0.5, 0.5, 0.5, 0.0]) > 0.0\n'
          'assert balanced_volume([0.9, 0.1], relaxation=0.01) < balanced_volume([0.9, 0.1], relaxation=1.0)',
 'runs': 'python',
 'leads_to': (('credit_assignors/lessons/column_volume/balanced_volume/when_an_offset_volume_and_when_a_pure_product.py',
               'when this offset volume is the right one and when the pure product is, and how to make one '
               'column pure while the others keep the offset'),
              ('credit_assignors/lessons/column_volume/volume_relaxation/the_default_relaxation_of_the_balanced_volume.py',
               'the value of the relaxation used when none is given, which is the number to start from when '
               'tuning it'),
              ('credit_assignors/lessons/column_volume/go_credit/paying_a_go_for_progress_across_several_columns.py',
               'how credit.py pays each go with this volume: the accepted results by column, the expected '
               "totals, and what comes back for the go's line"),
              ('episodes/lessons/gene_annotation/spread_over_several_kinds_of_evidence_earns_more.py',
               "an offset product of the same kind built into a working Episode's credit over kinds of "
               'evidence, with the setting that weighs agreement across kinds and why it stays fixed'))}
