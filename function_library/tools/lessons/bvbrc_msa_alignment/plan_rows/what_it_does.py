LESSON = {'files': ('task.py',),
 'says': 'plan_rows(rows, candidates, per_candidate) goes through the candidates in the order given; for each it '
         'takes the rows of that product that carry a sequence and a feature id, orders them by value (highest '
         'first, ties by accession), keeps the first of each distinct aa_sequence_md5, and stops at per_candidate; '
         'each is named fig|<accession>. Use it where each candidate is to be represented by a bounded number of '
         'sequences, as the all-against-all comparison does (its per_candidate is chosen within PER_CANDIDATE_RANGE, '
         '2 to 20, which bounds the size of a comparison that grows with the square of the sequences). The alignment '
         'of this module does not cap: it uses alignment_rows, which takes every distinct sequence.',
 'topic': 'the references of an all-against-all set: a capped number of distinct sequences for each candidate, best '
          'first',
 'use_when': 'choosing, for each of several candidate names, up to a given number of its best distinct sequences '
             'from a search, to align or compare them all'}
