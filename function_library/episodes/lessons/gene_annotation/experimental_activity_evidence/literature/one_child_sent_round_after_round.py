LESSON = {'topic': 'A middle Episode whose one real choice each go is whether to send its one child on another round, '
          'with an objective written from what the earlier rounds brought',
 'use_when': 'an Episode sits between a parent that hands it one question and a chain below that does the '
             'searching, reading and grading; it has a single child it may send again and again, and each go '
             'must decide whether another costly round is worth sending and what that round should aim at',
 'files': ('task.py', 'messages/msg_to_child.py', 'episode.py', 'goal.py'),
 'says': 'Each go its model answers one selection from two: read a record it already holds (state_query), or '
         'send its one child, the search strategy Episode. The task offers both on every go '
         '(offered_actions), and the answer form is one choice among them: the tool with its arguments, or '
         "the child's slot with no arguments. The child's commission is not part of that answer. When the "
         "child is chosen, a second model call writes only the round's objective, shown the goal plan, its "
         "own readings, the credit_binding record, its last outcome and every earlier round's objective, "
         'credit, scores and features, so each round is aimed by what the rounds before it brought back; '
         'code builds the rest of the commission. An answer that does not fit its form is asked again of the '
         'same model, shown its answers and what is invalid in them; that fixes the form and never judges '
         'the choice. A read earns nothing and a round is the only way evidence arrives. No choice ends the '
         'Episode: the task always offers a go and only the stop rule stops it. A read that fails is '
         'returned as a failed outcome the model sees; a read outside its custody raises. Use this shape '
         'where the work below is long and the only decision at this level is whether to go again and with '
         'what aim.',
 'leads_to': (('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/what_its_model_is_shown_each_go.py',
               'Everything the model reads when it makes this choice, and how what the rounds found reaches '
               'it only as scores and features.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/each_round_starts_where_the_last_left_off.py',
               'How code builds the rest of the commission around the objective the model writes, so that '
               'each round continues the sheet the last one left.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/shortest_window_stop_where_a_go_is_a_whole_strategy.py',
               'The stop rule that alone ends this Episode, and why its window is the shortest when each go '
               'is a whole search strategy.'),
              ('episodes/lessons/gene_annotation/feature_calling/the_offer_is_the_only_lever_on_a_choice.py',
               "The general way an Episode's choices are offered, repaired when misshapen and priced for the "
               'stop, of which this choice between two steps is a small case.'))}
