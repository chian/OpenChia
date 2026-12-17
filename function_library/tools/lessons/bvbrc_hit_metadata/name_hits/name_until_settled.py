LESSON = {'topic': 'Naming graded hits best first and stopping when naming more would change nothing',
 'use_when': 'many hits of a search have each been given a value, asking the database what each hit is is slow, and '
             'what is wanted is the ranked list of candidate names the hits give, which may stop changing before the '
             'last hit is named',
 'files': ('task.py',),
 'says': 'name_hits(ordered) takes [(accession, value)], highest value first and ties by accession, and names the '
         'hits in batches of 100 with lookup. After each batch it computes the candidate list of the hits named so '
         'far: a candidate is a product name, its score the mean of the values of the hits that carry it, and it is '
         'admitted when that score is above 0 (the same arithmetic as differential_credit with one test). It stops '
         'with the reason settled when a batch, against the list before it, admits no new product and moves no '
         'existing score by more than 0.01, and with the reason all_named when every hit has been asked for. The '
         'first batch has no list before it, so a second batch is always asked for when hits remain. It gives back '
         'what lookup gives for the hits named, with naming: {named, not_asked, batches, stopped}. A hit that was '
         'not reached is not asked, which is not the same as asked and missing, and a reader of the result must '
         'keep the two apart. Use it when the order of the hits is the order of their worth, so that the tail adds '
         'little; if every hit must be named whatever it does to the list, use lookup. The 0.01 is a tolerance '
         'inside the stopping arithmetic, a setting that trades fewer requests against a late hit that would still '
         'have moved a score; no choice of an Episode is taken by it. It makes network requests, 10 seconds apart.'}
