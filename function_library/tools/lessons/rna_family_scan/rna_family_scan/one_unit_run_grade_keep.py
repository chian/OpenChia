LESSON = {'topic': 'One structured-RNA family scan as one unit: run, grade the table, keep the table, report and '
          'grading',
 'use_when': 'an Episode must find which structured RNA family a sequence belongs to by covariance models, '
             'and the grading and keeping must follow the run without the model choosing them',
 'files': ('task.py',),
 'says': 'rna_family_scan(ctx, query_ref=, database=, resource_id=) is async and does the whole unit for a '
         'request that passed check_rna_family_scan_request. It reads the database manifest and its family '
         "index from the Episode's settings, writes the query as a FASTA artifact, runs the scan command on "
         "the local resource and waits for the end, grades the program's table into the scan's sheet, and "
         "keeps in one transaction the grading, a source (provider the family scan, the database's name and "
         "version, the query as its operand), the table and the report as data products with the scan's "
         'settings, and a grading product derived from them. Grading follows the run in the same unit and is '
         "nobody's choice. A scan that finds no family is a completed outcome whose rna_scan_outcome says "
         'so, not a failure. It gives back the source and the references kept, the outcome, the number of '
         'hits, how many overlap, the number of candidates measured and the number of families in the '
         'database. A failure is reported once, not retryable, with one of five codes: job_not_accepted, '
         'job_not_fetched, cmscan_exit_nonzero (the last 2000 characters of the error output are kept, a '
         'size for the record and not a limit on any decision), output_missing, grading_refused. A designer '
         "binds it as one tool, as the library's feature calling Episode does (cmscan_find_rna_genes), and "
         "follows it with whatever should be kept from the hits: there a completed scan's source goes to "
         "keep_infernal_calls, and the scan's return goes on as the unit's outcome with the calls' "
         'references and their number added.'}
