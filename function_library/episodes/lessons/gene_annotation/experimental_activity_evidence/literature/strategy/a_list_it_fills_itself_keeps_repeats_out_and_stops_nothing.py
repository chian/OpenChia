LESSON = {'topic': 'An input list the Episode fills itself keeps repeats out, and an empty one stops nothing',
 'use_when': 'an Episode makes its own inputs and then spends them, and none may be spent twice; deciding '
             'whether an empty list of inputs should end an Episode or only mean that the next input is '
             'still to be made',
 'files': ('messages/internal_summary.py', 'task.py', 'yield_estimator.py'),
 'says': 'Its input list is the queries it has written and not yet handed out, worked out every go from its '
         'own record: the queries of its completed write_search goes, less those named in its child '
         "commissions. The list is what keeps repeats out: the child's schema names only queries on it, so "
         'each query is handed out once. Its stop rule is given no item count and is told none, so an empty '
         'list stops nothing: the child is simply not offered until the model writes another query, and the '
         'Episode stops only when its forecast goes flat. That fits a list the Episode fills itself, where '
         'an empty list means only that nothing new is written yet. Where the list comes from outside and '
         'running out of it is the end of the work, the stop rule is told how many items remain and stops at '
         'zero beside its flat-forecast rule; its child, the web search, does that with the hits of its one '
         'query. Papers already examined are kept out the same way one level down: this Episode hands each '
         "later child every paper examined so far, those it was given and those its own children's pages "
         'examined, and the child leaves them off its hits.',
 'leads_to': (('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/an_accumulation_stop_told_after_each_go_how_many_results_are_left.py',
               'the other circumstance one level down: a list that comes from outside, where the stop rule '
               'is told after each go how many results remain and stops at zero'),
              ('literature/lessons/literature_leaf_list_stop/ListBoundCompletionYieldController/a_completion_stop_with_one_more_condition_the_list_the_episode_keeps_is_empty.py',
               'the case of a list known when the Episode starts, where a subclass of the completion rule '
               'ends the Episode as soon as the list is empty'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/one_pick_a_go_and_everything_else_by_code.py',
               'how the child leaves off its list every paper already examined, so the papers this Episode '
               'hands down keep a paper from being opened twice'))}
