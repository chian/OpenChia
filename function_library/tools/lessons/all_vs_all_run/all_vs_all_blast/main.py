LESSON = {'topic': 'The unit that searches every sequence of the set against the database and keeps the matrix of bit scores',
 'use_when': 'a tool that runs one all-against-all protein search on a prepared database and keeps a pairwise '
             'matrix, refusing to keep an incomplete one',
 'files': ('task.py',),
 'says': 'all_vs_all_blast(ctx, resource_id, database_ref, commission, per_candidate) stages the database archive, '
         'the set and a plan with the driver into a new job folder, runs blastp of every sequence against the '
         'database with E-value 10 and max_target_seqs equal to the size of the set (so no pair is cut), then reads '
         'the report: build_edges takes the best alignment of each ordered pair and completeness checks that every '
         'sequence found itself. If one did not, the unit fails with a_sequence_did_not_find_itself and keeps '
         'nothing: a broken run is a failure, never "no relatives". Otherwise the matrix (query, subject, bit_score, '
         'self rows included, which the score ratio needs) is kept as a sequence_similarity_matrix product, and the '
         'unit returns sequence_count, pair_count (pairs other than self) and matrix_ref. A refused or unfetched job '
         "is job_not_accepted or job_not_fetched, a nonzero exit blastp_exit_nonzero, each with the refusal's code "
         "and detail. The E-value is BLAST's default and the set's size is the least that cuts no pair; neither "
         'takes a decision from the model. It expects database_ref to be held: check_blast says so before it is '
         'called.'}
