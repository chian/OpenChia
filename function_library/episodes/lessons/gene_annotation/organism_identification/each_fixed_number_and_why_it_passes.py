LESSON = {'topic': "The fixed numbers of an Episode whose choices are all the model's: stop settings, scoring "
          'weights, ids of the taxonomy, tie-breaks and form limits, and why none takes a decision away',
 'use_when': "checking whether a number written into an Episode's files takes a decision away from the "
             'model, or is a setting, a weight inside scoring code, a fact or a form limit',
 'files': ('task.py',
           'credit.py',
           'yield_estimator.py',
           'messages/final_to_parent.py',
           'messages/internal_summary.py'),
 'says': 'No number in this Episode takes away a decision the model, knowing the situation, should make: '
         "which run to make and which to set aside is the model's alone. A fixed number is fine when it does "
         "not take away such a decision. task.py's one number, minItems 1 in set_aside, is a form limit. The "
         'stop settings (yield_estimator.py) are tuned settings of when the Episode ends, which is the stop '
         "rule's alone; what each trades is in the lesson on the stop rule. The sheet weights, one over each "
         "sheet's typical strong value (kraken2:viral 0.988, kraken2:standard_8gb 0.068, genomad:1.9 0.9707, "
         'the VITAP database 0.694, search_hits 1.0), are weights inside scoring code that put a strong '
         'result of each tool at about 1; the four tool values are derived from stored runs, and search_hits '
         '1.0 is a starting value to be derived from real runs. The half a waiting finer claim earns is a '
         'rule of the scoring. SUM_ROUNDING 1e-9 lets a max potential allow for floating point sums a little '
         'above 1. 10239 (Viruses) and 131567 (cellular organisms) are NCBI taxonomy ids, and which top taxa '
         'each database covers is a fact of the database. The rank codes of the return are the form of '
         "Kraken 2's rank field. Picks by position read a fact of a record's shape (a run's query is its "
         "source's first operand; the last outcome is the latest go), and the tie-breaks (the first run by "
         'key on equal max potential; the finer, then the lower id, among candidates of equal score) only '
         'make an equal measure come out the same every time.',
 'leads_to': (('episodes/lessons/gene_annotation/organism_identification/forecast_stop_priced_by_time_with_a_soft_prior.py',
               'what each stop setting trades: why the exchange rate is 0.0005 and not 0.002, and what the '
               'prior row, the ledger share and the recency rate do'),
              ('grading/lessons/differential_credit/sheet_weight/one_scale_for_every_kind_of_test.py',
               "how a sheet weight is derived from a tool's typical strong value, how each reader puts a run "
               'on a scale of at most 1, and why a sheet with no stated weight is refused'),
              ('episodes/lessons/answer_question/find/whose_decision_a_fixed_number_takes.py',
               'the test behind every verdict here, with the kinds of number that stay fixed and where a '
               'number that would settle a decision goes instead'))}
