LESSON = {'topic': "Credit as a product of the children's credits, so that what must come first is worth something "
          'before what depends on it',
 'use_when': 'the work depends on an order (the parts must be found before what each part is can earn) and '
             'that order should come from credit as a multiplier rather than from a fixed pipeline or a gate',
 'files': ('credit.py', 'task.py'),
 'says': "The credit is v_o * (1 + S * v_f * prod_i (1 + K * v_i) ** w_i) (`root_credit`): the organism's "
         "credit multiplies everything, feature calling's is the base, and the evidence axes multiply the "
         'base. Each factor multiplies what depends on it, because an annotation means nothing until its '
         'feature is settled and nothing earns without an organism call. `max_potential` follows the same '
         'arithmetic, so a step whose prerequisite has no credit is forecast at 0 and the order organism, '
         'features, annotations comes out of the credit while every step stays offered. Use the product '
         'where one part is worthless until another is settled; independent kinds of evidence, like the '
         'axes, merge by the offset product (`hypervolume`), where one at 0 erases nothing. The model sees '
         "each child's `gain_of_one_credit`, what one more unit of its credit would add now, so the "
         "multiplier is in view. Fixed numbers: S = 1.0, a setting that weighs the features' part against "
         "the organism's credit alone; the unit in `gain_of_one_credit` is one of the child's own. Neither "
         'decides for the model.',
 'shows': 'from function_library.episodes.gene_annotation.credit import AXIS_WEIGHTS, root_credit\n'
          'none = {slot: 0.0 for slot in AXIS_WEIGHTS}\n'
          'print(root_credit(5.0, none, 0.0))   # no organism credit: 0.0\n'
          'print(root_credit(0.0, none, 2.0))   # the organism alone: 2.0\n'
          'print(root_credit(3.0, none, 2.0))   # with feature calling: 2 * (1 + 3) = 8.0\n'
          "print(root_credit(3.0, {**none, 'sequence_homology_evidence': 1.0}, 2.0))   # 2 * (1 + 3 * 2) = "
          '14.0\n',
 'runs': 'python',
 'leads_to': (('episodes/lessons/gene_annotation/never_a_rule_that_refuses_forces_or_forbids_a_choice.py',
               'the whole path this credit serves: why the order is left to credit rather than to a rule '
               'that holds a step back, and which steps may still be left off the list'),
              ('episodes/lessons/gene_annotation/spread_over_several_kinds_of_evidence_earns_more.py',
               'the offset product used for the evidence axes, which merges independent kinds so that one at '
               '0 erases nothing'),
              ('episodes/lessons/gene_annotation/reading_childrens_credits_that_measure_different_things.py',
               'how each factor of the product is read from what the children return: which credits replace, '
               "which add, and that the organism's is computed by the parent"),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/its_credit_beside_its_children_and_parent.py',
               'how the credits of the levels below differ from this product: fixed units toward a target '
               'for a job child, open differential progress for an evidence child'))}
