LESSON = {'topic': "What a child is told: a small form of fixed choices the parent's model fills, a fixed objective, "
          'and an assignment code builds with every record the child will read',
 'use_when': 'a parent commissions children whose work is fully set by a few choices, and the message should '
             'carry only those choices and the records they name, with no free text for the child to misread',
 'files': ('messages/msg_to_child.py',),
 'says': "A commission is controlled data only: the objective is the Episode's own fixed text for the child, "
         'and the message is a small form of values drawn from what is held (commission_fields). It is '
         'filled where the message is made, because choosing what message to pass is part of the message '
         'design, not a decision of the task. A field with one possible value is filled by code, the rest by '
         "the Episode's model, shown best_commission (the commission the step's max potential is for) and "
         'what is held of that kind of work. A form that names what cannot be commissioned at all is asked '
         'again; whether a commission that can run is worth making is never checked. Code then builds the '
         "child's assignment: every held record the commission names, followed name by name, the records the "
         'child settles annotations from, the credit units and, for a commission that continues a running '
         "job, that job's records, so nothing is submitted again. The returns selected are what this Episode "
         "needs: all a job child's records, so it can read the job's state and pass them back later; only "
         'the graded records of all_vs_all, which closes its own jobs.',
 'leads_to': (('episodes/lessons/gene_annotation/sequence_homology_evidence/who_writes_a_commission_and_what_travels_by_reference.py',
               'The whole path of a commission across the tree, of which this form is the plainest case: who '
               'writes which part, what travels by reference, and when a free-text objective is right '
               'instead.'),
              ('model_exchange/lessons/validity_fix/filled_form/a_model_fills_a_form_that_code_reads.py',
               "How the form is asked of the parent's model: filled_form checks only the form and asks the "
               'same model again, shown its answers, until it fits.'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/a_proved_most_possible_gain_for_every_step.py',
               'Where best_commission comes from: the bound proved for each offered step, and the commission '
               'that bound is for.'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/bvbrc_msa/what_it_takes_from_the_parent_and_hands_back.py',
               'The receiving side of one such commission: the job child reads it only in read_from_parent, '
               'raises on a wrong one, and hands back the record lists this Episode selects.'))}
