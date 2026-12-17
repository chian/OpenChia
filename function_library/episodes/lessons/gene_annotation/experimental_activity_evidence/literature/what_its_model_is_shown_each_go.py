LESSON = {'topic': "What the deciding model is shown each go: every earlier round's aim and outcome, its own "
          "readings, its stop rule's table and the time spent",
 'use_when': 'deciding what a model that chooses whether to send another round should see, so that it can '
             "aim the next round by what the earlier ones brought, without being shown the children's "
             'working',
 'files': ('task.py', 'messages/internal_summary.py'),
 'says': 'Each go the model is shown the goal; the scope; the assignment; a plan holding the objective, the '
         'claim, the commissioned task, a record named progress_definition and the planning question (the '
         'goal itself); the same record again as credit_binding, which names the commissioned credit unit '
         'and calls the unit one verified source for the original question (credit.py does not read it: the '
         'credit is the evidence gain on the sheet); its last outcome; the references of the records it '
         'holds; every earlier round as its objective, credit, per-claim scores and row features; the one '
         'child it may send and the one tool, with their forms; the time measured since it started; and its '
         "stop rule's table: the credit at the start and now, the gain of every go, the forecast of the next "
         'gain, the threshold it is compared with and whether a stop is requested. Its own readings are '
         'shown as the first eight, with their total; a later reading reaches it only as its last outcome, '
         "on the go right after it. It is shown no child's working, no paper and no extracted text: what the "
         'rounds found reaches it as the scores and features the sheet gives. The table is its accumulation '
         "stop rule's, not a forecast for each kind of step: such a forecast comes with a forecast stop "
         'rule, and it helps a decider whose choice commits a large amount of time or resources that it must '
         'decide to deploy or save.',
 'leads_to': (('episodes/lessons/gene_annotation/showing_the_decider_the_forecast_when_its_choice_commits_much.py',
               'When a decider should be shown a forecast for each offered step instead of only the stop '
               "rule's table, and how that is worded so that it decides nothing."),
              ('episodes/lessons/gene_annotation/the_deciders_view_dense_by_what_the_choice_turns_on.py',
               "How to build a deciding model's view in other Episodes: which lines are shown in full, which "
               'as counts, and why the view is never cut at a length.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/shortest_window_stop_where_a_go_is_a_whole_strategy.py',
               'The stop rule whose table the model is shown each go, and how that rule reads the gains to '
               'decide when the Episode ends.'))}
