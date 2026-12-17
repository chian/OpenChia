LESSON = {'topic': 'The credit is three units the parent sets, each earned once on the go its product is first held: '
          'the database, the matrix and the committed clustering',
 'use_when': "an Episode's work is a short fixed list of products, and its credit should count each product "
             'once when it is first held, read from what is held rather than from what a tool reported',
 'files': ('credit.py', 'messages/read_from_parent.py'),
 'says': 'credit = handoff_unit if a database product is held + information_unit if a matrix product is held '
         '+ graded_unit if a clustering has been committed. The three units are positive numbers the parent '
         'puts in the commission, so the parent sets their scale, and the target is their sum. The credit is '
         'read from the records the Episode holds (its table of data products, and the commits among its '
         'units), never from what a tool said. Each unit is earned once, on the go its product is first '
         'held: a repeat, a failed step, a try and a hold add 0, and a later commit adds nothing more. A '
         'held product is never taken away, so the credit never falls; it rises in at most three steps and '
         'never passes the target. It depends only on which kinds of product are held, never on what they '
         'show: a clustering that separates the candidates and one that does not earn the same graded_unit. '
         'max_potential gives, for each offered step, the most the credit can rise if that step is next: its '
         'unit while its product is not held (for a commit, while none is committed and a clustering is '
         'held, or, with arguments, when the named clustering is held), otherwise 0; a try and a hold 0. '
         'Under this stop rule the max potential is journaled beside the real rise, a record that no go rose '
         'past its bound, and it changes nothing the model is shown and nothing about the stop. An action '
         'type it does not know raises.',
 'leads_to': (('episodes/lessons/gene_annotation/sequence_homology_evidence/all_vs_all/stop_when_the_list_is_done_or_stops_paying.py',
               'the stop that reads this credit: its target is the sum of the three units and its cost a '
               'setting times the smallest unit'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/all_vs_all/a_checklist_credit_below_a_progress_credit_above.py',
               "why the credit counts products and never what the clustering shows: the parent's own credit "
               'measures that, and the two are kept apart'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/all_vs_all/tries_earn_nothing_and_one_commit_is_graded.py',
               'why a try earns nothing and only a committed clustering earns the graded unit, and how a '
               'design built anew grades every try by code'),
              ('records/lessons/data_products/record_product/a_made_thing_is_one_typed_row_with_its_provenance_passed_and_asked_for_by_reference.py',
               'how the database, the matrix and the clustering are kept as typed product rows that the '
               'credit reads back by kind, and how each step requires the kind the step before kept'),
              ('records/lessons/data_products/find_reusable/a_held_product_of_the_same_kind_inputs_and_settings_is_found_before_a_job_makes_it_again.py',
               'the other way to keep a repeat from earning, where several things of one kind are made with '
               'other inputs or settings: a key of kind, inputs and settings looked up before a job makes '
               'the thing again'))}
