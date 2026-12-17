LESSON = {'topic': 'Each go it either writes one query, kept as a record of its own, or hands its one child a query '
          'it wrote and has not handed out',
 'use_when': 'an Episode plans the searches and a child runs them: it writes the next query from what the '
             'earlier searches brought back, revises its terms, and never searches, fetches or reads a '
             'source itself',
 'files': ('task.py', 'goal.py', 'messages/internal_summary.py', 'episode.py'),
 'says': 'Each go its model answers with one of two things, from a schema code builds for that go. '
         "write_search: the model writes one query in the literature provider's query syntax; code keeps it "
         'as a record of this Episode (a source record whose request artifact holds the query) and nothing '
         'is searched. Or the search child, with the reference of one query it wrote and has not handed out: '
         'the child is in the schema only while such a query remains, and its one argument is an enum of '
         'those references. An answer that does not parse, does not fit, or names a record the Episode does '
         'not hold is put back to the same model, shown what is invalid, until it fits; this judges the '
         'form, never the choice. A query handed out is done and never offered again. Each level of the '
         'chain has one role, and this one passes searches, never papers: it decides what to search for, and '
         'the search, the reading and the grading happen in the Episodes below. It commits no reasoning and '
         'earns nothing by writing. No choice ends it; only its stop rule does. Each go the model is shown '
         'the claim (its predicate, and its subjects and partner by label), its assignment, the objective '
         'its parent wrote, the planning question (which query next, from what the earlier searches actually '
         'returned, keeping the original objective), the credit definition, its written queries with their '
         'text (the first page of them, with the total), the references of the queries not yet handed out '
         'and of those handed out, what each child returned (the objective it was given, its credit, the '
         "claim's scores and the sheet-row features), its last outcome, the records it holds, the time used "
         "and the stop rule's yield table. Its instructions ask it to revise the terms of the next query "
         'from those returns and from the queries already handed out.',
 'leads_to': (('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/from_a_paper_to_a_score_one_sheet_filled_where_the_evidence_is_whole.py',
               "the whole chain this Episode is one step of, from a written query to the claim's score, and "
               'why grading sits at the page and only numbers and references come back up'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/one_pick_a_go_and_everything_else_by_code.py',
               'the child that runs each query handed out, whose model only picks which result to examine '
               'next: the design for a list an Episode is handed rather than one it writes'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/a_list_it_fills_itself_keeps_repeats_out_and_stops_nothing.py',
               'how the list of written queries not yet handed out keeps a query from going out twice, and '
               'why an empty one ends nothing'),
              ('episodes/lessons/gene_annotation/feature_calling/the_offer_is_the_only_lever_on_a_choice.py',
               'the general rule its schema follows: a form built each go only of steps that can run, a '
               'misshapen answer repaired and never judged, and no step that ends the Episode'),
              ('episodes/lessons/gene_annotation/nest_a_narrower_loop_or_set_kinds_of_work_side_by_side.py',
               'why this Episode is nested as one level of a chain, each level holding one decision at its '
               'own grain, and when kinds of work are set side by side as sisters instead'))}
