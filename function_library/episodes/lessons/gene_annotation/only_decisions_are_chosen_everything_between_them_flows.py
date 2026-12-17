LESSON = {'topic': 'Only decisions are chosen; everything between one decision and the next flows by code. The '
          'thoughts that mean you have lost the flow ("nothing calls this", "unused", "the parent ignores '
          'it", "these two are inconsistent", "the model should call it", "it is missing") and the question '
          'that replaces each',
 'use_when': 'you are about to remove, correct, unify or add something because a part looks unused, '
             'uncalled, unread, ignored, inconsistent, missing or not wired; you want to make a step a tool '
             'the model calls or a choice it makes; you are reading an Episode tree and asking who calls a '
             'function or who reads a field',
 'files': ('goal.py',
           'task.py',
           'credit.py',
           'yield_estimator.py',
           'messages/msg_to_child.py',
           'messages/final_to_parent.py',
           'messages/read_from_child.py',
           'messages/internal_summary.py'),
 'says': 'An Episode has few decisions: which child to send and on what, which candidate leads, whether one '
         'more go is worth making. Those are chosen. Nothing else is. A decision sets work in motion, and '
         'what follows until the next decision is not chosen and is not called by anyone: results arrive, '
         'code grades them on the go that brings them, records are kept, sheets and scores update, credit '
         'moves, and the summary the next decision reads is built again. It is all one flow from a decision '
         'to the next.\n'
         'So design from the decisions. Name each one and what it turns on. Then build the flow that carries '
         'the consequences of the last decision to the next one, in the form the next one needs. And judge '
         'any part by following the flow forward from a decision: a part belongs when it lies on that path. '
         'Looking backward from a part for something that calls it or reads it tells you nothing, because '
         'most of a flow is reached as a consequence, not by a call.\n'
         'The thoughts below mean you have stopped following the flow. Each has a question that puts you '
         'back on it.\n'
         '- "Nothing calls this, so it is unused." Ask: which decision came before it and which comes after? '
         'Follow forward from the earlier one. Here, when the root sends the experimental activity head on a '
         "claim, a paper is fetched, read in parts, each experiment's form is filled and graded by code, and "
         'saving a grading registers its sheet and refreshes every sheet that rests on it, loading each '
         "sheet's store by its name at that moment. No decision asks for any of that and no list of tools "
         'names it. It comes with calling for the paper.\n'
         '- "The child sends this up and the parent ignores it; something is missing." Ask: which decision '
         'would turn on it? A child sums up what it gathered; a parent takes what its own decision turns on. '
         'The sequence homology head counts the hits whose names say only that nothing is known; the root, '
         'deciding which annotation is right, leaves those counts out.\n'
         '- "These two do the same job differently; one of them is wrong." Ask: what differs in what each is '
         'for: the decision it serves, what its source can give, what there is to judge it against, what a '
         'mistake costs?\n'
         '- "The model should call this", or "add a choice for it". Ask: does it need a judgment of the '
         'situation? If it does not, it flows: code does it on the go that brings the result. Grading, '
         'handing in, a calculation, an update of a sheet are never choices.\n'
         '- "There is a model inside it, or many steps, so it is an Episode of its own." Ask: is there value '
         'in iterating on it under our control? If not it is a tool, called as one step of a go, however '
         'much is inside.\n'
         '- "The child should ask its parent." It does not. What it would need goes up in its one report and '
         'the parent decides what to send next.\n'
         '- "The comment says so." Ask what the code does. A comment or docstring records what someone '
         'believed when they wrote it.\n'
         '- "I will fix it." Open the file first. One look costs seconds; a fix made on a wrong reading '
         'costs the fix and its undoing.\n'
         'Two things are real faults in a flow, and only these: a decision that lacks something it turns on, '
         'and a decision shown what does not bear on it or misleads it. When a run chooses badly or stops '
         'early, look for one of those two at the decision that went wrong, then follow the flow backward '
         'from that decision to where the thing it needed was lost.',
 'seen_in': (('episodes/gene_annotation/task.py',
              "the root's decision: one commission of one head on one item each go; everything after it "
              'until the next go is code'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/task.py',
              'the page: its model only chooses which part a reading child takes next; grading what came '
              "back is code's, on the next go, before any model is asked"),
             ('literature/literature_leaf_extraction.py',
              'keep_leaf_record: a filled form is checked against the text and kept by code'),
             ('literature/literature_populated_grader.py',
              'GRADERS and JUDGES: the grader and the judge of each kind of experiment are looked up by code '
              "from the record's kind; nobody chooses to grade"),
             ('literature/experimental_activity_evidence_literature_sheet_updates.py',
              'publication and _adapter: saving a sheet registers it and refreshes what rests on it, loading '
              'each store by its name; no decision calls this and no import line names the stores'),
             ('literature/literature_row.py',
              'merge_row: the results of one kind become one row by code as they arrive'),
             ('episodes/gene_annotation/messages/read_from_child.py',
              "the root takes from a head's return what its sheet and its choice use"),
             ('episodes/gene_annotation/messages/internal_summary.py',
              'the summary the next decision reads is built again by code from what is held'),
             ('episodes/gene_annotation/credit.py',
              'credit is worked out by code from the summary after every go')),
 'leads_to': (('episodes/lessons/gene_annotation/build_each_part_for_the_decision_it_serves.py',
               'how to build each part right from the start, step by step'),
              ('episodes/lessons/gene_annotation/what_passes_up_starts_at_the_parents_decision.py',
               '"the parent ignores it": a piece of information has its worth only in the decision that '
               'reads it'),
              ('episodes/lessons/gene_annotation/two_built_things_that_differ_differ_in_what_they_are_for.py',
               '"one of them is wrong": the questions that find what differs between two built things'),
              ('episodes/lessons/gene_annotation/graded_or_handed_in_by_code_where_the_result_arrives.py',
               '"the model should call this": what must happen for credit is done by code where the result '
               'arrives'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/a_tool_called_in_the_go_or_put_in_a_child_for_its_iterating.py',
               '"it is an Episode of its own": the line between a tool and an Episode is iteration under our '
               'control'),
              ('episodes/lessons/answer_question/three_messages_and_nothing_else.py',
               '"the child should ask its parent": three messages and nothing else'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/from_a_paper_to_a_score_one_sheet_filled_where_the_evidence_is_whole.py',
               '"nothing calls this": the flow followed forward once in full, from a paper called for to a '
               "claim's score"),
              ('episodes/lessons/gene_annotation/choosing_one_commission_each_go.py',
               'the one thing that is chosen: a parent that only decides, and what its choice each go looks '
               'like'))}
