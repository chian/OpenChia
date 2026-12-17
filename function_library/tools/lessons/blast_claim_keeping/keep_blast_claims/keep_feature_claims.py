LESSON = {'topic': 'Turning the graded hits of one sequence search into claims about the features of the searched sequence, '
          'and keeping them with the feature records',
 'use_when': 'following a similarity search of a sequence with the keeping of what its hits say about the features '
             'at each place of the sequence, so that a table of candidate feature calls can read them',
 'files': ('task.py',),
 'says': 'keep_blast_claims(ctx, search_source_ref=..., searched_ref=...) reads the graded sheet of the search, '
         "groups the database's annotations of the hits place by place with same_calls (one model call per place "
         'that has several labels), makes the claim sheet, and keeps it as a retained grading and as a source of the '
         'provider for BLAST claims, operand the sequence the claims are about (the searched sequence, or the '
         'sequence its mapping leads back to); in the same transaction it keeps the taxon claims of the same hits '
         '(keep_taxon_claims). Then it settles the feature records of the candidates (settle_feature_records) and '
         "returns {'claim_count', 'refs'}: the claims' number and the references kept. The sheet of feature calls "
         "reads the claims' source; the sheet of candidate taxa reads the taxon source, and each passes over the "
         "other's. It decides nothing about whether to search: the caller makes grading and keeping one unit, as the "
         'Episode that searches does, so that the claims follow the fetch without anyone choosing them. The unit '
         'that keeps them must hold every graded source of the sequence, because the candidate feature calls are '
         'settled from all of them.'}
