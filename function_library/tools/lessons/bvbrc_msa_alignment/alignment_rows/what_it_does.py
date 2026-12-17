LESSON = {'files': ('task.py', 'credit.py'),
 'says': 'alignment_rows(rows, candidates) takes every row whose product is among candidates and carries an '
         'aa_sequence_md5 and a feature_id, orders them by value (highest first, ties by accession), keeps the first '
         'row of each distinct aa_sequence_md5, then orders them by candidate name (the order inside a candidate '
         'stays best first); each is named fig|<accession> and carries its candidate, md5, length, value and '
         'feature_id. The model chooses the candidates and code chooses the sequences, so the alignment holds all '
         'the distinct sequences of what was chosen and no count of sequences is a decision of the model or a cap of '
         'the code. Use it when the evidence wanted is the whole group of each candidate; when each candidate must '
         'be bounded because the job grows with its square, plan_rows caps per candidate. An md5 shared by two '
         'candidates goes to the one whose row has the higher value.',
 'topic': 'the references of an alignment: every distinct sequence of the chosen candidates, best first, each in its '
          "own candidate's group",
 'use_when': 'choosing which sequences of a search an alignment takes, when code and not the model should pick them '
             'and no number or cap is chosen'}
