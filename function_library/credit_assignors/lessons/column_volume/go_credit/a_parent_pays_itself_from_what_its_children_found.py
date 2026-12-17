LESSON = {'topic': "A parent's volume credit from what its children found: the results by column, never the "
          "children's own credit",
 'use_when': 'an Episode whose children search for results of several kinds is paid for what they bring '
             'back, and the same result may come back from more than one child',
 'files': ('credit.py', 'messages/final_to_parent.py', 'messages/read_from_child.py'),
 'says': 'go_credit pays from accepted results, never from another credit, and that is how it serves a '
         'parent. A child hands up its distinct accepted results by column, each once, and not its own '
         'volume credit; the parent puts them into its own columns and works out the gain on its own '
         'expected totals, so a result new to one child can be one the parent already holds, and it earns '
         "the parent nothing again; a child's volume is never added up at the parent. With go_credit: "
         'accepted_before is what the parent held before the go, accepted_in_go is what its children brought '
         "back in that go, by column, and totals are the parent's own. A parent is handed the relevant "
         'output of its children, not the record of how they got there. The progress of each column that '
         "comes back (progress_before, progress_after, new_results) is there so the go's line can say what "
         "it found; it is not a second credit. The expected totals are someone else's to give: a finite list "
         'the task names.',
 'shows': 'from function_library.credit_assignors.column_volume import go_credit\n'
          '\n'
          'totals = {"code": 4, "data": 4}\n'
          'held = {"code": ["x"]}\n'
          'brought_back = {"code": ["x", "y"], "data": ["z"]}\n'
          'paid = go_credit(held, brought_back, totals)\n'
          'assert paid["new_results"] == {"code": ["y"], "data": ["z"]}\n'
          'assert go_credit(held, {"code": ["x"]}, totals)["credit"] == 0.0',
 'runs': 'python',
 'leads_to': (('credit_assignors/lessons/column_volume/go_credit/paying_a_go_for_progress_across_several_columns.py',
               'the arguments of go_credit, the errors it raises and what it returns, which this lesson '
               'takes as given'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/the_same_evidence_is_paid_once_whatever_way_it_comes_back.py',
               'every way the same evidence can come back (the same step again, another test on the same '
               'data, the same child sent again, names that may be one) and how each is paid once'),
              ('episodes/lessons/gene_annotation/what_passes_up_starts_at_the_parents_decision.py',
               "how to set what a child hands up from the parent's next decision, so the results by column "
               "arrive in the form the parent's code reads"),
              ('episodes/lessons/gene_annotation/reading_childrens_credits_that_measure_different_things.py',
               "the other design, where each child's credit measures a part no other child covers: the "
               'parent keeps one running credit from the returned credits, a standing one replacing and a '
               'rise added'))}
