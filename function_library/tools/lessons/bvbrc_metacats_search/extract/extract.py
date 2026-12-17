LESSON = {'topic': "Fetching the finished job's chi-square table and grading it in the same unit, keeping it all as records",
 'use_when': 'taking the result of a finished MetaCATS job into the records, graded, with its provenance',
 'files': ('task.py',),
 'says': 'extract(ctx, handoff_ref, request, commission) fetches only the chi-square table of the finished job, '
         'grades it against the held alignment, groups, target and conserved sites, and in one transaction keeps the '
         'grading, a source of provider bvbrc_metacats, a reference and a comparison observation for each candidate '
         'group, the report as an alignment_position_report data product and the grading as a tool grading sheet '
         'product. Only the table is fetched because the grading reads nothing else, so every result the head holds '
         'of the job is the labelled report. A job that did not complete comes back as a failure with its code; a '
         'grading that raises ValueError comes back once as grading_refused with the reason. On success it returns '
         'the references kept and the counts of groups, sequences, columns and significant sites.'}
