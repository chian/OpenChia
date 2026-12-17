LESSON = {'topic': "One in-process gene-finding run, graded and kept as statements about the sequence's features",
 'use_when': 'genes are to be found on a nucleotide sequence by a fast in-process finder, and the result is to be '
             'kept as graded statements that the sheet of feature calls reads',
 'files': ('task.py',),
 'says': 'prodigal_gene_calls(ctx, searched_ref=, code=) runs the finder in process (no job), grades the native '
         'result, turns the graded genes into a call sheet and keeps, in one transaction, the native result, both '
         'gradings, one source naming the sequence the statements are about, and both gradings as data products, '
         'then settles the feature records. It returns a completed outcome whose result holds the mode, the code, '
         'the gene count, and the counts of genes with both ends (feature calls), one end and no end (claims). A '
         'sequence with no gene is completed with no statement. When the searched sequence is derived (it has a '
         'mapping) the statements are about the sequence the mapping leads back to and positions are carried back by '
         "it. Grading follows the run and is nobody's choice; nothing is caught, so an error after a passed check is "
         "the unit's failure. Check the request with check_prodigal_request first."}
