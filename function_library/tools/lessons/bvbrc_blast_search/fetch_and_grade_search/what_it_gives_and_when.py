LESSON = {'topic': 'Fetching a finished search, naming its hits and grading it in one unit',
 'use_when': "an Episode that must turn a finished job's report into graded evidence its parent's credit can read, "
             'with nothing left for a later step to do',
 'files': ('task.py',),
 'says': 'fetch_and_grade_search(ctx, handoff_ref=, fields=, query_ref=, databases=, order=) fetches the report, '
         'grades it once to order the hits (ordered_hits by default, or the order passed), asks the data service for '
         "what the hits are (in a thread of its own, so the run's other Episodes go on), grades it again with that "
         'metadata as reference metadata, and in one transaction keeps the grading, the source, the search row, a '
         'reference record for each hit, a comparison observation for each alignment, the metadata and three data '
         'products (report, hit metadata, grading). A report of another query or database is refused; refusals come '
         'back as failures, not retryable, with the code if it is in the fixed vocabulary of failure codes and '
         '"grading_refused" otherwise. It counts what it could not do rather than hiding it: alignments not '
         'projected, hits with no metadata, hits not asked of the data service.'}
