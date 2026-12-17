LESSON = {'topic': 'Credit in two kinds at once: small shares, each with a most, for groundwork that adds up, beside '
          'the best answer so far, which has no most',
 'use_when': 'several goes of groundwork must come before the first answer can be scored, and without credit '
             'for them those goes would look like goes that bring nothing',
 'files': ('credit.py',),
 'says': 'Pay the groundwork in small shares that run out, and pay the answer with no limit. Working out the '
         'purpose and making parts must come before the first whole can be scored, and exploring the sources '
         'pays only through the parts made after it. If only the answer earned, every one of those goes '
         'would count as a go that brought nothing, and the credit could not tell good groundwork from none. '
         'So the credit is a sum of two kinds. What adds up (aspects learned, parts made, changes to the '
         'criteria) earns shares of the form 1 - 0.5^x, each further piece adding less; saying the purpose, '
         'done once, earns a flat 0.05; together they are never more than 0.30. Each piece counts by what '
         'code finds it established and not by being made: an aspect by the sources whose words on it were '
         'found, a part by the sources for which it holds a fact no other part held, so more of the same '
         'earns nothing. What each new version replaces (the table handed in) earns by its best: 0.25 times '
         'the highest score, so a worse table adds nothing and takes nothing away. Nothing in the sum ever '
         'falls. Keep the shares small beside the answer. They are sized so that even the smallest plain '
         'answer (two papers, two columns, one fact a cell, every check shown) earns 1.0, over three times '
         'all of them together: groundwork is worth doing first and is never worth doing instead. The stop '
         'rule then ends a run that only goes on gathering. Shares this small steer the choices and hardly '
         'lengthen the run: at 0.25 for one more go, all of them buy about one. What carries the run to its '
         'first answer is what the stop rule expects before any go is seen, so set that for the goes the '
         'groundwork takes. The score of a table alone decides which table is handed in; no share enters it. '
         'Where the first answer can be scored within a go or two, the shares are not needed and the best '
         'answer alone is the credit. The sizes of the shares and the 0.25 are settings: they say how much '
         'groundwork weighs against an answer.',
 'shows': 'from function_library.episodes.choose_columns.credit import COLUMNS, LEARNING, REVISIONS, '
          'SUSSING, TASK_SCALE\n'
          '\n'
          'groundwork = SUSSING + LEARNING + REVISIONS + COLUMNS\n'
          'plain_table = 2 * 2 * 1.0  # two columns, two papers, one fact a cell, every check shown\n'
          'assert TASK_SCALE * plain_table > 3 * groundwork\n',
 'runs': 'python',
 'seen_in': (('episodes/choose_columns/credit.py',
              'learned, worked and revised are the kinds that add up, and shares sums them; handed is the '
              'best answer; credit is the whole sum'),
             ('episodes/choose_columns/messages/internal_summary.py',
              'what each share counts, worked out from what the goes brought: aspects_of, columns_held with '
              '_weighed, and _counted'),
             ('episodes/choose_columns/yield_estimator.py',
              'the expectation of 2.5 that lets the goes before the first answer pass')),
 'leads_to': (('episodes/lessons/answer_question/progress_is_the_best_where_answers_replace_the_sum_where_work_adds.py',
               'How to tell which kind of progress each piece of work is.'),
              ('episodes/lessons/choose_columns/a_stop_for_a_best_score_that_has_no_most.py',
               'The stop rule this credit needs, since it has no most.'),
              ('episodes/lessons/answer_question/credit_for_the_best_handed_in.py',
               'The plainer credit: the best answer alone, with no shares beside it.'))}
