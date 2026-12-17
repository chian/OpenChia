LESSON = {'topic': 'Credit that counts each paper once at its best finding, with a stop for a quality that never '
          'reaches its most',
 'use_when': 'an Episode gathers evidence where the same source found again, or a longer copy of the same '
             'quote, must earn nothing',
 'files': ('credit.py', 'yield_estimator.py'),
 'says': 'Each paper counts once, at the best of its distinct new findings, by how much of the need the '
         "finding's quoted words show as the model judged it when it kept them; findings under the same "
         'address, or the same title, are one paper. With n the sum over papers, credit is 1 - 0.5^n, so '
         'each further paper that shows all of the need adds half of what is left. A finding is not new when '
         'the parent holds it already, and not distinct when its quoted words hold, or are held in, those of '
         'another. Findings are only ever added, so credit never falls. Because that credit has a most of 1 '
         "it never reaches, the stop rule is the library's bounded_quality with most 1.0, and its "
         'continuation cost of 0.02 says a go is worth making while it may still add that much: less than a '
         'fifth paper that shows the need adds, more than a sixth.',
 'leads_to': (('yield_estimators/lessons/stop_rules/bounded_quality/the_cost_of_going_on_and_how_to_set_it.py',
               "how the continuation cost of 0.02 is read off this credit's own steps, what a larger or "
               "smaller cost does to how long a run goes, and how another cost is tried on a run's record "
               'without a new run'),
              ('episodes/lessons/answer_question/think/credit_by_points_accounted_for.py',
               'the design for the other circumstance: a credit whose finish is known, every point of an '
               'answer accounted for, which binds finite_target with target 1.0 instead'),
              ('episodes/lessons/answer_question/progress_is_the_best_where_answers_replace_the_sum_where_work_adds.py',
               'the whole path this credit is one step of: why findings that add are summed here while the '
               "parent's reports, which replace each other, earn only the rise of the best"),
              ('episodes/lessons/answer_question/credit_for_the_best_handed_in.py',
               "how the parent's credit reads the same bears number again, counting a finding only when a "
               'section written for its point cites it and only once among findings with the same quoted '
               'words'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/the_same_evidence_is_paid_once_whatever_way_it_comes_back.py',
               'every way the same evidence can come back (the same step again, another test on the same '
               'data, the same child sent again, names that may be one) and how each is paid once, of which '
               'counting a paper once at its best finding is the case of quoted words'))}
