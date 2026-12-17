LESSON = {'topic': 'A child is handed one query by reference, with an objective written for that query, and code adds '
          'the sheet and the papers already examined',
 'use_when': 'a parent hands a child one input it made, by reference, and must tell the child what to look '
             "for in that input's results, while the records, a shared sheet and what was already examined "
             'go along by reference',
 'files': ('messages/msg_to_child.py', 'messages/read_from_parent.py'),
 'says': "The task's answer names only the slot and the reference of one written query. msg_to_child then "
         'asks the same model, in a second call, to fill one field, the objective: what the child should '
         "look for in the results of that query and why, shown the query's reference, the claim, its "
         'assignment, its written queries and what earlier children returned. That objective becomes the '
         "child's goal, and the search child's measuring model scores every hit of the query against that "
         'goal, so the objective steers which papers get opened. Code builds the rest of the commission: the '
         "records that give the question its context, the query's reference (its text never travels; the "
         "child reads the record), the task, the claim's reference, the latest sheet states, every paper "
         'examined so far, the scope and every record this Episode holds. Nothing is checked against the '
         'child: a commission its form does not admit fails where the child is built. Each commission asks '
         'back the sheet states (the next child continues the same sheet), the papers its pages examined '
         '(they are not fetched again) and the relevant source leads. From its own parent it takes the same '
         "kinds of things by reference: the question's context, the one task (finding verified sources, with "
         'its credit unit), the claim, the sheet states the round holds, the papers already examined, the '
         'scope and the records passed to it. It is handed no search and no paper: it writes its own '
         'queries.',
 'leads_to': (('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/told_by_reference_and_a_fixed_word_handing_up_numbers.py',
               "the child's side of this commission: how the query is read through custody, where the "
               'written objective goes, and what the child sends down to each page and asks back'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/a_cheap_measure_of_every_result_as_evidence_for_the_pick.py',
               'how the objective written here becomes the goal a measuring model scores every hit against, '
               'and so steers which papers are opened'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/each_round_starts_where_the_last_left_off.py',
               'the commission this Episode is sent with from its parent: the objective written by the '
               'model, and the latest sheet and every paper already examined added by code'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/who_writes_a_commission_and_what_travels_by_reference.py',
               'who writes each part of a commission (the deciding model, a form filled in the message file, '
               "or code), what travels by reference, and when an objective written by the parent's model is "
               'right rather than a fixed word'))}
