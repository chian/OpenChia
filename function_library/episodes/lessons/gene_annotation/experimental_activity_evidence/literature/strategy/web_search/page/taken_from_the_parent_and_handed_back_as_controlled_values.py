LESSON = {'topic': 'It takes from its parent one document, one claim, the sheet so far and an objective from a fixed '
          "list, and hands back its credit, the claim's scores and the sheet's features as numbers and fixed "
          'words',
 'use_when': "an Episode that grades one item must give its parent what the parent's next decision needs, "
             'how much and what kind of evidence and how strong, densified into controlled values and '
             'references and never cut down text',
 'files': ('messages/read_from_parent.py', 'messages/final_to_parent.py', 'messages/internal_summary.py'),
 'says': 'From its parent it takes one paper (its reference, the representation to read and that '
         "representation's artifact), the proposed annotation the claim comes from, the task (the one kind "
         'it does, with a credit unit above 0 that scales its credit), the sheet states the parent holds '
         '(none for the first page of a sheet), the articles already examined, the scope and the records '
         'passed in custody. The objective is one word of a fixed list of three (the evidence is in a table, '
         'in passages, or where is not known), to which the page attaches its own meaning, so no text of the '
         "parent's model reaches the page's model; a word outside the list, or another kind of task, fails "
         'the commission. Its parent sends the third, having not read the paper. It always hands back its '
         "credit and its finding from its latest update: the claim's scores (status, support, opposition, "
         'net, tanh(net / 2)) and, for each subscoring row, its class, experiments, independent groups, '
         'relative deviation, support, opposition, net and status, a number that is null left out rather '
         'than written as 0. On request it adds the references of the sheet states after this page, or the '
         'states it was given if it graded nothing, which the next page starts from, and the paper as a '
         'source lead, with a count, when its latest update holds a measured row for the claim that this '
         'page itself wrote or changed. Records, graders, converted results and any model text stay inside. '
         'What goes up says what kind of evidence it is and how strong, and points to the whole sheet by '
         'reference; nothing is made shorter by cutting.',
 'leads_to': (('literature/lessons/literature_finding_forms/sheet_return_fields/one_return_form_serves_every_level_of_a_chain_and_a_parent_gets_the_fields_it_selected_as_counts_and_references.py',
               'the one return form the page shares with the levels above: which fields are always there, '
               'which a parent selects when it commissions, and how the finding is built'),
              ('literature/lessons/literature_sheet_features/row_features/what_is_handed_on_about_a_graded_record_is_a_table_of_features_read_by_code_each_validated_and_an_unknown_is_never_a_zero.py',
               "how each row's features are read by code and checked, alone and against one another, and why "
               'an unknown is left out rather than written as 0'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/told_by_reference_and_a_fixed_word_handing_up_numbers.py',
               "the parent's side: what the search sends the page, why the page's objective is the fixed "
               'word it is, and what the search keeps of each return'))}
