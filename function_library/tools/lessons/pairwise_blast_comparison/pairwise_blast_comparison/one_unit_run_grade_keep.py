LESSON = {'topic': 'One pairwise comparison as one unit: run, fetch, grade and keep, with failures reported once',
 'use_when': 'an Episode compares one sequence with another by a local alignment search and needs the graded '
             'correspondence kept as records, without the model choosing the grading or the keeping',
 'files': ('task.py',),
 'says': 'pairwise_blast_comparison(ctx, program=, query_ref=, reference_ref=, resource_id=, executable_directory=) '
         'is async and does the whole unit for a request that passed check_pairwise_request. It writes the two '
         'sequences as FASTA artifacts, builds the pairwise job and checks that the kind of analysis derived from it '
         'is the pairwise one (a job of another kind raises), runs it on the local resource and waits for the end, '
         'grades the one JSON report the job declares into the pairwise sheet of the two operands, and keeps the '
         'grading, a source for the report whose operands are the query and the reference, a row in the searches '
         'table, a grading product, and one alignment observation for each reported alignment, projected from the '
         'already graded cell so that nothing is measured twice. Grading follows the fetch in the same unit and is '
         "nobody's choice, so a designer binds this as one tool and adds the model's four fields (program, query, "
         'reference, resource) only. It gives back a completed outcome whose result holds the features read from the '
         'sheet and the observation references, or a failed outcome that is not retryable: a job the resource '
         'refused or did not return, a nonzero exit (the last 2000 characters of the error output are kept in the '
         'record, a size for the record and not a limit on any decision), a report of another sheet type or of '
         'operands of other lengths. A report with no alignment is a graded result with status '
         'no_reported_alignment, not a failure. A failure is reported once; the request already passed its check, so '
         'repeating the call does not repair it. The program is found by name in executable_directory and its hash '
         'is recorded with the job; the saved records are written in one transaction.'}
