LESSON = {'topic': 'What makes two commissions the same dataset: the search and the candidates, not how many sequences each',
 'use_when': 'a parent that commissions the same kind of child several times and must not be credited again for '
             'repeating the same dataset',
 'files': ('task.py',),
 'says': 'commission_keys(summary) gives the identities (search_ref, sorted candidates) of the commissions the '
         'parent has made of this child, from the units of the slot, plus those of the clusterings it holds graded. '
         'per_candidate is deliberately not part of the identity: the same candidates of the same search with more '
         'or fewer sequences each are the same dataset clustered again. One dataset earns once; improving a '
         "clustering earns more, which is the child's own tuning of its tries inside the commission, while repeating "
         "the commission is a replicate and earns nothing. The parent's credit prices a replicate at 0 through this "
         'comparison; nothing refuses the commission. Use the same split wherever a credit is for establishing a '
         'dataset once and a child may also be run again on it.'}
