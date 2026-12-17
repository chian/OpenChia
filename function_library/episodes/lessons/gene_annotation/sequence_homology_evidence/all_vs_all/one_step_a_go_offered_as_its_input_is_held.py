LESSON = {'topic': 'Each go one step of a short chain, offered only once the product it needs is held, as a JSON '
          'answer of controlled values; hold is always a valid answer',
 'use_when': 'an Episode runs a few heavy tool steps in a chain, each needing the product of the one before, '
             'and one of them must be iterated with judgment, so the steps should come onto the table as '
             'their inputs exist rather than in an order written as a rule',
 'files': ('task.py', 'goal.py', 'episode.py'),
 'says': 'Each go the model answers with exactly one step as JSON, and code runs that step as one unit '
         "through one library function; the model writes no command. The answer's schema is built again each "
         'go from what the Episode holds: prepare_database is always offered, all_vs_all_blast once a '
         'database product is held, cluster once a matrix product is held, commit_clustering once a '
         'clustering is held, and hold always, so the model can always give a valid answer and is never left '
         'without one. Every field is a controlled value: a bound local resource, the reference of a held '
         'product, an inflation and a contrast from fixed sets, a hold reason from two words. Offering a '
         'step only once its input is held is what orders the chain; no rule states the order. Nothing else '
         'judges the choice: an answer that does not fit the schema goes back to the model for the same '
         'command in a valid form, a fix of the form and never of the choice; a step whose product is '
         'already held stays on offer and earns nothing; no step says the Episode is done. The schema is the '
         'whole check here, and the check functions the tool library carries for these steps are not called. '
         'This is one Episode, and not a tool of its parent, because one step must be iterated: finding the '
         'clustering that best tells the candidates apart takes tries, and only a loop that needs controlled '
         'iterations is an Episode. Preparing the database and clustering are its tools, so the whole '
         'all-against-all is one child. Its model is shown the commission, the planned set, what each credit '
         'unit is and the credit now, the held products, the facts of the matrix and of each try, the failed '
         'steps, its earlier units and the yield table, and no forecast per step: its steps are short local '
         'runs, and a forecast per step helps a decider whose choice commits a large amount of time or '
         'resources that it must decide to deploy or save.',
 'leads_to': (('episodes/lessons/gene_annotation/never_a_rule_that_refuses_forces_or_forbids_a_choice.py',
               'why offering a step once its input is held is no rule that forces an order, and what is '
               'built in place of a rule that refuses, forces or forbids a choice'),
              ('model_exchange/lessons/validity_fix/valid_answer/a_validity_fix_is_not_a_gate.py',
               'how an answer that does not fit the schema is asked again for the same command in a valid '
               'form, and where that fix ends and a judgement of the choice would begin'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/a_tool_called_in_the_go_or_put_in_a_child_for_its_iterating.py',
               'the full test of when work is a tool called in a go and when it needs a child Episode of its '
               'own, with this Episode as the case of a tuning'),
              ('episodes/lessons/gene_annotation/showing_the_decider_the_forecast_when_its_choice_commits_much.py',
               "the other circumstance: where a choice commits much time or resources, each offered step's "
               'forecast is shown to the decider as facts that decide nothing'),
              ('episodes/lessons/gene_annotation/feature_calling/the_offer_is_the_only_lever_on_a_choice.py',
               'the whole path of how choices are offered across the tree: a form of only what can run, '
               'every answer run as given, a repeat kept on offer at a most possible gain of 0, and the same '
               'offer priced for the stop rule'))}
