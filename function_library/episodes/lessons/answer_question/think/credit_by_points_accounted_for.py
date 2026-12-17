LESSON = {'topic': 'Credit for how fully an answer accounts for its points, with a finite target',
 'use_when': 'a planning Episode is done when every point is either written with its evidence or has '
             'evidence asked for it',
 'files': ('credit.py', 'yield_estimator.py'),
 'says': 'Credit is how fully the best answer so far accounts for the points, from 0 to 1: each point left '
         'unaccounted halves it. A point that has a finding showing some of it is accounted for when the '
         'answer writes it in a section citing one of those findings; a point that has none, when the answer '
         'asks for evidence for it by a goal not asked before or not yet looked for. A point given before '
         'that the answer neither keeps nor drops saying why is unaccounted, so no point is lost without a '
         'word. A goal asked again word for word accounts for nothing more. Since the most is known, the '
         "stop rule is the library's finite_target with target 1.0, and a run usually ends after a go or a "
         'few.',
 'leads_to': (('yield_estimators/lessons/stop_rules/finite_target/choosing_among_the_three_ready_rules.py',
               'why finite_target with target 1.0 is the rule for a credit that runs toward every point '
               'accounted for, and what bounded_quality or open_search would do with the same credit '
               'instead'),
              ('yield_estimators/lessons/completion/predicted_gain_upper_bound/stopping_toward_a_declared_most.py',
               'how that rule stops: on the go whose answer accounts for every point, or sooner once even '
               'the upper bound of what one more go may add is at or below the cost of going on, which is '
               'how a run whose answers keep leaving points unaccounted still ends'),
              ('episodes/lessons/answer_question/progress_is_the_best_where_answers_replace_the_sum_where_work_adds.py',
               'why the credit follows the best answer so far, so a later answer that accounts for fewer '
               "points neither earns nor takes away, and how this replacing case sits beside find's credit "
               "that adds and the parent's task score"),
              ('episodes/lessons/answer_question/two_children_chosen_each_go.py',
               "where the goals this credit pays for go and how they come back: the parent's model sends "
               'find out with them, and sends this Episode every goal with how finding it came out, which is '
               'what makes a goal one not looked for yet'),
              ('yield_estimators/lessons/stop_rules/credit_past_most/the_declared_most_read_and_tested_before_a_run.py',
               "how the target 1.0 is read off this credit's own formula, and how a test of the folder's "
               'scripted goes finds before any run a credit.py that could give more than that target, where '
               'a real run would fail at that go'),
              ('episodes/lessons/gene_annotation/rivals_kept_and_the_two_leaders_told_apart.py',
               'the credit for the other circumstance, where the possible answers compete for one place '
               'instead of all belonging in the answer together: every candidate kept as a rival and each '
               'test paid by how far it moves the two leaders apart'))}
