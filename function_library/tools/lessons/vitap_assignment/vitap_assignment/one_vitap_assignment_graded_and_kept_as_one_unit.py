LESSON = {'topic': 'vitap_assignment: run VITAP on one held DNA sequence, grade its two tables, and keep the result in '
          'custody as one unit',
 'use_when': "an Episode needs the virus lineage a sequence's proteins support, with a score for it and for each "
             'other lineage considered, including distant viruses that a k-mer classifier misses',
 'files': ('task.py',),
 'says': 'vitap_assignment(ctx, *, query_ref, resource_id, environment_directory, database_manifest_path, '
         'taxonomy_manifest_path) is an async tool of an Episode that declares the service job_access. It runs VITAP '
         "assignment (gene calling, a DIAMOND search of the proteins against those of the database's viruses, the "
         'scoring of lineages) with --low_conf, so that a weak assignment is reported with its score and not '
         'dropped, grades its two tables with the prepared taxonomy, and in one transaction keeps the grading, a '
         "source over VITAP's log, the tables as data products, and one taxon reference and one taxonomy_assignment "
         'observation for each lineage whose finest name resolves (the highest score where several lineages name one '
         'taxon). The result gives the best lineage (taxon id, lineage score, confidence level, unresolved names), '
         'the lineage count and the taxa; a sequence VITAP assigns nothing completes with no lineage. Use it for the '
         "virus lineage a sequence's proteins support, including distant viruses a k-mer classifier misses; it "
         'classifies viruses only, so a piece of a cell with a few virus-like genes gets a virus lineage with a low '
         'score, and what a score means is for the scoring sheet, read with the other signals. VITAP adds ten '
         'reference genomes of its own choice to every run for its internal calibration, so two runs of one sequence '
         'can differ slightly in their scores. Failures come back as failed outcomes with retryable false, keeping '
         'the tail of the log and of stderr (2000 and 1000 characters), which is only how much of a failure a record '
         'keeps.'}
