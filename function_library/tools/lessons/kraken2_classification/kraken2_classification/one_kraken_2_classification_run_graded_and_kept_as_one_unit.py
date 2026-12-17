LESSON = {'topic': 'kraken2_classification: run Kraken 2 on one held sequence against one index, grade it, and keep the '
          'result in custody as one unit',
 'use_when': 'an Episode lets its model choose a k-mer classification of a held DNA sequence against one named '
             'index, and what comes back must be graded the same way every time and kept with its provenance',
 'files': ('task.py',),
 'says': 'kraken2_classification(ctx, *, query_ref, index, resource_id, executable_directory, manifest_path) is an '
         'async tool of an Episode that declares the service job_access. It runs kraken2 on the local resource '
         'against the index of the manifest (--memory-mapping, so the index is not loaded into memory; one thread), '
         "grades the per-sequence output with the index's own taxonomy (one row for each taxon with a k-mer of its "
         'own or below it), and in one transaction keeps the grading, a source over the output, one taxon reference '
         "and one taxonomy_assignment observation for each taxon (measured by the k-mers of the query in the taxon's "
         'clade), and the output, report and grading as data products. Grading follows the run in the same unit and '
         'is not a choice of the model. The result holds the k-mer counts, the assigned taxon id and each taxon with '
         'its name, rank code and k-mers; a sequence with no k-mer in the index completes with no taxon, and a job '
         'refused, a nonzero exit, a missing output or a grading that raises ValueError gives a failed outcome with '
         'retryable false (the 2000-character tail of stderr it keeps is only how much of a failure a record keeps). '
         'What an index covers is a fact of the index, and a sequence of an organism it does not hold can still '
         'share a few k-mers, which the sheet reports as they are; use this tool for the species of a sequence that '
         'has a close relative in the index, and a different classifier for the kind of DNA or for viruses with no '
         'known relative.'}
