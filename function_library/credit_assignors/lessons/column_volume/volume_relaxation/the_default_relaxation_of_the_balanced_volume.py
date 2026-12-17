LESSON = {'topic': 'The relaxation balanced_volume uses when none is chosen: 1 over twice the number of columns',
 'use_when': 'asking what relaxation the default volume uses, or choosing another to tune the credit',
 'files': ('credit.py',),
 'says': "volume_relaxation(columns) gives 1 / (2 C) for C columns, half of one column's share, and raises "
         'ValueError for fewer than one column or a value that is not an integer. balanced_volume calls it '
         'when no relaxation is given, so credit.py rarely calls it; call it to start from the default and '
         'scale it when tuning. The relaxation is the number that sets how much a first result in an empty '
         'column earns.',
 'shows': 'from function_library.credit_assignors.column_volume import volume_relaxation\n'
          '\n'
          'assert volume_relaxation(4) == 0.125',
 'runs': 'python',
 'leads_to': (('credit_assignors/lessons/column_volume/balanced_volume/when_an_offset_volume_and_when_a_pure_product.py',
               'what a smaller or larger relaxation does to the credit, and when the offset is wanted at all '
               'rather than the pure product'),
              ('episodes/lessons/gene_annotation/spread_over_several_kinds_of_evidence_earns_more.py',
               "the same kind of setting in a working Episode's credit, its epsilon, with the value chosen "
               'and what a smaller one weighs more'),
              ('episodes/lessons/answer_question/find/whose_decision_a_fixed_number_takes.py',
               'the test of whether a number may stay fixed: a weight inside scoring code, like this '
               'relaxation, takes no decision from an Episode'))}
