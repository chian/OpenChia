LESSON = {'topic': "The check of the parent's commission of this child",
 'use_when': 'validating what a parent asks of a child before the child runs: the subject is of the right kind, the '
             'evidence it names is held, the choices are admitted from it and in range',
 'files': ('task.py',),
 'says': 'check_commission(request, *, scope_subjects, sequences, options, commissioned) returns the problems of a '
         'commission {query_ref, search_ref, candidates, per_candidate}, each with a field and a code (and, where a '
         'choice would fix it, choose_from): the query must be a protein sequence of the scope; the search must be a '
         'held graded search of that query (one of options); every candidate must be one admitted from that search; '
         'there must be at least two distinct candidates; per_candidate must lie in PER_CANDIDATE_RANGE, 2 to 20. '
         'The minimum and the range are those of the alignment tool the search comes from (MINIMUM_CANDIDATES, '
         'PER_CANDIDATE_RANGE). commissioned is accepted and not read: a dataset commissioned before is not refused, '
         "the parent's own credit prices a replicate at 0 (commission_keys). Use it for any child whose commission "
         'names held evidence: every condition is on the evidence being held and admitted, none on whether the '
         "commission is worth it, which is for the parent's credit and stop rule to decide."}
