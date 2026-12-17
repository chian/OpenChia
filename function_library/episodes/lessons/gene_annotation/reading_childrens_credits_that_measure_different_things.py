LESSON = {'topic': "Turning each child's returned credit into one running credit: a standing credit replaces, a rise "
          'is added, and records go back so the child continues',
 'use_when': 'a parent commissions the same child several times, or on several items, and its children '
             'report credit differently: some their whole standing over what they hold, some only what one '
             'commission added',
 'files': ('messages/read_from_child.py', 'messages/internal_summary.py', 'messages/msg_to_child.py'),
 'says': "`CREDIT_RETURNED` says, per child, whether its returned credit is 'standing' (over every record it "
         "holds) or a 'rise' (since the sheet it was given), read from that child's own credit file. The "
         'parent keeps a credit per axis and per item: a standing return replaces it, a rise is added, and '
         'the axis credit is the sum over items, so moving to a new item adds and overwrites nothing. A '
         'standing credit continues only because each commission passes back what the child returned on that '
         "item; a rise only because the child is passed its last sheet on that claim. The organism's credit "
         'is computed by the parent, not read. No credit is clamped or rescaled, and the parent keeps no '
         "maximum. The model sees `credit_after_each_return`, because an axis's trend says whether it is "
         'still productive.',
 'leads_to': (('episodes/lessons/gene_annotation/experimental_activity_evidence/returning_the_rise_on_a_sheet_a_later_run_continues.py',
               'the child that returns a rise: how its credit is measured against the sheet it is handed, '
               'and when a rise fits better than a standing credit'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/its_credit_beside_its_children_and_parent.py',
               "what each kind of child's credit counts, which is why the children report it on different "
               'terms'),
              ('episodes/lessons/gene_annotation/credit_a_product_that_puts_the_work_in_order.py',
               "how the running credit of each axis is combined into the parent's own credit"),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/the_same_evidence_is_paid_once_whatever_way_it_comes_back.py',
               'the whole path this is one way back of: why adding a standing credit would pay the first run '
               'again and replacing a rise would lose it, beside a repeat priced at 0, tests on one dataset '
               'paid by their best, and names read at their best joining'))}
