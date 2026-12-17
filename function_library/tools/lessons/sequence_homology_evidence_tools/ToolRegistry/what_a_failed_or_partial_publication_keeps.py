LESSON = {'topic': 'Partial publication: records written before a failure are kept, and timing receipts are kept apart',
 'use_when': 'a tool publishes many independent rows (read alignments, mapping placements, BLAST or HMMER hits) and one '
             'row or a later step can fail, or a native job is timed',
 'files': ('task.py',),
 'says': 'All records of one call are written in one store transaction, and when a later row fails the rows already '
         'written stay: the outcome is partial, record_refs names what was kept, and feedback gives the code and a '
         'diagnostic_ref. Independent rows do not erase each other: an error in one read alignment, one hit or one '
         'domain goes in the result\'s errors or projection_errors with its native index, and the other rows are '
         'published. A grading input the grader refused is not a crash: the native evidence is kept, the grading '
         'failure is listed in the feedback, and a completed call becomes partial. A failed public.ncbi.entrez '
         'acquisition returns partial with a result of acquired false and a failure code, so the failure is a record. The timing '
         'of a native job is recorded as a receipt in native_execution_refs, kept apart from the published science so '
         'that a failed publication is not made to look partly successful by its timing receipt, and so that '
         'timing does not change the identity of unchanged evidence. Each result also says what was not done '
         '(biological_interpretation or target_annotation: not_performed).'}
