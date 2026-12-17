LESSON = {'topic': 'genomad_classification: run geNomad on one held DNA sequence, grade its tables, and keep the result in '
          'custody as one unit',
 'use_when': 'an Episode needs to know what kind of DNA a sequence is (chromosome, plasmid or virus), and the family '
             'of a virus whose genes match a marker database, even when it shares no k-mers with a known genome',
 'files': ('task.py',),
 'says': 'genomad_classification(ctx, *, query_ref, resource_id, environment_directory, database_manifest_path, '
         'taxonomy_manifest_path, splits) is an async tool of an Episode that declares the service job_access. It '
         'runs genomad end-to-end (one thread) on the local resource, grades its tables with the prepared taxonomy, '
         'and in one transaction keeps the grading, a source over the aggregated classification, the tables as data '
         'products, and one taxon reference and one taxonomy_assignment observation for each taxon the run supports: '
         'the taxon of viruses scored by the virus score, the taxon of cells by the chromosome score plus the '
         "plasmid score, and the deepest taxon of the genes' lineage by the virus score times the agreement of the "
         "genes' taxonomy. Use it to learn what kind of DNA a sequence is (chromosome, plasmid or virus) and the "
         'family of a virus whose genes match its marker database, even with no k-mers shared with a known genome; '
         'its taxonomy is of viruses only and never goes below family. Its search builds a table of its whole marker '
         'database in memory whatever the size of the query, and the run takes minutes; splits, a setting, cuts the '
         'database into that many parts each searched with a smaller table, which trades memory against the number '
         'of searches and does not change the result. Failures (a job refused, a nonzero exit, a missing '
         'classification, a grading that raises ValueError) come back as failed outcomes with retryable false, '
         'keeping the tail of the log and of stderr (2000 and 1000 characters), which is only how much of a failure '
         'a record keeps.'}
