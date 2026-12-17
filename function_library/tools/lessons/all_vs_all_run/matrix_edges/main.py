LESSON = {'topic': 'Reading a kept matrix back into edges',
 'use_when': 'reading the stored pairwise-score matrix of an all-against-all search back into the form the graph '
             'builders take',
 'files': ('task.py',),
 'says': 'matrix_edges(text) reads the text of a sequence_similarity_matrix product (a header line, then query, '
         'subject and bit score separated by tabs) and gives edges {query, subject, self, bitscore}, self being True '
         'when the query is the subject. It is the inverse of what all_vs_all_blast writes and has the shape '
         'build_edges gives, so score_ratio_graph reads either. Use it wherever a held matrix is read again, for the '
         'check of a contrast, for the facts of the matrix and for a try.'}
