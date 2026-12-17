LESSON = {'topic': "Taking from a child's return only numbers, flags, record references and defined rows, so nothing "
          'a model wrote reaches the parent',
 'use_when': "deciding what a parent keeps of a child's return, so that its decisions and its scoring read "
             'facts and never free text',
 'files': ('messages/read_from_child.py', 'messages/internal_summary.py'),
 'says': 'Only controlled data comes back: no paragraph a model wrote, so no opening for prompt injection; '
         "where the parent's answer is not made of a child's words, as here, this overrides everything else. "
         "Of a child's finding the parent keeps only bools, ints and floats under the child's own field "
         'names; text, lists and nested records stay with the child. Score rows, claims and record '
         "references are read by functions written against that child's own return form, and the credit is "
         'taken as returned, never bounded, clamped or rescaled.',
 'leads_to': (('episodes/lessons/gene_annotation/what_passes_up_starts_at_the_parents_decision.py',
               'the whole path this is one end of: which fields the parent asks for, and when the found '
               "words themselves rightly go up, as where the parent's answer is made of them"),
              ('episodes/lessons/gene_annotation/reading_childrens_credits_that_measure_different_things.py',
               'how the credit taken as returned is then kept per item and per axis: a standing credit '
               'replacing, a rise added'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/controlled_numbers_up_and_the_sheet_by_reference.py',
               "the child's side of the same rule: a chain that takes back and hands up only numbers, "
               'counts, words from a fixed list and references'))}
