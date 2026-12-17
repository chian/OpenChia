LESSON = {'topic': "Taking in only controlled data, and handing up the records so the parent's code can score them "
          'again with what it holds from elsewhere',
 'use_when': 'a parent must merge what a child found with evidence from its other children, or commission '
             'the same child again later, and should decide whether to offer it again from whether it can '
             'still add anything',
 'files': ('messages/read_from_parent.py', 'messages/final_to_parent.py'),
 'says': "Hand up records, not a summary, when the parent's own code will score them together with other "
         'evidence. The Episode reads controlled data only (the scope, its records, optionally '
         "evidence_refs; the parent's message text is not used) and returns controlled data only: its credit "
         'and the finding per sequence, and, when selected, record_refs and remaining_max_potential. The '
         'root of gene_annotation selects both and computes the same scoring sheet itself, with the same '
         'function, over these records and the claims its other children kept, so one table serves both and '
         "a claim found elsewhere earns at the root with no new commission. The root's credit multiplies by "
         "this sheet's credit, because nothing else it finds is worth anything until an organism is called. "
         'The root offers this Episode again while its remaining_max_potential is above 0 or it has not yet '
         'been commissioned, since it should be offered while there is a chance it will improve things, and '
         'passes back the records it returned as evidence_refs, so runs already held are not offered again '
         'and the sheet goes on from where it stood.',
 'leads_to': (('episodes/lessons/gene_annotation/what_passes_up_starts_at_the_parents_decision.py',
               "the pathway this is one case of: what passes up is set by the parent's next decision, with "
               'the test for a field and the other forms a return takes'),
              ('episodes/lessons/gene_annotation/evidence_one_child_finds_counted_on_another_childs_part.py',
               "the parent's side in full: how it puts a claim another Episode's search kept on this sheet "
               'and scores it at every go, and when a commission of a checking Episode is needed instead'),
              ('episodes/lessons/gene_annotation/credit_a_product_that_puts_the_work_in_order.py',
               "why the parent's credit multiplies by this sheet's credit, and how its max potential then "
               'puts the work in order without a gate'),
              ('episodes/lessons/gene_annotation/a_commission_leaves_the_answer_out.py',
               'the message down in full: why the commission names the scope and the records held but no '
               'candidate taxon, and when a child is handed an answer because checking it is its work'))}
