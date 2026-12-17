LESSON = {'topic': "A result is graded, its candidates' names joined and claims made by code in the same go that "
          'produced it, so credit tracks progress with no step anyone chooses',
 'use_when': 'work must be graded, kept or written up before it can earn credit, and the run should count it '
             'at once rather than wait for a model to choose to assess or hand it in',
 'files': ('task.py', 'credit.py'),
 'says': 'What must be graded or written up to earn credit happens automatically, in the go that produced '
         'the result: no go assesses, commits or hands in anything. A tool runs, fetches and grades in one '
         'unit; a child grades its job in its own extract unit. The same unit then settles the annotations: '
         "one model call sorts any unsorted candidate names into joinings, and each target's two leading "
         'annotations get their claims, so claims are made here and passed up. The credit reads the held '
         'sheets directly and rises in that go. A model may be asked inside such a step, but whether the '
         'step runs is asked of no one. A failed run returns its failure, and nothing is settled.',
 'leads_to': (('episodes/lessons/gene_annotation/graded_or_handed_in_by_code_where_the_result_arrives.py',
               'The whole path this is one case of: where a result arrives, where code grades it, and when '
               'grading waits for the next go because it needs what several returns hold together.'),
              ('tools/lessons/annotation_settling/settle_annotations/settling_after_a_unit_changed_the_candidates.py',
               'The settling step itself: when the one model call that sorts the names runs, and why claims '
               'are made only for the two leading annotations that have none yet.'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/joining_names_counts_by_its_best_reading.py',
               'What the joinings made here do to the credit: it is the highest reading over the joinings '
               'held, so joining honestly earns and flipping back earns nothing.'))}
