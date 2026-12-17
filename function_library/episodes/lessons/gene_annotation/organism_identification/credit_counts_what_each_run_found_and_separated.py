LESSON = {'topic': 'A progress credit that pays each run for the possibilities it found and for how far it moved the '
          "two leading rivals apart, kept apart from the candidates' scores",
 'use_when': "several runs each add information that stays (no run's result replaces another's), the answer "
             'is the leading candidate of a sheet, and credit should grow with every run that finds or '
             'separates something, never fall, and pay nothing for a repeat',
 'files': ('credit.py', 'goal.py'),
 'says': 'The credit is progress toward the answer, not the answer: the leading candidate and its score are '
         'the answer, and the credit is what the runs found and separated. Each run is one test (one sheet '
         'of one tool and database on one sequence). It earns an entry for each taxon it is the first to '
         'call: a new possibility earns its score, a finer candidate under a listed one what it adds over '
         'its deepest listed ancestor, a vaguer one nothing. It also earns, when two rivals its database can '
         'measure were already listed, the absolute difference between how far it moved the leader and the '
         "leader's leading rival. Every part is 0 or more and the same sheet is one test however often it is "
         'held, so the credit never falls and a repeat earns nothing. It has no maximum, and since a '
         'differential is paid only after two rivals are listed, the same runs in another order can earn a '
         'different credit. This answers runs from a fixed list whose results all stay and add up (a vaguer '
         "call is support, not a worse answer), with a stop rule that forecasts each run's gain from its max "
         'potential. Where a later result replaces an earlier one, as a report handed in again replaces the '
         'last (the answer_question example), the credit should scale with the best task score instead, so '
         'that a worse try adds nothing.',
 'leads_to': (('grading/lessons/differential_credit/differential_credit/credit_for_new_candidates_and_the_separation_of_the_two_leaders.py',
               'the credit function behind this one and the same design built for flat names and for located '
               'feature calls, with what keeps a repeat from earning in each and what the function hands '
               'back'),
              ('episodes/lessons/gene_annotation/organism_identification/nested_candidates_add_up_on_one_lineage.py',
               "who the leader's rival is over taxa, which decides what the differential pays: the best "
               "candidate off the leader's lineage that the run's database covers"),
              ('grading/lessons/differential_credit/test_max_potential/the_most_one_more_test_can_add_from_where_the_candidates_stand.py',
               "the most one more run can add to this credit (its sheet's weight, the claim support still "
               'owed, and one differential only while two covered rivals are listed), which the forecast '
               'stop needs because the credit has no maximum'),
              ('episodes/lessons/answer_question/progress_is_the_best_where_answers_replace_the_sum_where_work_adds.py',
               'the other circumstance, where a new result replaces the one held and credit is the best task '
               'score so far, and how to tell the two cases apart result by result'))}
