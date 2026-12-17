LESSON = {'topic': 'Competing candidates kept as rivals and never removed, and a test credited for separating the two '
          'leaders',
 'use_when': 'candidates may compete for the same part of the input and both may stand; no possibility '
             'should be lost, but work should go to telling the leading ones apart',
 'files': ('credit.py', 'task.py', 'messages/final_to_parent.py'),
 'says': 'Competing candidates are kept as rivals, never removed, so no possibility is lost, and credit '
         'sends work to telling the leaders apart, so time is not spent on what may not matter. Two slots of '
         'a competing type (gene, coding sequence, tRNA, rRNA), neither one slot nor nested, are rivals when '
         'they share 60 letters or more (RIVAL_LETTERS), or, with a tRNA or rRNA, more than half (RNA_SHARE) '
         "of the RNA gene's letters. A rival is a competitor, not a verdict: nothing is lowered for having "
         'one. Each test is paid by the absolute difference of the moves of the two leading rivals it can '
         'measure; with one candidate there is nothing to separate. The model sees the calls that have a '
         'rival with their ranks, and only a count of the rest. The cuts are hard and the degrees are in the '
         'scores. The 60 letters come from the literature (Palleja, Harrington and Bork 2008; Schlub and '
         'Holmes 2020) and the half is a setting; both are cuts inside scoring code, not decisions taken '
         'from the Episode.',
 'leads_to': (('episodes/lessons/gene_annotation/rivals_kept_and_the_two_leaders_told_apart.py',
               'The same design followed through the three Episodes that use it, what each shows its model '
               'and passes up, and when a credit for telling the leaders apart is the wrong one.'),
              ('grading/lessons/differential_credit/differential_credit/credit_for_new_candidates_and_the_separation_of_the_two_leaders.py',
               'How the differential is worked out test by test, which candidates a test can measure, and '
               'why one pair a test and not every pair.'),
              ('grading/lessons/feature_candidates/same_slot/one_candidate_nested_or_rivals_from_located_statements.py',
               'The plain facts kept beside each rival (shared letters, type, strand, frame) for whoever '
               'judges the pair later, and how one slot and nesting are told from rivals.'))}
