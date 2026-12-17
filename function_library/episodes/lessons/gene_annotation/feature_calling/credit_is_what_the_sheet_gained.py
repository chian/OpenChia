LESSON = {'topic': 'Credit as the sum of what each graded test added to a sheet of candidates: new candidates, more '
          'support, partial evidence and the separation of the two leaders',
 'use_when': 'the result is many candidates found in one input and the credit should follow continual '
             'progress over all of them (each new candidate, firmer support, evidence that waits for a '
             'candidate, rivals told apart), not the score of one best answer',
 'files': ('credit.py',),
 'says': 'The credit is the sum of what each graded test added to the sheet of feature calls '
         '(feature_candidates.feature_table), with no maximum. In the order the tests came, a test earns '
         "S/(S+1) for each slot it is first to call (S the slot's support: family weight times the test's "
         'bits, summed over tests); the rise of S/(S+1) at each listed slot it supports further; for a claim '
         'in no listed slot, the rise of S/(S+1) over the claims of its type and reading there, taken off '
         'the entry of the slot that later counts it; and one differential, the absolute difference of the '
         'moves of the two leading rival slots it can measure. The slots and where claims sit follow from '
         'all records whatever their order, so the scoring does not depend on order. A repeated test earns '
         'nothing; S/(S+1) makes similar support of one call add less each time and never nothing. A waiting '
         'claim earns, or there would be no reason to find it. The differential encourages applying a test '
         'clearly and choosing tests that tell results apart. The credit is not a best-so-far: when a later '
         'call joins two slots, it steps down once. Records passed back are held too, so a second commission '
         'starts where the first stood.',
 'leads_to': (('grading/lessons/differential_credit/differential_credit/credit_for_new_candidates_and_the_separation_of_the_two_leaders.py',
               'The credit function this sum is, set beside its versions for names and for taxa, with why a '
               'test is paid for one leading pair and never for every pair.'),
              ('grading/lessons/feature_candidates/same_slot/one_candidate_nested_or_rivals_from_located_statements.py',
               'The yes-or-no rules that decide when two calls are one slot, a whole and its part, or '
               'rivals, and why the slots are settled from all records whatever their order.'),
              ('episodes/lessons/gene_annotation/feature_calling/partial_evidence_waits_for_a_candidate.py',
               'When a statement is a claim rather than a call, where a claim sits, and why a waiting claim '
               'earns before any call holds it.'),
              ('episodes/lessons/gene_annotation/feature_calling/progress_credit_beside_the_score_of_the_answer.py',
               'Why this credit counts progress rather than the score of the answer, and how the parent '
               'multiplies it with its other credits.'))}
