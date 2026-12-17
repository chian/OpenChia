LESSON = {'topic': 'Every fixed number and fixed set the Episode uses, and why none takes away a decision the Episode '
          'should make',
 'use_when': 'checking which numbers in an Episode that follows one remote job are settings, tool limits or '
             'tolerances, and which would be a decision taken from the model',
 'files': ('task.py',
           'credit.py',
           'yield_estimator.py',
           'messages/read_from_parent.py',
           'messages/final_to_parent.py'),
 'says': 'A fixed number passes when it does not take away a decision that an Episode which knows the '
         "situation should make. The credit units are the parent's, given in the commission (all 1.0 there), "
         'and must be positive and finite. cost 0.5 of the smallest unit and uncertainty_alpha 0.05 are '
         "settings of the stop, tuned for the case (what each trades is in the stop's lesson). An estimate "
         'may name 1 to 604,800 seconds (a week) and a wait at most 1,800 seconds: ranges of a form, inside '
         'which the model chooses; a longer job is followed by further status requests, or returned parked '
         'to the parent, and neither range is a deadline. The fewest seconds of a wait shown to the model is '
         "the service's own spacing between requests plus one second of clock margin, rounded up: the "
         "service's limit, not a choice. 120 seconds is the first estimate of a kind with no measured job, a "
         "place to start that the first measurement replaces. The duration curve's declared 10 seconds and "
         'power 1 of the length are its starting form, refitted once enough lengths are measured. The trend '
         'and the curve read at most the latest 500 rows of a kind from the ledger, a bound on how much '
         'history is read, on which no decision of the Episode turns. Where the return takes the last graded '
         'sheet, the last naming counts and the last claim count, it takes the only one: once a result is '
         'extracted no action is offered, so a commission holds at most one completed extract. Naming hits '
         'in batches of 100 is the size of one request to the data service and the step at which the naming '
         'asks whether it has settled, and 0.01 is the tolerance by which a batch is said to move no '
         "candidate's score: a tolerance inside the naming, on which no decision of the Episode turns. The "
         'fixed sets are what the Episode can run: the programs that take nucleotide letters, the databases '
         'of its two genome sets, the failure vocabulary, and the one field a fix may name, the resource, '
         "since the program and the database are the parent's choice.",
 'leads_to': (('episodes/lessons/answer_question/find/whose_decision_a_fixed_number_takes.py',
               'the test applied here worked out in full: the kinds of number that may stay fixed, and who '
               'is given a number that would decide'),
              ('episodes/lessons/gene_annotation/feature_calling/feature_calling_bvbrc_blast/stop_at_the_target_or_when_goes_stop_paying.py',
               'what the cost of half a unit and uncertainty_alpha each trade, which this lesson leaves to '
               'the stop'))}
