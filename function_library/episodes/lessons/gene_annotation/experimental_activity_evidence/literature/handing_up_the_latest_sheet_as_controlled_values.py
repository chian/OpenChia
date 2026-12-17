LESSON = {'topic': "Handing up the credit and the latest sheet's scores and features as numbers, counts, words from a "
          'fixed list and references, with no text written by a model',
 'use_when': "an Episode must tell its parent what several rounds below it found, in a form the parent's "
             'code can use for its next decision, made small by densifying and never by cutting text at a '
             'length',
 'files': ('messages/final_to_parent.py', 'messages/internal_summary.py'),
 'says': 'It always returns its credit and the finding: the per-claim scores (status, support, opposition, '
         'net, tanh(net / 2)) and the controlled features of each row of the sheet (its class, experiments, '
         'independent groups, relative deviation, support, opposition, net, status). When its parent selects '
         "them, it also returns the latest sheet states, so the parent's next run on the claim continues the "
         'same sheet, and the relevant sources as a count and references. The scores and features come from '
         'the latest round that carried a finding, since a round that changed nothing hands back the sheet '
         'it was given and no finding; the sheet states come from the latest round, or are the ones it was '
         'given when it sent none. It combines and recomputes nothing. Besides references and the normalized '
         'name of the target molecule, every text field of the form is a word from a fixed list, so no '
         'paragraph a model wrote travels up and nothing in the return can carry an instruction to the '
         'reader: only controlled data comes back. The return is far smaller than what the rounds produced, '
         'made so by what it carries, not by cutting: the sheet holds the whole evidence, and what travels '
         'is its references and the features that say what kind of evidence it is and how strong. The papers '
         'examined are not part of this return form.',
 'leads_to': [('literature/lessons/literature_finding_forms/sheet_return_fields/one_return_form_serves_every_level_of_a_chain_and_a_parent_gets_the_fields_it_selected_as_counts_and_references.py',
               'The return form behind this hand-up: the fields that are always there, the ones a parent '
               "selects, and what the finding's scores and row features hold."),
              ('literature/lessons/literature_sheet_features/row_features/what_is_handed_on_about_a_graded_record_is_a_table_of_features_read_by_code_each_validated_and_an_unknown_is_never_a_zero.py',
               "How each row feature is read from the graded row by code and checked against the row's "
               'contract, and why an unknown is left out and never written as 0.'),
              ('episodes/lessons/gene_annotation/what_passes_up_starts_at_the_parents_decision.py',
               "How to choose what goes up from the parent's next decision, and when the found words or the "
               'records themselves go up in place of numbers and references.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/from_a_paper_to_a_score_one_sheet_filled_where_the_evidence_is_whole.py',
               'The whole chain this hand-up is one step of: what every level hands up, and why no paragraph '
               'a model wrote goes up at any level.')]}
