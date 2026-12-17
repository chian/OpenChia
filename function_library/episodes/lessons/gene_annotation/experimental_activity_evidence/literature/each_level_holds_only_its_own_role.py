LESSON = {'topic': 'Each level of a chain holds only its own role: this one can neither search, obtain a paper, read '
          'one, nor commit an interpretation',
 'use_when': 'laying out a chain of Episodes that find, open, extract and grade sources, and deciding which '
             'tools each level is given so that every piece of evidence arrives by one path and no level '
             "does another level's work",
 'files': ('task.py', 'goal.py'),
 'says': 'The chain below it has fixed roles: the strategy writes queries and hands down one query at a '
         'time, never a paper; the search runs the query, measures each hit against the claim and picks one; '
         'code fetches that paper for a page; the page picks passages and tables for leaves; the leaves '
         'extract; code grades. No level above the search can obtain a paper, so this Episode is offered no '
         'search, fetch or read tool, and it hands the strategy an objective, never a search or a source. '
         'Every piece of evidence then reaches the sheet by the same path and is graded the same way. It '
         'also commits no interpretation of its own: a step is offered only when it has an exact job that '
         'gains credit or finds a way to gain it, and an open-ended reasoning step has none, since '
         "extraction is the leaves' task and grading is code's. Its goal and instructions tell the model the "
         'same: it runs no search, reads no paper and is assessed by no reasoning commit, and only the stop '
         'rule ends it. Its one tool reads records it already holds and earns nothing.',
 'leads_to': (('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/from_a_paper_to_a_score_one_sheet_filled_where_the_evidence_is_whole.py',
               'The whole chain step by step, with what each level hands down and up and why the one grading '
               'sits at the page, of which this lesson names only the roles.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/one_query_written_or_one_handed_out_each_go.py',
               'The level just below, which holds the role of writing queries: what its model chooses each '
               'go and how one query reaches the search by reference.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/one_child_sent_round_after_round.py',
               "What this Episode's model does choose once search, fetch and reading are kept from it: "
               'whether to send another round, and the objective of that round.'))}
