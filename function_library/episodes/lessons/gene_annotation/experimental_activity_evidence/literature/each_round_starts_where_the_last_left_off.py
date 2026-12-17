LESSON = {'topic': 'Each round is handed by code the latest sheet and every paper already examined, so successive '
          'rounds continue one piece of work instead of repeating it',
 'use_when': 'a parent sends the same child several times on one question and each run must start from what '
             'the earlier runs left: their graded results and the sources they already opened, passed by '
             'reference and never as text',
 'files': ('messages/msg_to_child.py',
           'messages/read_from_child.py',
           'messages/internal_summary.py',
           'messages/read_from_parent.py'),
 'says': "The model writes one thing of a commission, the round's objective, a non-empty text in a one-field "
         'form. Code writes the rest from what this Episode holds: the records that give the question its '
         'context, the task, the claim by reference, the sheet states of the latest round (or the states it '
         'was given, before any round), every paper the pages of its earlier rounds examined, the scope, and '
         'every record it holds, passed in custody. It asks back three things: the sheet states, so the next '
         "round starts from them; the papers examined, so the next round's searches do not offer them again; "
         'and the relevant sources found, as a count and references. From each return it takes the credit, '
         'the per-claim scores, the row features, the sheet references, the examined papers and the relevant '
         "sources, and nothing of the child's working. So the rounds form one line of work on one sheet: "
         "each continues the sheet the last one left, no paper is opened twice in this Episode's run, and "
         'only references and controlled values cross between Episodes. Nothing is checked against the child '
         'here: a commission its form does not admit, or a record this Episode does not hold, fails where '
         "the child is built. From its own parent it takes the question's context, the one task, the claim, "
         "the scope, the records passed and, when an earlier run worked on the same claim, that run's sheet "
         'states; it is handed no search, paper or source, since the chain below finds them. The examined '
         'papers are gathered within one run of this Episode: they are not part of what it hands up.',
 'leads_to': [('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/one_query_by_reference_with_an_objective_written_for_it.py',
               'The same kind of commission one level down, where the child is handed one written query by '
               'reference with the papers examined so far, and how the objective written for it steers which '
               'papers are opened.'),
              ('literature/lessons/literature_finding_forms/sheet_return_fields/one_return_form_serves_every_level_of_a_chain_and_a_parent_gets_the_fields_it_selected_as_counts_and_references.py',
               'The one return form the rounds answer in: which fields a parent selects when it commissions, '
               'and why the list of papers examined is added only at the levels that use it and goes no '
               'higher.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/commissions_that_carry_the_sheet_by_reference.py',
               "The parent's side of the same passing: how the claim tester fills this Episode's commission "
               'and adds the sheet states its latest child left, so that its own runs continue one sheet '
               'too.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/from_a_paper_to_a_score_one_sheet_filled_where_the_evidence_is_whole.py',
               'The whole chain the sheet goes down and comes back up through, level by level, and how the '
               'papers examined travel from the search to this Episode and no higher.')]}
