LESSON = {'topic': "Every fixed number in this Episode's files, what it is for, and why none takes a decision from "
          'the Episode',
 'use_when': "checking whether a fixed number in an Episode's own files is a setting, a guard or a property "
             "of a tool, or a hard-coded decision that should be the Episode's",
 'files': ('yield_estimator.py', 'credit.py', 'messages/msg_to_child.py', 'task.py'),
 'says': 'A fixed number is fine when it does not take away a decision that an Episode which knows the '
         "situation should make, and every number here passes. The forecast's settings (LEDGER_MAX_SHARE, "
         'LEDGER_RECENCY_RATE, RUN_ALONE_ACTIONS, UNAVAILABLE_HOURS) inform the forecast while the model '
         'still chooses (see the lesson on the stop). The 12 above which only a full candidate set is '
         "priced, and 1e-12 for ties, are guards inside the bound. COMMISSION_PROGRAMS = ('blastp',) because "
         'the A101 subscore scores only a blastp sheet and raises on any other program, which would end the '
         "run; the child itself takes every program. The forms repeat the tools' own limits: two or more "
         'candidates to align or cluster (one candidate cannot be differentiated), 2 to 20 sequences per '
         "candidate, MetaCATS's p-value 0.05. The grading constants (the sheet weights, MetaCATS's 70 "
         'residues and 7 sites, the PSSM scale and pseudocount weight 80, the cluster pseudo-count 4, the '
         '2.5 bits of a conserved site, the 5 positions that join sites into a stretch) sit inside scoring '
         "code. The bvbrc_blast child names hits in batches of 100, the data service's request size, and "
         'stops once a batch admits no new candidate and moves no score by more than 0.01: automatic code of '
         'its extract step. task.py holds no number.',
 'leads_to': [('episodes/lessons/gene_annotation/sequence_homology_evidence/stop_when_no_step_is_worth_its_seconds.py',
               'What each setting of the forecast trades: a higher exchange rate, ledger share or recency '
               'rate, the alignments forecast from this run alone, and the hours a failed service is priced '
               'out.'),
              ('grading/lessons/differential_credit/sheet_weight/one_scale_for_every_kind_of_test.py',
               'How the sheet weights are derived from real runs, and why they are to be derived again as '
               'runs accumulate.'),
              ('grading/lessons/differential_credit/differential_credit/re_analyses_of_held_data_earn_only_what_they_add.py',
               'What the cluster pseudo-count of 4 and the 70 residues and 7 sites of a site report each '
               'trade, inside the rules for re-analyses of held data.'),
              ('episodes/lessons/answer_question/find/whose_decision_a_fixed_number_takes.py',
               'The rule each number here is checked by: the five kinds of number that stay fixed, and to '
               'whom a number goes when it would settle a decision.')]}
