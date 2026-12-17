LESSON = {'files': ('task.py',),
 'says': 'extract(ctx, handoff_ref, request, commission) fetches msa.afa through the job access service; a fetch '
         'that did not complete gives that failure. It then grades the alignment (grade_alignment): the rows must be '
         "exactly the sequences given, the target's equal to its sequence and each reference's ungapped sequence of "
         'the md5 of its hit, otherwise the grading is refused once as grading_refused with the reason. On success, '
         'in one transaction, it keeps the grading, a source of provider bvbrc_msa over the alignment, a protein '
         'reference record and one alignment observation for each reference sequence (the columns where both have a '
         "residue, the identical columns and the target's length), the alignment as a multiple_sequence_alignment "
         "data product (used: the target's sequence, the search, the staged group; located in the service's "
         'workspace) and the grading as a tool_grading_sheet data product. It gives back the status, the references, '
         'the product and the sequence, column and candidate counts. This is the record a later MetaCATS commission '
         'is passed and requires. Grading in the same unit as the fetch means a result is never held without its '
         'grade.',
 'topic': 'fetching the finished alignment, grading it and keeping what it established',
 'use_when': 'taking the result of a finished service job, checking it against the sequences that were put in, and '
             'keeping it as graded observations and a data product'}
