LESSON = {'topic': 'Two simple kinds of coherence in one scoring sheet: a setting of the whole input held against '
          'what another source says of it, and the support of parts adding to the whole',
 'use_when': "a candidate's score should agree with what is known elsewhere (one setting of the whole input "
             "that another Episode's evidence states) or with the candidates nested inside it, without a "
             'rule that forbids the other reading',
 'files': ('credit.py', 'task.py'),
 'says': 'A sequence has one genetic code, as it has one organism, so gene findings under different codes '
         'are alternatives: only the code its tests support most is held, and tests under the others are '
         "kept but add to no score, so another code gains only by being better. A code's support is the "
         "finder's summed gene score, which a code that breaks genes into pieces cannot raise. The code is "
         "also held against the organism, because a known organism's code should not be easy to overturn on "
         "sequence alone: a test counts for (1 + s)/(1 + m) of itself, s the organism's support of the "
         "test's code and m its highest support of any code; that is 1 under the organism's code or with no "
         'taxon held, and a half under another code against a leading taxon of score 1. It multiplies every '
         'bit of the test, so the disagreement shows in every score. Nothing forbids the other reading: '
         'every code the length can take is offered, the expected first, each with its share shown. '
         'DEFAULT_GENETIC_CODE 11 is only the code expected with no organism held; the 20,000 letters are '
         "Prodigal's own limit, below which it takes fewer codes. Parts and wholes: a slot's score adds "
         'S/(S+1) of every slot within it by type (a mature peptide in a coding sequence), so support flows '
         "up; an inner slot's entry earns only its own support.",
 'leads_to': (('episodes/lessons/gene_annotation/coherence_is_how_the_whole_picture_scores.py',
               'The general rule these two terms are examples of: where to multiply by agreement, where to '
               'add, and which form of factor fits what a disagreement should do.'),
              ('grading/lessons/feature_candidates/held_readings/one_reading_of_the_whole_sequence_weighed_by_the_organism.py',
               "How the code held is chosen and the organism's share is read from the sheet of candidate "
               'taxa, and which other parts of the Episode read the code held.'),
              ('grading/lessons/prodigal_calls/prodigal_call_sheet/one_genetic_code_per_sequence_compared_by_summed_score.py',
               "Why the gene finder's summed score, and not the number of genes or their confidence, "
               'compares codes, with the measured chromosome that shows it.'),
              ('grading/lessons/taxon_candidates/target_table/nested_candidates_add_up_and_claims_wait.py',
               "How nesting by type is decided and how a part's support flows up to the whole while the "
               "part's entry is paid only once."))}
