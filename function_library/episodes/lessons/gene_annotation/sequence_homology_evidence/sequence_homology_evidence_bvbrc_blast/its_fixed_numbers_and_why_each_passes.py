LESSON = {'topic': "Every fixed number and pick by position this Episode's files use, what each is for, and why none "
          'takes a decision from the Episode',
 'use_when': "checking whether the fixed numbers of a job-carrying Episode are settings, guards, a service's "
             'own limits or the start of something learned, rather than decisions its model should make',
 'files': ('yield_estimator.py',
           'task.py',
           'credit.py',
           'messages/read_from_parent.py',
           'messages/final_to_parent.py'),
 'says': 'A fixed number is fine when it does not take away a decision that an Episode which knows the '
         "situation should make. The model's decisions here are the values of its one action (the estimate, "
         'the seconds still expected, what a fix changes) and, with an estimate held, whether to estimate '
         "again or launch; no number below decides any of them. The cost share settings['cost'] = 0.5 of the "
         "smallest unit and the band's uncertainty_alpha are tuned settings of the stop: a larger share "
         'hands a stalled or running job back sooner, a smaller one keeps asking longer. The three credit '
         "units are the parent's (1.0 each in this system); with the cost a share of the smallest, their "
         'scale cancels. ESTIMATE_RANGE, 1 to 604,800 seconds (one week), bounds an estimate and a revised '
         "remaining time in the form; the ledger's figure is held inside it, and it is no deadline on the "
         "job. The wait before a status request is the service's own spacing between contacts and between "
         "status requests of one job, read from the resource, plus a one-second clock margin: the service's "
         'limit, not a choice. The first figure of 120 seconds, given when no job of the kind was measured, '
         'is where learning starts; the ledger improves on it with the first measured job. The starting '
         'duration curve (10 seconds plus a scale times the query length) is a declared shape the measured '
         "jobs refit; reading at most 500 ledger rows per kind is a read size. The extract's naming asks the "
         'data service for 100 hits a request, spaced 10 seconds apart, and stops when a batch adds no new '
         "answer and moves no candidate's score by more than 0.01: a tolerance inside automatic code, the "
         'rule written out so the depth follows the data. The claims written at the settling are for the two '
         "leading annotations, inside the settling tool. Picks by position read a record's own structure: "
         'exactly one query per commission, the latest handoff as the job (a relaunch after a fix is a '
         'second handoff), the latest graded sheet, naming counts and revised remaining time as the facts '
         'handed up, the first auxiliary artifact of a source as its grading, and the first graded record of '
         "the extract (the source over the report) as what the hits' taxon claims are kept from. None "
         'forces, forbids or caps a choice, and none ends the Episode except through its stop rule.',
 'leads_to': (('episodes/lessons/answer_question/find/whose_decision_a_fixed_number_takes.py',
               'the test behind every verdict here, the kinds of number that may stay fixed, and what to do '
               'with a number whose right value turns on what the run meets'),
              ('yield_estimators/lessons/stop_rules/bounded_quality/the_cost_of_going_on_and_how_to_set_it.py',
               'how the cost share and uncertainty_alpha are set or tuned, and what moving each does to how '
               'long a run goes'))}
